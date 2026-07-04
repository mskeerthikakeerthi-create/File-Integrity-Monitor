import json
import time
import threading
from datetime import datetime

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from core.hash_manager import calculate_file_hash
from core.database import save_event


SEVERITY_MAP = {
    "CREATED": "MEDIUM",
    "MODIFIED": "HIGH",
    "DELETED": "CRITICAL"
}


def log_security_event(event_type, file_path):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    severity = SEVERITY_MAP.get(event_type, "INFO")

    log_message = (
        f"[{timestamp}] "
        f"[{event_type}] "
        f"[{severity}] "
        f"{file_path}"
    )

    print(log_message)

    with open("logs/security.log", "a") as log_file:
        log_file.write(log_message + "\n")

    save_event(event_type, severity, file_path)


class FileIntegrityHandler(FileSystemEventHandler):

    def __init__(self, baseline_file):
        self.baseline_file = baseline_file

        with open(baseline_file, "r") as file:
            self.baseline = json.load(file)

        self.timers = {}
        self.last_alerted_hash = {}

    def save_baseline(self):
        with open(self.baseline_file, "w") as file:
            json.dump(self.baseline, file, indent=4)

    def on_created(self, event):
        if event.is_directory:
            return

        file_path = event.src_path

        try:
            time.sleep(1)

            file_hash = calculate_file_hash(file_path)

            self.baseline[file_path] = file_hash
            self.last_alerted_hash[file_path] = file_hash

            self.save_baseline()

            log_security_event("CREATED", file_path)

        except (FileNotFoundError, PermissionError):
            pass

    def on_modified(self, event):
        if event.is_directory:
            return

        file_path = event.src_path

        if file_path not in self.baseline:
            return

        if file_path in self.timers:
            self.timers[file_path].cancel()

        timer = threading.Timer(
            2.0,
            self.check_modified_file,
            args=[file_path]
        )

        self.timers[file_path] = timer
        timer.start()

    def check_modified_file(self, file_path):
        try:
            current_hash = calculate_file_hash(file_path)
            previous_hash = self.baseline.get(file_path)

            if current_hash == previous_hash:
                return

            if self.last_alerted_hash.get(file_path) == current_hash:
                return

            log_security_event("MODIFIED", file_path)

            self.baseline[file_path] = current_hash
            self.last_alerted_hash[file_path] = current_hash

            self.save_baseline()

        except (FileNotFoundError, PermissionError):
            pass

        finally:
            self.timers.pop(file_path, None)

    def on_deleted(self, event):
        if event.is_directory:
            return

        file_path = event.src_path

        if file_path in self.timers:
            self.timers[file_path].cancel()
            self.timers.pop(file_path, None)

        if file_path in self.baseline:
            del self.baseline[file_path]
            self.save_baseline()

        self.last_alerted_hash.pop(file_path, None)

        log_security_event("DELETED", file_path)


def start_monitoring(folder_path, baseline_file):
    event_handler = FileIntegrityHandler(baseline_file)

    observer = Observer()

    observer.schedule(
        event_handler,
        folder_path,
        recursive=True
    )

    observer.start()

    print("=" * 55)
    print("File Integrity Monitor Started")
    print("=" * 55)
    print(f"Monitoring Folder : {folder_path}")
    print("Logs File         : logs/security.log")
    print("Database          : data/events.db")
    print("Press Ctrl + C to Stop")
    print("=" * 55)

    try:
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        observer.stop()
        print("\nMonitoring Stopped.")

    observer.join()