"""Reads QC artifacts (markdown tables) of one module."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CELL = re.compile(r"(?<!\\)\|")
FOLDERS = {"rules": "01-rules", "scenarios": "03-scenarios", "testcases": "04-testcases", "testdata": "04-testcases"}


def split_row(line):
    return [cell.strip().replace("\\|", "|") for cell in CELL.split(line.strip())[1:-1]]


def rows(path):
    """Every table row in the file as {header: cell}."""
    found, header = [], None
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    for line in lines:
        if not line.lstrip().startswith("|"):
            header = None
            continue
        cells = split_row(line)
        if header is None:
            header = cells
        elif not all(re.fullmatch(r":?-+:?", cell) for cell in cells):
            found.append(dict(zip(header, cells)))
    return found


def latest(folder, module, kind):
    """Newest version of a file kind; one file per platform variant for test cases."""
    newest = {}
    pattern = re.compile(rf"{re.escape(module)}_{kind}(?P<variant>-[a-z-]+)?_(?P<date>\d{{8}})_v(?P<version>\d+)\.md")
    for path in folder.glob("*.md"):
        match = pattern.fullmatch(path.name)
        if match:
            rank = (int(match["version"]), match["date"])
            if rank > newest.get(match["variant"], ((0, ""), None))[0]:
                newest[match["variant"]] = (rank, path)
    return sorted(path for _, path in newest.values())


class Module:
    def __init__(self, project, name):
        self.project, self.name = project, name
        self.base = ROOT / "projects" / project
        self.qc = self.base / "QC" / name
        self.sources = self.with_id(rows(self.base / "sources" / name / "source-register.md"), "SRC-")
        self.questions = self.with_id(rows(self.qc / "02-qna" / f"{name}_questions.md"), "QA-")
        self.rules = self.with_id(self.read("rules"), "RULE-")
        scenarios = self.read("scenarios")
        self.risks = self.with_id(scenarios, "RISK-")
        self.scenarios = self.with_id(scenarios, "TS_")
        self.cases = [row for row in self.read("testcases") if row.get("TC ID", "").startswith("TC_")]
        self.data = self.with_id(self.read("testdata"), "DATA-")

    def read(self, kind):
        return [row for path in latest(self.qc / FOLDERS[kind], self.name, kind) for row in rows(path)]

    @staticmethod
    def with_id(table, prefix):
        return [row for row in table if row.get("ID", "").startswith(prefix)]
