import csv
import os
import sqlite3
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

DATABASE_FILE = "data/events.db"
REPORTS_FOLDER = "reports"


def export_csv_report():
    os.makedirs(REPORTS_FOLDER, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    report_file = os.path.join(
        REPORTS_FOLDER,
        f"security_events_{timestamp}.csv"
    )

    connection = sqlite3.connect(DATABASE_FILE)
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
    """)

    events = cursor.fetchall()
    connection.close()

    with open(
        report_file,
        "w",
        newline="",
        encoding="utf-8"
    ) as csv_file:

        writer = csv.writer(csv_file)

        writer.writerow([
            "Event ID",
            "Timestamp",
            "Event Type",
            "Severity",
            "File Path"
        ])

        writer.writerows(events)

    return report_file
def export_pdf_report():
    os.makedirs(REPORTS_FOLDER, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    report_file = os.path.join(
        REPORTS_FOLDER,
        f"security_report_{timestamp}.pdf"
    )

    connection = sqlite3.connect(DATABASE_FILE)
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
    """)

    events = cursor.fetchall()
    connection.close()

    document = SimpleDocTemplate(
        report_file,
        pagesize=landscape(A4)
    )

    styles = getSampleStyleSheet()
    content = []

    content.append(
        Paragraph(
            "File Integrity Monitor - Security Report",
            styles["Title"]
        )
    )

    content.append(Spacer(1, 20))

    content.append(
        Paragraph(
            f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            styles["Normal"]
        )
    )

    content.append(Spacer(1, 20))

    table_data = [
        [
            "Event ID",
            "Timestamp",
            "Event Type",
            "Severity",
            "File Path"
        ]
    ]

    table_data.extend(events)

    table = Table(
        table_data,
        colWidths=[60, 130, 90, 90, 300]
    )

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("BOTTOMPADDING", (0, 0), (-1, 0), 10),
            ("TOPPADDING", (0, 0), (-1, 0), 10)
        ])
    )

    content.append(table)

    document.build(content)

    return report_file