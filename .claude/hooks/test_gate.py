"""Run: python3 -m unittest discover -s .claude/hooks"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HOOK = Path(__file__).with_name("gate.py")


class GateTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.base = self.root / "projects/demo"
        self.put("sources/M1/raw/a.md", "a")
        self.put("sources/M1/raw/b.md", "b")

    def put(self, name, text):
        path = self.base / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def request(self, gate, *files):
        self.put(f"QC/M1/approvals/{gate}-request.md", "# r\n\n## Files\n\n" + "".join(f"- `{f}`\n" for f in files))

    def hook(self, payload):
        env = {**os.environ, "CLAUDE_PROJECT_DIR": str(self.root)}
        return subprocess.run([sys.executable, str(HOOK)], input=payload, text=True, capture_output=True, env=env)

    def say(self, prompt):
        return self.hook(json.dumps({"hook_event_name": "UserPromptSubmit", "prompt": prompt})).stdout

    def blocked(self, tool, **args):
        if "file_path" in args:
            args["file_path"] = str(self.base / args["file_path"])
        result = self.hook(json.dumps({"hook_event_name": "PreToolUse", "tool_name": tool, "tool_input": args}))
        self.assertIn(result.returncode, (0, 2), result.stderr)
        self.assertNotIn("hook lỗi", result.stderr)
        return result.returncode == 2

    def test_g0_covers_only_listed_unchanged_files(self):
        self.assertTrue(self.blocked("Read", file_path="sources/M1/raw/a.md"))
        self.request("G0", "sources/M1/raw/a.md")
        self.assertIn("Đã ghi nhận", self.say("DUYET G0 demo/M1"))
        self.assertFalse(self.blocked("Read", file_path="sources/M1/raw/a.md"))
        self.assertTrue(self.blocked("Read", file_path="sources/M1/raw/b.md"))
        self.assertFalse(self.blocked("Write", file_path="QC/M1/01-rules/r.md"))
        self.assertTrue(self.blocked("Write", file_path="sources/M1/raw/a.md"))
        self.put("sources/M1/raw/a.md", "changed")
        self.assertTrue(self.blocked("Read", file_path="sources/M1/raw/a.md"))

    def test_run_needs_g1_and_g2(self):
        self.put("QC/M1/04-testcases/tc.md", "tc")
        self.request("G1", "QC/M1/04-testcases/tc.md")
        self.assertTrue(self.blocked("Write", file_path="QC/M1/05-runs/PLAN-001.md"))
        self.say("duyệt g1 demo/M1")
        self.assertFalse(self.blocked("Write", file_path="QC/M1/05-runs/PLAN-001.md"))
        self.assertTrue(self.blocked("Write", file_path="QC/M1/05-runs/RUN-001.md"))
        self.put("QC/M1/05-runs/PLAN-001.md", "plan")
        self.request("G2", "QC/M1/05-runs/PLAN-001.md")
        self.say("DUYET G2 demo/M1")
        self.assertFalse(self.blocked("Write", file_path="QC/M1/05-runs/RUN-001.md"))
        self.say("THU HOI G1 demo/M1")
        self.assertTrue(self.blocked("Write", file_path="QC/M1/05-runs/RUN-001.md"))

    def test_completed_report_needs_g4(self):
        self.assertTrue(self.blocked("Write", file_path="QC/M1/08-reports/COMPLETED-20260101_v1.md"))
        self.assertFalse(self.blocked("Write", file_path="QC/M1/08-reports/M1_report_20260101_v1.md"))

    def test_only_exact_command_approves(self):
        self.request("G0", "sources/M1/raw/a.md")
        for prompt in ("ok", "ghi chú: DUYET G0 demo/M1", "DUYET G0 demo/M1 nhé", "DUYET G0 ../M1"):
            self.assertEqual("", self.say(prompt))
        self.assertIn("Đã ghi nhận", self.say("<ide_opened_file>x</ide_opened_file>\nDUYET G0 demo/M1"))

    def test_invalid_requests_are_refused(self):
        self.assertIn("KHÔNG", self.say("DUYET G0 demo/M1"))
        self.request("G0")
        self.assertIn("KHÔNG", self.say("DUYET G0 demo/M1"))
        self.request("G0", "../../outside.md")
        self.assertIn("KHÔNG", self.say("DUYET G0 demo/M1"))

    def test_agent_cannot_write_approval_log(self):
        self.assertTrue(self.blocked("Write", file_path="QC/M1/approvals/approvals.jsonl"))
        self.assertTrue(self.blocked("Bash", command="echo x >> projects/demo/QC/M1/approvals/approvals.jsonl"))
        self.assertFalse(self.blocked("Write", file_path="QC/M1/approvals/G0-request.md"))

    def test_bash(self):
        self.assertFalse(self.blocked("Bash", command="ls -la projects/demo/sources/M1/raw"))
        self.assertTrue(self.blocked("Bash", command="cat projects/demo/sources/M1/raw/a.md"))
        self.assertTrue(self.blocked("Bash", command="ls x; cat projects/demo/sources/M1/raw/a.md"))
        self.assertTrue(self.blocked("Bash", command="echo x > projects/demo/QC/M1/05-runs/RUN-001.md"))
        self.assertFalse(self.blocked("Bash", command="git status"))

    def external(self, tool, args, event="PreToolUse"):
        payload = {"hook_event_name": event, "tool_name": tool, "tool_input": args, "tool_response": "WAL-9"}
        result = self.hook(json.dumps(payload))
        self.assertNotIn("hook lỗi", result.stderr)
        return "deny" if result.returncode == 2 else "ask" if '"ask"' in result.stdout else "allow"

    def test_external_read_follows_g0_links(self):
        tool = "mcp__atlassian__getJiraIssue"
        self.assertEqual("ask", self.external(tool, {"issueIdOrKey": "WAL-1"}))
        self.request("G0", "sources/M1/raw/a.md", "jira:WAL-1", "sheets:abc")
        self.assertIn("2 link", self.say("DUYET G0 demo/M1"))
        self.assertEqual("allow", self.external(tool, {"issueIdOrKey": "WAL-1"}))
        self.assertEqual("ask", self.external(tool, {"issueIdOrKey": "WAL-2"}))
        self.assertEqual("allow", self.external("mcp__claude_ai_Google_Sheets__get_values", {"spreadsheetId": "abc"}))
        self.assertEqual("allow", self.external("mcp__atlassian__listJiraProjects", {}))

    def test_external_write_must_match_g3_and_runs_once(self):
        tool = "mcp__atlassian__createJiraIssue"
        args = {"projectKey": "WAL", "summary": "Lỗi"}
        self.assertEqual("deny", self.external(tool, args))
        pub = "QC/M1/09-publish/PUB-001.json"
        self.put(pub, json.dumps([{"tool": "createJiraIssue", "args": args}]))
        self.request("G3", pub)
        self.assertEqual("deny", self.external(tool, args))
        self.say("DUYET G3 demo/M1")
        self.assertEqual("deny", self.external(tool, {**args, "summary": "Khác"}))
        self.assertEqual("allow", self.external(tool, args))
        self.external(tool, args, event="PostToolUse")
        self.assertEqual("deny", self.external(tool, args))
        self.assertTrue(self.blocked("Write", file_path="QC/M1/approvals/publish-log.jsonl"))

    def test_unknown_external_tool_counts_as_write(self):
        self.assertEqual("deny", self.external("mcp__atlassian__transitionJiraIssue", {}))
        self.assertEqual("deny", self.external("mcp__claude_ai_Google_Sheets__batch_clear_values", {}))

    def test_bad_input_fails_closed(self):
        self.assertEqual(2, self.hook("not json").returncode)


if __name__ == "__main__":
    unittest.main()
