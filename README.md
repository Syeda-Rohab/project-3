# Project 3: Morning Brief with Memory

A scheduled loop that runs once, reads progress.md, gathers TODO comments and the last day's commits, writes a short summary, and updates progress.md with what it found and the date.

## Memory Mechanism

The second run clearly builds on the first — it does not repeat what it already recorded. This proves the "spine" works: if the second run starts from nothing, the loop has no memory yet.

## How It Works

1. **First run**: Reads `progress.md`, gathers TODO comments and last day's commits, writes a summary, and updates `progress.md` with the date.
2. **Second run**: Checks `progress.md` for the current date; if already present, exits early without repeating. This is the memory mechanism.

## Files

- `script.ps1` - PowerShell version of the loop
- `morning_brief.py` - Python version of the loop
- `progress.md` - Progress log with dated sections
- `AGENTS.md` - Guidelines for future agents