# STA-556-Final-Project
Final project for STA 556
Max Levine

Data: https://irma.nps.gov/Stats/SSRSReports/Park%20Specific%20Reports/Recreation%20Visitors%20By%20Month%20(1979%20-%20Last%20Calendar%20Year)?Park=GRCA

## Overview:
For this project, I will be using monthly visitation data from the Grand Canyon National Park. With this data, I aim to answer the question of whether July has significantly more visitors than January does, so I will be using a permutation test to test between those two months with the monthly visitation data from 1979 to 2026.
Important variables are the Year, Month, and Visitation. The unit of observation is the number of visitors (the number of visits in that month).

## Limitations:
Some main data limitations are that there are several months with missing values (depending on when the data was grabbed) as they put in missing values for months that haven't happened yet as opposed to leaving them empty.
There was also a disruption in data when covid happened, particularly in April and the following months where the visitation numbers dropped significantly (0 in April). The 0 visitation value for April 2020 was kept in this study, while the missing values were dropped.

## How to use this repo:
1. pip install -r requirements.txt
2. Put the raw data ("Recreation Visitors By Month.csv") in data/data_raw
3. Run the preprocessing.ipynb jupyter notebook before running the analysis.ipynb jupyter notebook