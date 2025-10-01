import pandas as pd
import numpy as np 

# Load the Excel file
df = pd.read_excel(r'C:\Siva\Python Testing\sampledata.xlsx')

# Example: Convert a column named 'Amount' to a NumPy array
age_array = np.array(df['Age'])

# Display the first few rows
mean_age= np.mean(age_array)
median_age= np.median(age_array)
#print the mean
print("Mean Age: " + str(mean_age))
#print the median
print("Median Age: " + str(median_age))
#display the DataFrame
print(df.head())