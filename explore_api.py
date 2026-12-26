# Retrieves the data from url and prints a status code and different values as a test
# Main purpose for this script was to learn the fundamentals before beginning
# the main project

import requests

url = "https://helsinki-openapi.nuuka.cloud/api/v1.0/EnergyData/Daily/ListByProperty?Customer=Helsinki&Record=LocationName&SearchString=4530%20Haagan%20peruskoulu&ReportingGroup=Electricity&StartTime=2025-01-01&EndTime=2025-12-31"
response = requests.get(url, timeout=30)
print(response.status_code)
data = response.json()
print(len(data))
print(data[364])
first_reading = data[0]
print(first_reading["value"])
print(first_reading["unit"])
print(first_reading["timestamp"])