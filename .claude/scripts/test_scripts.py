"""Run: python3 -m unittest discover -s .claude/scripts"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

KIT = Path(__file__).resolve().parents[2]
RULES = "| ID | Nội dung | Trạng thái | Nguồn | QnA liên quan |\n|---|---|---|---|---|\n"
QNA = "| ID | Rule | Mức chặn | Trạng thái | Người xác nhận | Ngày xác nhận |\n|---|---|---|---|---|---|\n"
CASES = "QC/WALLET/04-testcases/WALLET_testcases_20260101_v1.md"


class ScriptsTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        shutil.copytree(KIT / ".claude", self.root / ".claude", ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copytree(KIT / "projects/_template", self.root / "projects/demo")
        self.base = self.root / "projects/demo"
        self.put("sources/WALLET/source-register.md",
                 "| ID | Thẩm quyền |\n|---|---|\n| SRC-001 | Quyết định |\n| SRC-002 | Bằng chứng |\n")
        self.rules("| RULE-004 | a \\| b | Confirmed | SRC-001 §2.3 | |\n| RULE-005 | c | Unknown | | QA-001 |\n")
        self.put("QC/WALLET/02-qna/WALLET_questions.md", QNA + "| QA-001 | RULE-005 | Blocking | Open | | |\n")
        self.put("QC/WALLET/03-scenarios/WALLET_scenarios_20260101_v1.md",
                 "| ID | Rule | Mức ưu tiên |\n|---|---|---|\n| RISK-002 | RULE-004 | High |\n\n"
                 "| ID | Tiêu đề | Rule | Rủi ro |\n|---|---|---|---|\n| TS_WALLET_003 | t | RULE-004 | RISK-002 |\n")
        self.put("QC/WALLET/04-testcases/WALLET_testdata_20260101_v1.md",
                 "| ID | Rule | Giá trị |\n|---|---|---|\n| DATA-005 | RULE-004 | 1001 |\n")
        shutil.copy(KIT / ".claude/skills/qc-project-onboarding/templates/Testcase_template.sample.xlsx",
                    self.base / "qc-lead/templates/form.xlsx")
        self.config("| Test case template | Chưa xác định |", "| Test case template | `qc-lead/templates/form.xlsx` |")
        guide = (KIT / ".claude/skills/qc-func-tc-design/references/testcase-writing-rules.md").read_text(encoding="utf-8")
        self.put(CASES, re.search(r"```markdown\n(.+?)```", guide, re.S)[1])

    def put(self, name, text):
        path = self.base / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def config(self, old, new):
        path = self.base / "qc-lead/project-config.md"
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new), encoding="utf-8")

    def rules(self, text, version=1):
        self.put(f"QC/WALLET/01-rules/WALLET_rules_20260101_v{version}.md", RULES + text)

    def run_script(self, script, *args):
        env = {**os.environ, "CLAUDE_PROJECT_DIR": str(self.root)}
        return subprocess.run([sys.executable, str(self.root / ".claude" / script), *args],
                              text=True, capture_output=True, env=env, cwd=self.root)

    def trace(self):
        return self.run_script("scripts/check_trace.py", "demo/WALLET")

    def test_documented_example_is_valid(self):
        result = self.trace()
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("1 test case", result.stdout)
        self.assertIn("RULE-005: Unknown", result.stdout)

    def test_case_on_unconfirmed_rule_is_an_error(self):
        self.rules("| RULE-004 | a | Assumption | SRC-002 | |\n", version=2)
        result = self.trace()
        self.assertEqual(1, result.returncode)
        self.assertIn("TC_001: RULE-004 chưa Confirmed", result.stdout)

    def test_confirmed_needs_authority_or_resolved_question(self):
        self.rules("| RULE-004 | a | Confirmed | SRC-002 | |\n| RULE-005 | c | Confirmed | | QA-001 |\n", version=2)
        output = self.trace().stdout
        self.assertIn("RULE-004: Confirmed nhưng không có nguồn", output)
        self.assertIn("RULE-005: Confirmed nhưng QA-001 chưa Resolved", output)

    def test_broken_and_cross_module_references(self):
        self.rules("| RULE-004 | a | Confirmed | COMMON/SRC-001, SRC-009 | |\n| RULE-005 | c | Conflict | SRC-001 | |\n", 2)
        self.put("sources/COMMON/source-register.md", "| ID | Thẩm quyền |\n|---|---|\n| SRC-001 | Quyết định |\n")
        output = self.trace().stdout
        self.assertIn("RULE-004: không tìm thấy SRC-009", output)
        self.assertNotIn("COMMON/SRC-001", output)
        self.assertIn("RULE-005: thiếu tham chiếu questions", output)

    def test_xlsx_export(self):
        from openpyxl import load_workbook
        script = "skills/qc-func-tc-design/scripts/md_to_xlsx.py"
        text = (self.base / CASES).read_text(encoding="utf-8")
        self.put(CASES, text.replace("| DATA-005 |", "| =1+1 Đăng nhập a \\| b |"))
        result = self.run_script(script, str(self.base / CASES))
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        sheet = load_workbook((self.base / CASES).with_suffix(".xlsx"))["Test cases"]
        self.assertEqual(["I. Screen: Transfer", "I.1. UI/UX verification: Transfer"], [sheet["B2"].value, sheet["B3"].value])
        self.assertEqual(("TC_001", "RULE-004", "=1+1 Đăng nhập a | b"), (sheet["A5"].value, sheet["G5"].value, sheet["K5"].value))
        self.assertEqual("s", sheet["K5"].data_type)
        self.assertIn("\n", sheet["D5"].value)
        self.assertNotEqual(0, self.run_script(script, str(self.base / CASES)).returncode)

    def test_export_uses_the_project_template(self):
        from openpyxl import Workbook, load_workbook
        script = "skills/qc-func-tc-design/scripts/md_to_xlsx.py"
        book = Workbook()
        sheet = book.active
        sheet.title = "Danh sách"
        sheet["A1"] = "Client form"
        for column, name in enumerate(["STT", "Ưu tiên", "Mã", "Tiêu đề", "Điều kiện", "Các\nbước", "Mong đợi"], 1):
            sheet.cell(3, column).value = name
        sheet["C4"] = "sample"
        sheet.merge_cells("C4:D5")
        book.save(self.base / "qc-lead/templates/form.xlsx")
        self.assertIn("không có sheet", self.run_script(script, "--check", "demo").stderr)
        self.config("| Sheet test case trong template | Test cases |", "| Sheet test case trong template | Danh sách |")
        self.assertIn("không có dòng tiêu đề", self.run_script(script, "--check", "demo").stderr)
        for old, new in {"TC ID": "Mã", "Pre-conditions": "Điều kiện", "Test Steps": "Các bước", "Expected Result": "Mong đợi",
                         "Priority": "Ưu tiên", "Rule ID": "-", "Source": "-", "Risk": "-", "Scenario": "-", "Test Data": "-"}.items():
            self.config(f"| {old} | {old} |", f"| {old} | {new} |")
        self.config("| Title | Test Title/Summary of test cases |", "| Title | Tiêu đề |")
        result = self.run_script(script, str(self.base / CASES))
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertIn("chỉ có trong file .md", result.stdout)
        saved = load_workbook((self.base / CASES).with_suffix(".xlsx"))["Danh sách"]
        self.assertEqual(("Client form", "I. Screen: Transfer", None), (saved["A1"].value, saved["D4"].value, saved["C4"].value))
        self.assertEqual(("TC_001", "High"), (saved["C7"].value, saved["B7"].value))

    def test_export_needs_a_template_inside_the_project(self):
        script = "skills/qc-func-tc-design/scripts/md_to_xlsx.py"
        self.config("`qc-lead/templates/form.xlsx`", "`../other/form.xlsx`")
        self.assertIn("trong thư mục dự án", self.run_script(script, str(self.base / CASES)).stderr)
        self.config("`../other/form.xlsx`", "Chưa xác định")
        self.assertIn("chưa có template", self.run_script(script, str(self.base / CASES)).stderr)
        self.assertFalse((self.base / CASES).with_suffix(".xlsx").exists())

    def test_dashboard(self):
        result = self.run_script("scripts/dashboard.py", "demo")
        self.assertEqual(0, result.returncode, result.stderr)
        target = self.base / "qc-lead/qc-dashboard.md"
        text = target.read_text(encoding="utf-8")
        self.assertIn("Confirmed: 1<br>Unknown: 1", text)
        self.assertIn("Đang chặn: 1", text)
        target.write_text(text + "giữ lại\n", encoding="utf-8")
        self.run_script("scripts/dashboard.py", "demo")
        self.assertIn("giữ lại", target.read_text(encoding="utf-8"))

    def test_worklog(self):
        run_id = self.run_script("scripts/worklog.py", "start", "demo", "qc-qna", "a.md").stdout.strip()
        self.assertEqual("", self.run_script("scripts/worklog.py", "end", "demo", run_id, "Done", "b.md").stderr)
        self.run_script("scripts/worklog.py", "collect", "demo")
        text = (self.base / "qc-lead/agent-work-log.md").read_text(encoding="utf-8")
        self.assertIn("| qc-qna | Done | a.md | b.md |", text)


if __name__ == "__main__":
    unittest.main()
