
import csv
#import pandas as pd
#import matplotlib.pyplot as plt

#df = pd.read_csv(r"C:\Users\Vincent\coding\python\GDP\gpd by country.csv")
with open(r"C:\Users\Vincent\coding\python\GDP\gpd by country.csv") as file:
   #entry = input('Enter country to get GDP of 2020-2025')
    csvreader = csv.DictReader(file)
    for row in csvreader:
        print(row["2020"])


