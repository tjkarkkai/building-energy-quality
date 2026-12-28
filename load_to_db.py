# Creates a table in the database and loads the data into the database.
import json
import sqlite3


with open("haaga_2025_usage.json", "r", encoding="utf-8") as file:
    usage_data = json.load(file)
print("Rows in data:", len(usage_data))

connection = sqlite3.connect("energy_usage.db")
connection.execute("""
    CREATE TABLE IF NOT EXISTS usage_data (
        measuring_time TEXT,
        reporting_group TEXT,
        location_name TEXT,
        measurement_value REAL,
        measurement_unit TEXT,
        UNIQUE (measuring_time, location_name, reporting_group)
    );
""")

for reading in usage_data:
    connection.execute("""
    INSERT OR REPLACE INTO usage_data (measuring_time, reporting_group, location_name, measurement_value, measurement_unit)
    VALUES (?, ?, ?, ?, ?);
    """, (reading["timestamp"], reading["reportingGroup"], reading["locationName"], reading["value"], reading["unit"]))
connection.commit()
result = connection.execute("SELECT COUNT(*) FROM usage_data;").fetchone()
print("Load successful, Rows in table:", result[0])
connection.close()