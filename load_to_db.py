# Creates a table in the database
import json
import sqlite3


with open("haaga_2025_usage.json", "r", encoding="utf-8") as file:
    usage_data = json.load(file)
print(len(usage_data))

connection = sqlite3.connect("energy_usage.db")
connection.execute("""
    CREATE TABLE IF NOT EXISTS usage_data (
        measuring_time TEXT,
        reporting_group TEXT,
        location_name TEXT,
        measurement_value REAL,
        measurement_unit TEXT
    );
""")
connection.close()