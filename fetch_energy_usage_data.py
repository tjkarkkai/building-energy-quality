import requests

url = "https://helsinki-openapi.nuuka.cloud/api/v1.0/EnergyData/Daily/ListByProperty?Customer=Helsinki&Record=LocationName&SearchString=4530%20Haagan%20peruskoulu&ReportingGroup=Electricity&StartTime=2025-01-01&EndTime=2025-12-31"
response = requests.get(url, timeout=30)
if response.status_code == 200:
    print("fetch successful")
else:
    print(response.status_code, "fetch failed")