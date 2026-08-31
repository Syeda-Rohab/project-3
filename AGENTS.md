# AGENTS.md - Loop Project

## Running the scheduled loop

1. **First run**: `powershell script.ps1`
   - Reads `progress.md`, gathers TODO comments and last day's commits
   - Writes a summary and updates `progress.md` with the date
   - Creates `progress.md` if it doesn't exist

2. **Second run**: `powershell script.ps1`
   - Does **not** repeat what was already recorded
   - Checks `progress.md` for the current date; if already present, exits early
   - This proves the "spine" (memory) works — second run builds on first

## Progress file format (`progress.md`)

- Markdown file with dated sections (`## YYYY-MM-DD`)
- Each run adds a new date section only if that date hasn't been recorded
- Contains: TODO comments found, recent git commits from the last day

## Key behaviors

- **Memory**: The script checks `progress.md` for existing dates before writing. If the date exists, it skips — this is the memory mechanism.
- **No paid tools**: Uses only git (for commits) and built-in file I/O. No external services.
- **Idempotent**: Running multiple times on the same day preserves the first recording and avoids duplicates.