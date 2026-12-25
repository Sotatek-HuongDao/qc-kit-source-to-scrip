"""Rebuilds qc-dashboard.md from the artifacts on disk.

Usage: python3 .claude/scripts/dashboard.py <project-id>
Text under "## Ghi chú" is kept.
"""
import sys
from collections import Counter
from datetime import datetime

from artifacts import ROOT, Module, rows

sys.path.insert(0, str(ROOT / ".claude/hooks"))
from gate import approval, log_path  # noqa: E402

NOTES = "## Ghi chú"


def counts(table, field):
    return "<br>".join(f"{name}: {total}" for name, total in Counter(row.get(field, "?") for row in table).items()) or "-"


def gates(project, module):
    if not log_path(project, module).is_file():
        return "-"
    return ", ".join(gate for gate in ("G0", "G1", "G2", "G3", "G4") if approval(gate, project, module)) or "-"


def verdicts(module):
    latest = {}
    for path in sorted((module.qc / "05-runs").glob("RUN-???.md")):
        for row in rows(path):
            if row.get("TC ID", "").startswith("TC_") and "Verdict" in row:
                latest[row["TC ID"][:6]] = row
    return counts(latest.values(), "Verdict")


def main():
    project = sys.argv[1]
    base = ROOT / "projects" / project
    if not (base / "qc-lead").is_dir():
        sys.exit(f"Không có dự án {project}")
    config = {row["MODULE"]: row for row in rows(base / "qc-lead/project-config.md") if row.get("MODULE")}
    on_disk = {path.name for folder in ("sources", "QC") for path in (base / folder).glob("*") if path.is_dir()}
    lines = [
        "# QC Dashboard", "",
        f"Tự sinh bởi `dashboard.py` lúc {datetime.now():%Y-%m-%d %H:%M}. Chỉ sửa tay phần Ghi chú.", "",
        "| MODULE | Tên | Trong phạm vi? | Gate còn hiệu lực | Rule | QnA | Scenario | Test case | Verdict mới nhất | Defect |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for name in sorted(on_disk | set(config)):
        module, info = Module(project, name), config.get(name, {})
        blocking = sum(q.get("Trạng thái") == "Open" and q.get("Mức chặn") == "Blocking" for q in module.questions)
        questions = counts(module.questions, "Trạng thái") + (f"<br>**Đang chặn: {blocking}**" if blocking else "")
        defects = len(list((module.qc / "06-defects").glob("BUG-???.md")))
        cells = [
            name, info.get("Tên") or "Chưa khai báo", info.get("Trong phạm vi?") or "Chưa xác định",
            gates(project, name), counts(module.rules, "Trạng thái"), questions, str(len(module.scenarios)),
            str(len(module.cases)), verdicts(module), str(defects),
        ]
        lines.append("| " + " | ".join(cells) + " |")
    target = base / "qc-lead/qc-dashboard.md"
    old = target.read_text(encoding="utf-8") if target.is_file() else ""
    notes = old[old.index(NOTES):] if NOTES in old else f"{NOTES}\n"
    target.write_text("\n".join(lines) + f"\n\n{notes}", encoding="utf-8")
    print(f"Đã cập nhật {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
