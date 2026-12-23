# building-energy-quality
Energy data quality checks for buildings from the Helsinki open data API using SQL and Python.

## Project goals

- Build a data pipeline that can run repeatedly and is expandable to new buildings.
- Build a script that can automatically detect issues in the data.
- Learn Python along the way.

## Questions

1. Can the data pipeline be run repeatedly and be extended to new buildings?
2. Are there issues in the quality of the data and can they be detected automatically?
3. How much does the electricity usage drop when the building is presumably not in use?

## Next steps 

- Create a proper script for automated extraction.

## Notes on data

- Data from different buildings is not directly comparable due to presumed difference in size. 
- For example, the Haaga school readings also seem to include a daycare.

## Use of AI

I used Claude (Sonnet 5.5 and 5.6, Opus 5.5 and 5.6) as a teacher in this project. AI helped me plan this project and explained new concepts to me with examples along with giving feedback on my code, syntax and readability. I wrote the code myself
and can explain how it works.