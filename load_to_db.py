import json
import sqlite3


with open("haaga_2025_usage.json", "r", encoding="utf-8") as file:
    usage_data = json.load(file)
print(len(usage_data))

connection = sqlite3.connect("energy_usage.db")
connection.close()