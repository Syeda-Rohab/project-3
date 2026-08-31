#!/usr/bin/env python3
"""Morning brief - scheduled loop that reads progress.md and updates it."""

import os
import subprocess
import datetime
import re

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROGRESS_PATH = os.path.join(SCRIPT_DIR, "progress.md")


def read_progress():
    """Read existing progress.md content."""
    if os.path.exists(PROGRESS_PATH):
        with open(PROGRESS_PATH, "r", encoding="utf-8") as f:
            return f.read()
    return "# Progress Log\n\n"


def gather_todo_comments():
    """Gather TODO comments from the repo."""
    todo_comments = []
    for root, dirs, files in os.walk(SCRIPT_DIR):
        # Skip .git directory
        if ".git" in dirs:
            dirs.remove(".git")
        for f in files:
            filepath = os.path.join(root, f)
            try:
                with open(filepath, "r", encoding="utf-8", errors="ignore") as fh:
                    for i, line in enumerate(fh, 1):
                        if "# TODO" in line:
                            todo_comments.append(f"{f}:{i} {line.strip()}")
            except Exception:
                continue
    return todo_comments


def gather_recent_commits():
    """Gather last day's commits using git."""
    try:
        result = subprocess.run(
            ["git", "log", "--since=" + (datetime.datetime.now()
                                         .replace(hour=0, minute=0, second=0)
                                         .isoformat()), "--oneline", "-5"],
            capture_output=True, text=True, cwd=SCRIPT_DIR,
            timeout=30
        )
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout.strip().split("\n")
    except Exception:
        pass
    return []


def main():
    """Main entry point for the morning brief loop."""
    # Read existing progress
    content = read_progress()

    # Get current date
    date_str = datetime.datetime.now().strftime("%Y-%m-%d")

    # Check if this date already recorded
    date_pattern = re.compile(r"^## (\d{4}-\d{2}-\d{2})$", re.MULTILINE)
    recorded_dates = date_pattern.findall(content)

    if date_str in recorded_dates:
        print(f"Progress for {date_str} already recorded. No changes made.")
        return

    # Gather TODO comments and recent commits
    todo_comments = gather_todo_comments()
    recent_commits = gather_recent_commits()

    # Build summary
    summary_lines = [f"## {date_str}", ""]

    if todo_comments:
        summary_lines.append("**TODO Comments Found:**")
        for tc in todo_comments:
            summary_lines.append(tc)
        summary_lines.append("")

    if recent_commits:
        summary_lines.append("**Recent Commits (last day):**")
        for commit in recent_commits:
            summary_lines.append(f"- {commit}")
        summary_lines.append("")
    else:
        summary_lines.append("**Recent Commits:** None found.")
        summary_lines.append("")

    summary_lines.append("")

    # Append summary to progress
    new_content = content + "\n".join(summary_lines) + "\n"

    # Write updated progress
    with open(PROGRESS_PATH, "w", encoding="utf-8") as f:
        f.write(new_content)

    print(f"Progress updated for {date_str}")


if __name__ == "__main__":
    main()