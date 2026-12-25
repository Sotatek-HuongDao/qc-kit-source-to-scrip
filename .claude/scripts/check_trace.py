"""Checks IDs, statuses and traceability of one module.

Usage: python3 .claude/scripts/check_trace.py <project-id>/<MODULE>
Exit code 1 when there are errors. Coverage gaps are listed but are not errors.
"""
import re
import sys

from artifacts import Module

RULE_STATUS = {"Confirmed", "Observed", "Assumption", "Conflict", "Unknown"}
QA_STATUS = {"Open", "Answered", "Resolved", "Accepted", "Deferred"}
CASE_FIELDS = [
    "Title", "Pre-conditions", "Test Steps", "Expected Result", "Priority",
    "Rule ID", "Source", "Risk", "Scenario", "Test Data",
]


def refs(text, pattern):
    return re.findall(rf"(?:([A-Z][A-Z0-9_]*)/)?({pattern})", text or "")


class Checker:
    def __init__(self, project, name):
        self.project, self.module = project, Module(project, name)
        self.modules = {name: self.module}
        self.errors, self.gaps = [], []

    def index(self, module, group, key="ID"):
        if module not in self.modules:
            self.modules[module] = Module(self.project, module)
        return {row[key]: row for row in getattr(self.modules[module], group)}

    def linked(self, owner, text, pattern, group, required=True):
        """Rows referenced by text; reports missing and unknown references."""
        found, references = [], refs(text, pattern)
        if required and not references:
            self.errors.append(f"{owner}: thiếu tham chiếu {group}")
        for module, item in references:
            row = self.index(module or self.module.name, group).get(item)
            if row:
                found.append(row)
            else:
                self.errors.append(f"{owner}: không tìm thấy {module + '/' if module else ''}{item}")
        return found

    def unique(self, table, pattern, key="ID"):
        seen = set()
        for row in table:
            if not re.fullmatch(pattern, row[key]):
                self.errors.append(f"{row[key]}: sai định dạng ID")
            if row[key] in seen:
                self.errors.append(f"{row[key]}: trùng ID")
            seen.add(row[key])

    def run(self):
        m = self.module
        for table, pattern in (
            (m.sources, r"SRC-\d{3}"), (m.rules, r"RULE-\d{3}"), (m.questions, r"QA-\d{3}"),
            (m.risks, r"RISK-\d{3}"), (m.scenarios, rf"TS_{m.name}_\d{{3}}"), (m.data, r"DATA-\d{3}"),
        ):
            self.unique(table, pattern)
        self.unique(m.cases, r"TC_\d{3}", "TC ID")
        self.check_questions()
        self.check_rules()
        self.check_scenarios()
        self.check_cases()

    def check_questions(self):
        for row in self.module.questions:
            status = row.get("Trạng thái", "")
            if status not in QA_STATUS:
                self.errors.append(f"{row['ID']}: trạng thái không hợp lệ '{status}'")
            if status in ("Resolved", "Accepted") and not (row.get("Người xác nhận") and row.get("Ngày xác nhận")):
                self.errors.append(f"{row['ID']}: {status} nhưng thiếu người hoặc ngày xác nhận")
            if status == "Accepted" and row.get("Mức chặn") != "Non-blocking":
                self.errors.append(f"{row['ID']}: chỉ QnA Non-blocking được Accepted")
            self.linked(row["ID"], row.get("Rule"), r"RULE-\d{3}", "rules")

    def check_rules(self):
        for row in self.module.rules:
            name, status = row["ID"], row.get("Trạng thái", "")
            if status not in RULE_STATUS:
                self.errors.append(f"{name}: trạng thái không hợp lệ '{status}'")
            questions = self.linked(
                name, row.get("QnA liên quan"), r"QA-\d{3}", "questions", required=status in ("Conflict", "Unknown")
            )
            sources = self.linked(
                name, row.get("Nguồn"), r"SRC-\d{3}", "sources", required=status != "Unknown" and not questions
            )
            if status == "Confirmed":
                if not questions and not any(source.get("Thẩm quyền") == "Quyết định" for source in sources):
                    self.errors.append(f"{name}: Confirmed nhưng không có nguồn 'Quyết định' hoặc QnA Resolved")
                for question in questions:
                    if question.get("Trạng thái") != "Resolved":
                        self.errors.append(f"{name}: Confirmed nhưng {question['ID']} chưa Resolved")

    def check_scenarios(self):
        for row in self.module.risks:
            self.linked(row["ID"], row.get("Rule"), r"RULE-\d{3}", "rules")
        for row in self.module.scenarios:
            self.linked(row["ID"], row.get("Rule"), r"RULE-\d{3}", "rules")
            self.linked(row["ID"], row.get("Rủi ro"), r"RISK-\d{3}", "risks")

    def check_cases(self):
        covered_rules, covered_scenarios = set(), set()
        for row in self.module.cases:
            name = row["TC ID"]
            for field in CASE_FIELDS:
                if not row.get(field):
                    self.errors.append(f"{name}: thiếu {field}")
            exploratory = "[EXPLORATORY]" in row.get("Title", "")
            for rule in self.linked(name, row.get("Rule ID"), r"RULE-\d{3}", "rules"):
                covered_rules.add(rule["ID"])
                if rule.get("Trạng thái") != "Confirmed" and not exploratory:
                    self.errors.append(f"{name}: {rule['ID']} chưa Confirmed")
            self.linked(name, row.get("Source"), r"SRC-\d{3}", "sources")
            self.linked(name, row.get("Risk"), r"RISK-\d{3}", "risks")
            for scenario in self.linked(name, row.get("Scenario"), r"TS_[A-Z0-9_]+_\d{3}", "scenarios"):
                covered_scenarios.add(scenario["ID"])
            self.linked(name, row.get("Test Data"), r"DATA-\d{3}", "data", required=False)
        in_scenario = {item for row in self.module.scenarios for _, item in refs(row.get("Rule"), r"RULE-\d{3}")}
        for rule in self.module.rules:
            if rule.get("Trạng thái") != "Confirmed":
                self.gaps.append(f"{rule['ID']}: {rule.get('Trạng thái')}, chưa thiết kế test pass/fail")
            elif rule["ID"] not in in_scenario:
                self.gaps.append(f"{rule['ID']}: chưa có scenario")
            elif rule["ID"] not in covered_rules:
                self.gaps.append(f"{rule['ID']}: chưa có test case")
        for scenario in self.module.scenarios:
            if scenario["ID"] not in covered_scenarios:
                self.gaps.append(f"{scenario['ID']}: chưa có test case")


def main():
    project, _, name = sys.argv[1].partition("/")
    checker = Checker(project, name)
    checker.run()
    m = checker.module
    print(f"{project}/{name}: {len(m.sources)} nguồn, {len(m.rules)} rule, {len(m.questions)} QnA, "
          f"{len(m.risks)} rủi ro, {len(m.scenarios)} scenario, {len(m.cases)} test case, {len(m.data)} dataset")
    for title, items in (("LỖI", checker.errors), ("GAP", checker.gaps)):
        print(f"\n{title}: {len(items)}")
        for item in items:
            print(f"- {item}")
    return 1 if checker.errors else 0


if __name__ == "__main__":
    sys.exit(main())
