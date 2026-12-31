# energy-data-pipeline
Data pipeline and quality checks for energy usage data from the Helsinki open data API using Python and SQL.

## Project goals

- Build a data pipeline that can run repeatedly and is expandable to new buildings.
- Build detections and alerts in the script in case an error occurs during the ELT pipeline. 
- Build a script that can automatically detect issues in the data such as anomalies or null values.
- Learn Python along the way.

## Questions

1. Are there issues in the quality of the data?
2. How much does the electricity usage drop when the building is presumably not in use?

## Notes on data

For this project I have made two assumptions:
1. Data from different buildings is not directly comparable due to presumed difference in size and purpose. 

    For example, the building "4530 Haagan peruskoulu/Päiväkoti Haagan eskarit" serves simultaneously as a school and a daycare.

2. A building is assumed to be not in use during weekends, major holidays and seasonal breaks such as summer, Christmas, and fall breaks.



## How to run the scripts

### 1. Download the project and move into the folder
```
git clone https://github.com/tjkarkkai/energy-data-pipeline.git

cd energy-data-pipeline
```
### 2. Install "requests" library
```
pip install requests
```
### 3. Run the first script 
#### Windows
```
py fetch_energy_usage_data.py
```
#### Mac/Linux
```
python3 fetch_energy_usage_data.py
```
### 4. Run the second script
#### Windows
```
py load_to_db.py
```
#### Mac/Linux
```
python3 load_to_db.py
```
### Successful run
 A successful run of fetch_energy_usage_data.py creates a .json file where the fetched data is saved to. Terminal shows: "fetch successful", "Rows OK, 365 rows of 365". 

 A successful run of load_to_db.py creates a .db file and loads the data from the created .json file into the database. Terminal shows: "Rows in data: 365, Load successful, Rows in table: 365"

## Next steps 

- Build a script that detects issues in the data that is in the database.

## Data source

[Energy consumption data of city of Helsinki’s utility and service properties.](https://hri.fi/data/en_GB/dataset/helsingin-kaupungin-palvelukiinteistojen-energiankulutustietoja) The maintainer of the dataset is Helsingin kaupunkiympäristön toimiala / Rakennetun omaisuuden hallinta. The dataset has been downloaded from [Helsinki Region Infoshare](https://hri.fi) service on 26.12.2026 under the license [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/).

## Use of AI

I used Claude (Sonnet 5.5/5.6, Opus 5.5/5.6) as a teacher in this project. AI helped me plan this project and explained new concepts to me with examples along with giving feedback on my code, syntax and readability. I wrote the code myself and can explain how it works.
