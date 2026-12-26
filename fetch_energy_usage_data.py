# Gets a response from URL and then saves the data from the API to a .json file
import requests

data_url = "https://helsinki-openapi.nuuka.cloud/api/v1.0/EnergyData/Daily/ListByProperty?Customer=Helsinki&Record=LocationName&SearchString=4530%20Haagan%20peruskoulu&ReportingGroup=Electricity&StartTime=2025-01-01&EndTime=2025-12-31"
expected_rows = 365

def fetch_url(url):
    response = requests.get(url, timeout=30)
    return response
    
try:
    url_response = fetch_url(data_url)
    if url_response.status_code == 200:
        print("fetch successful")
        with open("haaga_2025_usage.json", "w", encoding="utf-8") as file:
            file.write(url_response.text)
        data = url_response.json()
        if len(data) == expected_rows:
            print("Rows OK,", len(data), "Rows of", expected_rows)
        else:
            print("Error,", len(data), "Rows of", expected_rows)
    else:
        print(url_response.status_code, "fetch failed")
except requests.exceptions.RequestException as error:
    print("Error", error)
