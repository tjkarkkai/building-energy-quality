# Retrieves the data from url and prints status code, and different values as a test

import requests

# Note: Haaga's readings also include a daycare so presumably
# the building is larger, thus the data is not directly comparable.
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