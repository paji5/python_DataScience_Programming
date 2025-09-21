import pandas as pd
import numpy as np 

data= {
    "Name": ["Alex", "Jacob", "Stefen", "Elie"],
    "Age": [23, 24, 22, 28],
    "City": ["New York", "Washington", "Toronto", "New York"],
    "Salary": [50000, 55000, 60000, 65000],
}

df = pd.DataFrame(data)

qualitative = ["Name", "City"]
quantitative = ["Age", "Salary"]

print("Qualitative Variables:", qualitative)
print("Quantitative Variables:", quantitative)

city_counts = df['City'].value_counts()
print("\nFrequency of Cities:\n", city_counts)

# Calculate mean and std only for quantitative variables
mean_values = df[quantitative].mean()
std_values = df[quantitative].std()

print("\nMean of Numerical Variables:\n", mean_values)
print("\nStandard Deviation of Numerical Variables:\n", std_values)
