# Online Store Sales Data Analytics Project

# Part 1 - Data Loading

# Import required libraries
import pandas as pd
import matplotlib.pyplot as plt

# Load the CSV dataset
df = pd.read_csv("cleaned_sales_data.csv")

# Display first 5 rows
print(df.head())

# Display dataset information
print("\nDATASET INFORMATION:")
df.info()