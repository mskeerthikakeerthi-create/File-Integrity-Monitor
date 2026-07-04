# File Integrity Monitor

A real-time File Integrity Monitoring (FIM) system built with Python to detect unauthorized file changes and record security events through a live dashboard.

The application monitors files using SHA-256 hashing, detects file creation, modification, and deletion events, assigns severity levels, stores events in SQLite, and generates CSV and PDF security reports.

## Features

- Real-time file system monitoring
- SHA-256 file integrity verification
- Baseline creation and management
- Detection of created, modified, and deleted files
- Duplicate event handling
- Security event severity classification
- SQLite event storage
- Timestamped security logging
- Live GUI security dashboard
- Start and stop monitoring controls
- Automatic dashboard refresh
- Security event statistics
- Recent security events table
- CSV report export
- PDF security report generation

## Severity Classification

| Event Type | Severity |
|---|---|
| CREATED | MEDIUM |
| MODIFIED | HIGH |
| DELETED | CRITICAL |

## Technology Stack

- Python 3.11
- Watchdog
- CustomTkinter
- SQLite
- ReportLab
- SHA-256 Hashing

## Project Structure

```text
File-Integrity-Monitor/
│
├── core/
│   ├── __init__.py
│   ├── database.py
│   ├── hash_manager.py
│   ├── monitor.py
│   └── report_generator.py
│
├── data/
│   ├── baseline.json
│   └── events.db
│
├── logs/
│   └── security.log
│
├── reports/
│   ├── security_events_*.csv
│   └── security_report_*.pdf
│
├── test_folder/
├── dashboard.py
├── main.py
├── check_database.py
├── requirements.txt
└── README.md