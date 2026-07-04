import sqlite3
import subprocess
import sys

import customtkinter as ctk
from tkinter import ttk, messagebox

from core.database import create_database
from core.hash_manager import create_baseline
from core.report_generator import export_csv_report, export_pdf_report

FOLDER_PATH = "test_folder"
BASELINE_FILE = "data/baseline.json"
DATABASE_FILE = "data/events.db"


class FileIntegrityDashboard(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("File Integrity Monitor")
        self.geometry("1250x720")

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.monitor_process = None

        create_database()

        self.create_header()
        self.create_controls()
        self.create_statistics()
        self.create_events_table()

        self.refresh_dashboard()

    def create_header(self):
        ctk.CTkLabel(
            self,
            text="FILE INTEGRITY MONITOR",
            font=ctk.CTkFont(size=28, weight="bold")
        ).pack(pady=(20, 5))

        ctk.CTkLabel(
            self,
            text="Real-Time File Change Detection Dashboard",
            font=ctk.CTkFont(size=15)
        ).pack(pady=(0, 20))

    def create_controls(self):
        frame = ctk.CTkFrame(self)
        frame.pack(fill="x", padx=25, pady=10)

        self.status_label = ctk.CTkLabel(
            frame,
            text="Status: STOPPED",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        self.status_label.pack(
            side="left",
            padx=20,
            pady=20
        )

        ctk.CTkButton(
            frame,
            text="Create Baseline",
            command=self.create_new_baseline
        ).pack(side="left", padx=10)

        self.start_button = ctk.CTkButton(
            frame,
            text="Start Monitoring",
            command=self.start_monitor
        )
        self.start_button.pack(side="left", padx=10)
        
        ctk.CTkButton(
            frame,
            text="Export CSV",
            command=self.export_csv
        ).pack(side="left", padx=10)
        
        ctk.CTkButton(
            frame,
            text="Export PDF",
            command=self.export_pdf
        ).pack(side="left", padx=10)

        self.stop_button = ctk.CTkButton(
            frame,
            text="Stop Monitoring",
            command=self.stop_monitor,
            state="disabled"
        )
        self.stop_button.pack(side="left", padx=10)

        ctk.CTkButton(
            frame,
            text="Refresh Dashboard",
            command=self.refresh_dashboard
        ).pack(side="left", padx=10)

    def create_statistics(self):
        frame = ctk.CTkFrame(self)
        frame.pack(fill="x", padx=25, pady=10)

        self.total_card = self.create_card(
            frame,
            "TOTAL EVENTS"
        )

        self.created_card = self.create_card(
            frame,
            "CREATED"
        )

        self.modified_card = self.create_card(
            frame,
            "MODIFIED"
        )

        self.deleted_card = self.create_card(
            frame,
            "DELETED"
        )

    def create_card(self, parent, title):
        card = ctk.CTkFrame(parent)

        card.pack(
            side="left",
            expand=True,
            fill="both",
            padx=8,
            pady=15
        )

        ctk.CTkLabel(
            card,
            text=title,
            font=ctk.CTkFont(
                size=14,
                weight="bold"
            )
        ).pack(pady=(15, 5))

        value = ctk.CTkLabel(
            card,
            text="0",
            font=ctk.CTkFont(
                size=26,
                weight="bold"
            )
        )
        value.pack(pady=(0, 15))

        return value

    def create_events_table(self):
        frame = ctk.CTkFrame(self)

        frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(10, 25)
        )

        ctk.CTkLabel(
            frame,
            text="RECENT SECURITY EVENTS",
            font=ctk.CTkFont(
                size=18,
                weight="bold"
            )
        ).pack(pady=15)

        columns = (
            "id",
            "timestamp",
            "event_type",
            "severity",
            "file_path"
        )

        self.events_table = ttk.Treeview(
            frame,
            columns=columns,
            show="headings",
            height=12
        )

        self.events_table.heading(
            "id",
            text="ID"
        )

        self.events_table.heading(
            "timestamp",
            text="Timestamp"
        )

        self.events_table.heading(
            "event_type",
            text="Event Type"
        )

        self.events_table.heading(
            "severity",
            text="Severity"
        )

        self.events_table.heading(
            "file_path",
            text="File Path"
        )

        self.events_table.column(
            "id",
            width=50,
            anchor="center"
        )

        self.events_table.column(
            "timestamp",
            width=170,
            anchor="center"
        )

        self.events_table.column(
            "event_type",
            width=120,
            anchor="center"
        )

        self.events_table.column(
            "severity",
            width=120,
            anchor="center"
        )

        self.events_table.column(
            "file_path",
            width=500
        )

        self.events_table.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )

    def export_csv(self):
         try:
             report_file = export_csv_report()

             messagebox.showinfo(
                 "CSV Export Successful",
                 f"Report saved successfully!\n\n{report_file}"
        )

         except Exception as error:
             messagebox.showerror(
                 "Export Error",
                  str(error)
        )
    
    def export_pdf(self):
        try:
            report_file = export_pdf_report()

            messagebox.showinfo(
                "PDF Export Successful",
                f"Report saved successfully!\n\n{report_file}"
            )

        except Exception as error:
            messagebox.showerror(
                "Export Error",
                str(error)
            )

    def create_new_baseline(self):
        try:
            create_baseline(
                FOLDER_PATH,
                BASELINE_FILE
            )

            messagebox.showinfo(
                "Success",
                "Baseline created successfully!"
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                str(error)
            )

    def start_monitor(self):
        if self.monitor_process is not None:
            return

        try:
            self.monitor_process = subprocess.Popen(
                [sys.executable, "main.py"]
            )

            self.status_label.configure(
                text="Status: MONITORING"
            )

            self.start_button.configure(
                state="disabled"
            )

            self.stop_button.configure(
                state="normal"
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                str(error)
            )

    def stop_monitor(self):
        if self.monitor_process is None:
            return

        self.monitor_process.terminate()
        self.monitor_process = None

        self.status_label.configure(
            text="Status: STOPPED"
        )

        self.start_button.configure(
            state="normal"
        )

        self.stop_button.configure(
            state="disabled"
        )

        self.refresh_dashboard()

    def get_event_count(self, event_type=None):
        connection = sqlite3.connect(
            DATABASE_FILE
        )

        cursor = connection.cursor()

        if event_type is None:
            cursor.execute(
                "SELECT COUNT(*) FROM security_events"
            )
        else:
            cursor.execute(
                """
                SELECT COUNT(*)
                FROM security_events
                WHERE event_type = ?
                """,
                (event_type,)
            )

        count = cursor.fetchone()[0]

        connection.close()

        return count

    def refresh_dashboard(self):
        self.total_card.configure(
            text=str(
                self.get_event_count()
            )
        )

        self.created_card.configure(
            text=str(
                self.get_event_count("CREATED")
            )
        )

        self.modified_card.configure(
            text=str(
                self.get_event_count("MODIFIED")
            )
        )

        self.deleted_card.configure(
            text=str(
                self.get_event_count("DELETED")
            )
        )

        for row in self.events_table.get_children():
            self.events_table.delete(row)

        connection = sqlite3.connect(
            DATABASE_FILE
        )

        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                id,
                timestamp,
                event_type,
                severity,
                file_path
            FROM security_events
            ORDER BY id DESC
            LIMIT 20
        """)

        events = cursor.fetchall()

        connection.close()

        for event in events:
            self.events_table.insert(
                "",
                "end",
                values=event
            )

        self.after(
            3000,
            self.refresh_dashboard
        )

    def close_application(self):
        if self.monitor_process is not None:
            self.monitor_process.terminate()

        self.destroy()


if __name__ == "__main__":
    app = FileIntegrityDashboard()

    app.protocol(
        "WM_DELETE_WINDOW",
        app.close_application
    )

    app.mainloop()