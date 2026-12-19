# System Health Snapshot

A simple Python script built using only the standard library (`os`, `shutil`, `datetime`) to generate a quick system health report.

## Features
- Shows total, used, and free disk space in readable units (`KB`, `MB`, `GB`)
- Calculates the total size of any folder
- Lists the top 5 largest files
- Saves timestamped summaries to `health_log.txt` without overwriting old entries
- Handles missing folders gracefully without crashing

## How to Run
python monitor.py

Press Enter to scan the current folder, or paste any folder path.
