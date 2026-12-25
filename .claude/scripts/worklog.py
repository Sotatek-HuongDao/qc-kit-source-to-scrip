"""Work log of skill runs, one JSONL file per device.

Usage:
  worklog.py start <project-id> <skill> [input ...]        prints the run ID
  worklog.py end <project-id> <run-id> <status> [output ...]
  worklog.py collect <project-id>                          rebuilds agent-work-log.md
"""
import getpass
import json
import socket
import sys
from datetime import datetime

from artifacts import ROOT

HEADER = "| Thành viên | Skill | Trạng thái | Input | Output | Bắt đầu | Kết thúc | Phút |\n|---|---|---|---|---|---|---|---|"


def load(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line] if path.is_file() else []


def save(path, entries):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(entry, ensure_ascii=False) + "\n" for entry in entries), encoding="utf-8")


def collect(folder, target):
    entries = [entry for path in sorted(folder.glob("worklog_*.jsonl")) for entry in load(path)]
    text = "# Agent Work Log\n\nTự sinh bởi `worklog.py collect` từ `agent-work-log.local/`. Không sửa tay.\n"
    for device in sorted({entry["device"] for entry in entries}):
        text += f"\n## {device}\n\n{HEADER}\n"
        for e in sorted((e for e in entries if e["device"] == device), key=lambda e: e["start"]):
            files = ["<br>".join(e[key]) or "-" for key in ("input", "output")]
            minutes = "" if e["minutes"] is None else str(e["minutes"])
            text += "| " + " | ".join([e["member"], e["skill"], e["status"], *files, e["start"], e["end"] or "", minutes]) + " |\n"
    target.write_text(text, encoding="utf-8")
    print(f"{len(entries)} lượt chạy → {target.relative_to(ROOT)}")


def main():
    command, project, *args = sys.argv[1:]
    lead = ROOT / "projects" / project / "qc-lead"
    if not lead.is_dir():
        sys.exit(f"Không có dự án {project}")
    folder, device = lead / "agent-work-log.local", socket.gethostname().split(".")[0]
    path, now = folder / f"worklog_{device}.jsonl", datetime.now().astimezone()
    if command == "collect":
        return collect(folder, lead / "agent-work-log.md")
    entries = load(path)
    if command == "start":
        run_id = f"run-{now:%Y%m%d-%H%M%S-%f}"
        entries.append({
            "run_id": run_id, "device": device, "member": getpass.getuser(), "skill": args[0], "status": "Running",
            "input": args[1:], "output": [], "start": now.isoformat(timespec="seconds"), "end": None, "minutes": None,
        })
        print(run_id)
    else:
        entry = next((e for e in entries if e["run_id"] == args[0]), None)
        if entry is None:
            sys.exit(f"Không có {args[0]}")
        minutes = round((now - datetime.strptime(entry["start"], "%Y-%m-%dT%H:%M:%S%z")).total_seconds() / 60, 1)
        entry.update(status=args[1], output=args[2:], end=now.isoformat(timespec="seconds"), minutes=minutes)
    save(path, entries)


if __name__ == "__main__":
    main()
