# building-energy-quality
Energy data quality checks for buildings from the Helsinki open data API using SQL and Python.

## Question

Can the data from the Helsinki open data API be trusted? How much electricity do three schools in Helsinki consume on weekends?

## Next steps 

- Create new query ideas with the same data

## Notes on data

- Data from different buildings is not directly comparable due to presumed difference in size. 
- For example, the Haaga school readings also seem to include a daycare.
- Unless the floor area of the buildings is openly available, they will not be compared to each other directly. (To be updated)
- For now, if comparison between buildings is done, it will use percentage differences between dates.