import sqlite3


connection = sqlite3.connect("data/events.db")
cursor = connection.cursor()

cursor.execute("""
    SELECT id, timestamp, event_type, file_path
    FROM security_events
    ORDER BY id DESC
""")

events = cursor.fetchall()

print("=" * 70)
print("SECURITY EVENTS STORED IN DATABASE")
print("=" * 70)

for event in events:
    print(event)

print("=" * 70)
print(f"Total Events: {len(events)}")

connection.close()