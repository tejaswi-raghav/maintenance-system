import sqlite3
from datetime import datetime, timedelta

conn = sqlite3.connect("maintenance.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS equipment (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    last_service DATE,
    interval_days INTEGER
)
""")

conn.commit()

# Add equipment
def add_equipment(name, last_service, interval_days):
    cursor.execute(
        "INSERT INTO equipment (name, last_service, interval_days) VALUES (?, ?, ?)",
        (name, last_service, interval_days)
    )
    conn.commit()

# Calculate next service
def check_next_service():
    cursor.execute("SELECT name, last_service, interval_days FROM equipment")
    rows = cursor.fetchall()

    for name, last_service, interval in rows:
        last_date = datetime.strptime(last_service, "%Y-%m-%d")
        next_service = last_date + timedelta(days=interval)

        if next_service < datetime.today():
            print(f"{name} is OVERDUE for maintenance!")
        else:
            print(f"{name} next service due: {next_service.date()}")

# Example usage
add_equipment("Generator", "2025-12-01", 180)
add_equipment("Air Compressor", "2026-01-15", 120)

check_next_service()
