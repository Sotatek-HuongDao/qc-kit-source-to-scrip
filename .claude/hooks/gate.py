"""Records gate approvals typed by the user, blocks calls that lack them, and logs what was published."""
import getpass
import hashlib
import json
import os
import re
import sys
import unicodedata
from datetime import datetime
from pathlib import Path

ROOT = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).parents[2]).resolve()
NAME = r"[A-Za-z0-9][A-Za-z0-9_-]*"
COMMAND = re.compile(rf"(DUYET|DUYỆT|THU HOI|THU HỒI)\s+(G[0-4])\s+({NAME})/({NAME})", re.I)
IDE_CONTEXT = re.compile(r"<(ide_\w+)>.*?</\1>", re.S)
LISTED = re.compile(r"^\s*-\s+`([^`]+)`\s*$", re.M)
LINK = re.compile(r"(?:jira|sheets|drive):(\S+)")

PROJECT = rf"projects/(?P<project>{NAME})/"
MODULE = rf"(?P<module>{NAME})"
RAW = re.compile(rf"{PROJECT}(?:sources/{MODULE}/raw|BA/(?P<ba>{NAME}))(?:/|$)", re.I)
GATED_WRITES = [
    (re.compile(rf"{PROJECT}sources/{MODULE}/source-register", re.I), ["G0"]),
    (re.compile(rf"{PROJECT}sources/{MODULE}/snapshots/", re.I), ["G0"]),
    (re.compile(rf"{PROJECT}QC/{MODULE}/01-rules/", re.I), ["G0"]),
    (re.compile(rf"{PROJECT}QC/{MODULE}/05-runs/PLAN-", re.I), ["G1"]),
    (re.compile(rf"{PROJECT}QC/{MODULE}/05-runs/RUN-", re.I), ["G1", "G2"]),
    (re.compile(rf"{PROJECT}QC/{MODULE}/08-reports/COMPLETED-", re.I), ["G4"]),
]
EXTERNAL = re.compile(r"mcp__.*(jira|atlassian|sheets|drive).*__(?P<name>\w+)", re.I)
EXTERNAL_READ = re.compile(r"(get|list|lookup|search|download|read)", re.I)
NO_CONTENT = re.compile(
    r"getAccessibleAtlassianResources|getJiraCurrentUser|lookupJiraAccountId|listJiraProjects|listJiraProjectIssueTypesMetadata"
    r"|getJiraIssueTypeMetaWithFields|listJiraIssueLinkTypes|listJiraStatuses|listJiraProjectComponents"
)
HOOK_LOGS = ("approvals.jsonl", "publish-log.jsonl")
LIST_ONLY = re.compile(r"\s*ls(\s[^;&|<>`$\n]*)?")


class Ask(str):
    """A reason to ask the user instead of blocking."""


def log_path(project, module):
    return ROOT / "projects" / project / "QC" / module / "approvals" / "approvals.jsonl"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def record(gate, project, module, approve):
    base = ROOT / "projects" / project
    request = log_path(project, module).parent / f"{gate}-request.md"
    if not request.is_file():
        return f"KHÔNG ghi nhận: chưa có {request.relative_to(ROOT)}."
    files, links = {}, []
    if approve:
        listed = LISTED.findall(request.read_text(encoding="utf-8").partition("## Files")[2])
        if not listed:
            return f"KHÔNG ghi nhận: {request.name} chưa liệt kê file nào trong mục Files."
        for name in listed:
            if LINK.fullmatch(name):
                links.append(LINK.fullmatch(name).group(1))
                continue
            path = (base / name).resolve()
            if base not in path.parents or not path.is_file():
                return f"KHÔNG ghi nhận: file không hợp lệ hoặc không tồn tại: {name}."
            files[path.relative_to(base).as_posix()] = digest(path)
    entry = {
        "gate": gate,
        "action": "approve" if approve else "revoke",
        "by": getpass.getuser(),
        "at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "request_sha256": digest(request),
        "files": files,
        "links": links,
    }
    with log_path(project, module).open("a", encoding="utf-8") as log:
        log.write(json.dumps(entry, ensure_ascii=False) + "\n")
    verb = "Đã ghi nhận duyệt" if approve else "Đã thu hồi"
    return f"{verb} {gate} cho {project}/{module} ({len(files)} file, {len(links)} link)."


def approval(gate, project, module):
    """The latest approval entry, or None when the gate is not in force."""
    log = log_path(project, module)
    if not log.is_file():
        return None
    entries = [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines() if line]
    entries = [entry for entry in entries if entry["gate"] == gate]
    if not entries or entries[-1]["action"] != "approve":
        return None
    base = ROOT / "projects" / project
    for name, expected in entries[-1]["files"].items():
        path = base / name
        if not path.is_file() or digest(path) != expected:
            return None
    return entries[-1]


def missing_gate(gates, match):
    for gate in gates:
        if approval(gate, match["project"], match["module"]) is None:
            return (
                f"{gate} của {match['project']}/{match['module']} chưa được duyệt hoặc đã hết hiệu lực. "
                f"Tạo {gate}-request.md và chờ QC gửi: DUYET {gate} {match['project']}/{match['module']}"
            )
    return None


def raw_problem(match, path=None):
    project, module = match["project"], match["module"] or match["ba"]
    entry = approval("G0", project, module)
    base = ROOT / "projects" / project
    if entry is None or (path is not None and path.relative_to(base).as_posix() not in entry["files"]):
        return f"Nguồn này chưa nằm trong G0 còn hiệu lực của {project}/{module}. Cập nhật G0-request.md và chờ QC duyệt."
    return None


def in_force(gate):
    for log in sorted(ROOT.glob("projects/*/QC/*/approvals/approvals.jsonl")):
        project, module = log.parts[-5], log.parts[-3]
        entry = approval(gate, project, module)
        if entry:
            yield project, module, entry


def approved_call(name, args):
    """Finds this exact call in an approved publish file: (publish log, log key), or None."""
    call = {"tool": name, "args": args}
    for project, module, entry in in_force("G3"):
        for file in entry["files"]:
            if not re.search(r"/09-publish/PUB-\d+\.json$", file):
                continue
            if call in json.loads((ROOT / "projects" / project / file).read_text(encoding="utf-8")):
                return log_path(project, module).with_name("publish-log.jsonl"), {"file": file, **call}
    return None


def already_published(log, key):
    if not log.is_file():
        return False
    entries = [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines() if line]
    return any(all(entry[field] == key[field] for field in key) for entry in entries)


def check_external(name, args):
    if EXTERNAL_READ.match(name):
        if NO_CONTENT.fullmatch(name):
            return None
        approved = {link for _, _, entry in in_force("G0") for link in entry["links"]}
        if any(value in approved for value in args.values() if isinstance(value, str)):
            return None
        return Ask("Nội dung này chưa nằm trong G0. Cho phép đọc một lần?")
    found = approved_call(name, args)
    if not found:
        return "Lệnh ghi này không khớp nội dung nào đã duyệt ở G3. Dùng skill qc-publish."
    if already_published(*found):
        return "Lệnh này đã chạy thành công trước đó (xem publish-log.jsonl). Không gửi lại."
    return None


def check(tool, args):
    external = EXTERNAL.fullmatch(tool)
    if external:
        return check_external(external["name"], args)

    if tool == "Bash":
        command = args.get("command", "")
        if any(name in command.lower() for name in (*HOOK_LOGS, "gate.py")):
            return "Không thao tác lịch sử duyệt hoặc gate.py bằng Bash. Dùng Read để xem."
        if LIST_ONLY.fullmatch(command):
            return None
        for match in RAW.finditer(command):
            problem = raw_problem(match)
            if problem:
                return problem
        for pattern, gates in GATED_WRITES:
            for match in pattern.finditer(command):
                problem = missing_gate(gates, match)
                if problem:
                    return problem
        return None

    target = args.get("file_path") or args.get("notebook_path") or args.get("path")
    if not target:
        return None
    path = Path(os.path.join(ROOT, target)).resolve()
    if ROOT not in path.parents:
        return None
    relative = path.relative_to(ROOT).as_posix()

    raw = RAW.match(relative)
    if tool in ("Read", "Grep"):
        return raw_problem(raw, path if tool == "Read" else None) if raw else None
    if raw:
        return "Không sửa file nguồn gốc hoặc tài liệu BA."
    if path.name.lower() in HOOK_LOGS:
        return "Chỉ hook được ghi file lịch sử này."
    for pattern, gates in GATED_WRITES:
        match = pattern.match(relative)
        if match:
            return missing_gate(gates, match)
    return None


def main():
    data = json.load(sys.stdin)
    if data["hook_event_name"] == "UserPromptSubmit":
        prompt = unicodedata.normalize("NFC", IDE_CONTEXT.sub("", data["prompt"])).strip()
        match = COMMAND.fullmatch(prompt)
        if match:
            action, gate, project, module = match.groups()
            print(record(gate.upper(), project, module, action.upper().startswith("DUY")))
        return
    if data["hook_event_name"] == "PostToolUse":
        external = EXTERNAL.fullmatch(data["tool_name"])
        found = external and approved_call(external["name"], data["tool_input"])
        if found:
            log, key = found
            response = json.dumps(data.get("tool_response"), ensure_ascii=False)[:2000]
            entry = {**key, "at": datetime.now().astimezone().isoformat(timespec="seconds"), "response": response}
            with log.open("a", encoding="utf-8") as file:
                file.write(json.dumps(entry, ensure_ascii=False) + "\n")
        return
    problem = check(data["tool_name"], data["tool_input"])
    if isinstance(problem, Ask):
        output = {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permissionDecisionReason": problem}
        print(json.dumps({"hookSpecificOutput": output}, ensure_ascii=False))
    elif problem:
        print(problem, file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        # Exit code 2 blocks the call; any other code would let it through.
        print(f"Gate hook lỗi, đã chặn để an toàn: {error}", file=sys.stderr)
        sys.exit(2)
