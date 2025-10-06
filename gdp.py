
import csv
import pandas as pd
#import matplotlib.pyplot as plt

with open(r"C:\Users\Vincent\coding\python\GDP\gpd by country.csv") as file:
    df = pd.read_csv(r"C:\Users\Vincent\coding\python\GDP\gpd by country.csv")
    print(df)
    specific_row = df.iloc[0]
    print(specific_row)


   #entry = input('Enter country to get GDP of 2020-2025')
"""       csvreader = csv.DictReader(file)
        for row in csvreader:
            print(row)
    """
