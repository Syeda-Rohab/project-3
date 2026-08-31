# Morning Brief Script
# This script runs on a schedule to gather progress and update progress.md

$progressPath = Join-Path -Path (Get-Location) -ChildPath "progress.md"

# Read existing progress
if (Test-Path $progressPath) {
    $content = Get-Content $progressPath
} else {
    $content = @("## Progress Log", "", "No progress recorded yet.")
}

# Gather TODO comments from the repo
$todoComments = @()
$files = Get-ChildItem -Recurse -Filter "*.ps1,*.js,*.ts,*.py" -ErrorAction SilentlyContinue
foreach ($file in $files) {
    $lines = Get-Content $file.FullName
    foreach ($line in $lines) {
        if ($line -match "# TODO") {
            $todoComments += "$($file.Name): $line"
        }
    }
}

# Gather last day's commits (using git)
$recentCommits = @()
try {
    $commits = git log --since="1 day ago" --oneline -5 -ErrorAction SilentlyContinue
    if ($commits) {
        $recentCommits = $commits -split "`n" | ForEach-Object { "- $_" }
    }
} catch {
    # Git not available, skip
}

# Create summary
$date = Get-Date -Format "yyyy-MM-dd"
$summary = @()
$summary += "## $date"
$summary += ""
if ($todoComments.Count -gt 0) {
    $summary += "**TODO Comments Found:**"
    $summary += $todoComments
    $summary += ""
}
if ($recentCommits.Count -gt 0) {
    $summary += "**Recent Commits (last day):**"
    $summary += $recentCommits
    $summary += ""
} else {
    $summary += "**Recent Commits:** None found."
    $summary += ""
}
$summary += ""

# Check what's already recorded to avoid duplication
$recordedDates = @()
foreach ($line in $content) {
    if ($line -match "^## (\d{4}-\d{2}-\d{2})") {
        $recordedDates += $Matches[1]
    }
}

# Only add if this date hasn't been recorded yet
if (-not ($date -in $recordedDates)) {
    # Insert summary before the last line (or append if file is small)
    $newContent = $content
    $newContent += $summary
    
    # Write updated progress
    $newContent | Out-File -FilePath $progressPath -Encoding utf8
    Write-Output "Progress updated for $date"
} else {
    Write-Output "Progress for $date already recorded. No changes made."
}