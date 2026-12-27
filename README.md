# building-energy-quality
Energy data quality checks for buildings from the Helsinki open data API using SQL and Python.

## Project goals

- Build a data pipeline that can run repeatedly and is expandable to new buildings.
- Build detections and alerts in the script in case an error occurs during the ELT pipeline. 
- Build a script that can automatically detect issues in the data such as anomalies or null values.
- Learn Python along the way.

## Questions

1. Are there issues in the quality of the data?
2. How much does the electricity usage drop when the building is presumably not in use?

## Notes on data

- Data from different buildings is not directly comparable due to presumed difference in size. 
- For example, the Haaga school readings also seem to include a daycare.
- A building is assumed to be not in use during weekends, major holidays and seasonal breaks such as summer, Christmas, and fall breaks.

## How to run the script

1. Download the project and move into the folder
```
git clone https://github.com/tjkarkkai/building-energy-quality.git

cd building-energy-quality
```

2. Install "requests" library
```
pip install requests
```
3. Run the script (replace "py" with "python3" on Mac)
```
py fetch_energy_usage_data.py
```
A successful run creates a .json file where the fetched data is saved to and shows "fetch successful", "Rows OK, 365 rows of 365".

## Next steps 

- Transfer the data into a SQL database to assess the quality of the data.

## Data source

[Energy consumption data of city of Helsinki’s utility and service properties.](https://hri.fi/data/en_GB/dataset/helsingin-kaupungin-palvelukiinteistojen-energiankulutustietoja) The maintainer of the dataset is Helsingin kaupunkiympäristön toimiala / Rakennetun omaisuuden hallinta. The dataset has been downloaded from [Helsinki Region Infoshare](https://hri.fi) service on 26.12.2026 under the license [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/).

## Use of AI

I used Claude (Sonnet 5.5/5.6, Opus 5.5/5.6) as a teacher in this project. AI helped me plan this project and explained new concepts to me with examples along with giving feedback on my code, syntax and readability. I wrote the code myself and can explain how it works.