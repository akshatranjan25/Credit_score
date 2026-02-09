# First, you need to install pandas if you haven't already. You can do this via pip:
# !pip install pandas

# Now, let's import the pandas library
import pandas as pd

# Replace 'file_path.csv' with the actual path to your CSV file
file_path = 'D:/AIML/Credit score/loan_data.csv'

# Now, let's read the CSV file into a DataFrame using pandas
# The read_csv() function is used for reading the data
# We'll store the data in a variable called 'df' (short for DataFrame)
df = pd.read_csv(file_path)


# Display basic information about the dataset
print("\nDataset Info:")
print(df.info())

# Unique Values in Categorical Columns
print("\nNumber of Unique Values in Categorical Columns:")
categorical_cols = df.select_dtypes(include=['str']).columns
for col in categorical_cols:
    print(col, ": ", df[col].nunique())
    
# Distribution of categorical variable 'purpose'
print("\nDistribution of 'purpose' variable:")
print(df['purpose'].value_counts())