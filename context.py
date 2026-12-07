import os
import subprocess
from datetime import datetime

from todos import todos_prompt


SEEN = {}

def git_branch() -> str:
    """Get the current git branch."""
    try:
        result = subprocess.run(["git", "branch", "--show-current"], capture_output=True, text=True, check=True)
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        return e.stderr.decode('utf-8')

def note_read(path):
    SEEN[path] = os.path.getmtime(path)

def stale_files():
    """Return a list of files that have changed since they were last read."""
    stale = []
    for path, last_mtime in SEEN.items():
        if os.path.exists(path):
            current_mtime = os.path.getmtime(path)
            if current_mtime > last_mtime:
                stale.append(path)
    return stale


def reminder():
    """The block we append to the message on every turn"""
    return {
        "role":"user",
        "content": (
            "<env>\n"
            f"time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
            f"git_branch: {git_branch()}\n"
            "</env>\n" +todo_note()
        )
    }

def stale_note():
    """Warn about the files that changes on disk since the agent read them"""
    stale = stale_files()
    if stale:
        return (
            "\n<system-reminder>\n"
            f"The following files have changed on disk since they were last read:\n"
            f"{', '.join(stale)}\n"
            "</system-reminder>\n"
        )
    return ""

def todo_note():
    plan = todos_prompt()
    if plan:
        return (
            "\n<todos>\n"
            f"The current plan is:\n"
            f"{plan}\n"
            "</todos>\n"
        )
    return ""