"""Converts a test case markdown file to xlsx with the same name, using the project's own template.

Usage:
  python3 md_to_xlsx.py projects/<id>/QC/<MODULE>/04-testcases/<MODULE>_testcases_<YYYYMMDD>_v<N>.md
  python3 md_to_xlsx.py --check <project-id>    # only validate the project's template

The template file, its sheet and its column names come from project-config.md.
Headings: "## " = screen, "### " = GUI/FUNC section. Other headings are skipped.
"""
import re
import sys
from pathlib import Path

from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from artifacts import ROOT, rows, split_row  # noqa: E402

REQUIRED = ["TC ID", "Title", "Pre-conditions", "Test Steps", "Expected Result", "Priority"]
FIELDS = REQUIRED + ["Rule ID", "Source", "Risk", "Scenario", "Test Data"]
UNSET = ("", "Chưa xác định")


def parse(path):
    header = None
    for line in path.read_text(encoding="utf-8").splitlines():
        heading = re.match(r"#{2,3} (.+)", line)
        if heading:
            yield heading[1].strip()
        if not line.startswith("|"):
            header = None
            continue
        cells = split_row(line)
        if header is None:
            header = cells
        elif header[0] == "TC ID" and cells[0].startswith("TC_"):
            row = dict(zip(header, cells))
            missing = [field for field in FIELDS if field not in row]
            if missing:
                sys.exit(f"{cells[0]}: thiếu cột {', '.join(missing)}")
            yield {field: re.sub(r"<br\s*/?>", "\n", row[field]) for field in FIELDS}


def normalize(value):
    return " ".join(str(value or "").split()).lower()


def open_template(project):
    """The project's template: (workbook, sheet, header row number, {field: column number})."""
    base = (ROOT / "projects" / project).resolve()
    table = rows(base / "qc-lead/project-config.md")
    settings = {row["Mục"]: row.get("Giá trị", "").strip("` ") for row in table if "Mục" in row}
    names = {row["Trường"]: row.get("Cột trong template", "").strip("` ") for row in table if "Trường" in row}

    name = settings.get("Test case template", "")
    if name in UNSET:
        sys.exit(f"Dự án {project} chưa có template test case. QC Lead cung cấp qua /qc-project-onboarding {project}")
    path = (base / name).resolve()
    if base not in path.parents or path.suffix != ".xlsx" or not path.is_file():
        sys.exit(f"Template phải là file .xlsx có sẵn trong thư mục dự án {project}: {name}")
    names = {field: names.get(field, "") for field in FIELDS}
    names = {field: "" if column in (*UNSET, "-") else column for field, column in names.items()}
    unmapped = [field for field in REQUIRED if not names[field]]
    if unmapped:
        sys.exit(f"project-config chưa khai báo cột template cho: {', '.join(unmapped)}")
    names = {field: column for field, column in names.items() if column}
    if len({normalize(column) for column in names.values()}) != len(names):
        sys.exit("Hai trường đang trỏ vào cùng một cột template")

    try:
        book = load_workbook(path)
    except Exception as error:
        sys.exit(f"Không mở được template {name}: {error}")
    sheet_name = settings.get("Sheet test case trong template", "")
    if sheet_name not in book.sheetnames:
        sys.exit(f"Template không có sheet \"{sheet_name}\". Các sheet hiện có: {', '.join(book.sheetnames)}")
    sheet = book[sheet_name]
    best = list(names.values())
    for row in sheet.iter_rows():
        found = {normalize(cell.value): cell.column for cell in row if cell.value is not None}
        absent = [column for column in names.values() if normalize(column) not in found]
        if not absent:
            return book, sheet, row[0].row, {field: found[normalize(column)] for field, column in names.items()}
        best = min(best, absent, key=len)
    sys.exit(f"Sheet \"{sheet_name}\" không có dòng tiêu đề chứa đủ các cột. Còn thiếu: {', '.join(best)}")


def convert(source):
    target = source.with_suffix(".xlsx")
    if target.exists():
        sys.exit(f"Không ghi đè {target}")
    projects = (ROOT / "projects").resolve()
    if projects not in source.parents:
        sys.exit("File test case phải nằm trong projects/<project-id>/")
    items = list(parse(source))
    cases = [item for item in items if isinstance(item, dict)]
    if not cases:
        sys.exit("Không tìm thấy test case nào")

    book, sheet, header, columns = open_template(source.relative_to(projects).parts[0])
    for merged in list(sheet.merged_cells.ranges):
        if merged.max_row > header:
            sheet.unmerge_cells(str(merged))
    sheet.delete_rows(header + 1, sheet.max_row)
    for number, item in enumerate(items, header + 1):
        is_case = isinstance(item, dict)
        for field, value in (item if is_case else {"Title": item}).items():
            if field not in columns:
                continue
            cell = sheet.cell(number, columns[field])
            cell.value = value
            cell.data_type = "s"  # keep "=..." as text, not a formula
            cell.alignment = Alignment(wrap_text=True, vertical="top")
            if not is_case:
                cell.font = Font(bold=True)
    book.active = book.sheetnames.index(sheet.title)
    book.save(target)

    saved = load_workbook(target)[sheet.title]
    written = [{field: saved.cell(number, column).value or "" for field, column in columns.items()}
               for number, item in enumerate(items, header + 1) if isinstance(item, dict)]
    if written != [{field: case[field] for field in columns} for case in cases]:
        target.unlink()
        sys.exit("Nội dung xlsx không khớp file md, đã xóa file lỗi")
    print(f"{len(cases)} test case → {target}")
    report_absent(columns)


def report_absent(columns):
    absent = [field for field in FIELDS if field not in columns]
    if absent:
        print(f"Template không có cột cho: {', '.join(absent)}. Các trường này chỉ có trong file .md.")


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--check":
        _, sheet, header, columns = open_template(sys.argv[2])
        print(f"Template hợp lệ: sheet \"{sheet.title}\", tiêu đề ở dòng {header}.")
        report_absent(columns)
    elif len(sys.argv) == 2:
        convert(Path(sys.argv[1]).resolve())
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
