import pandas as pd
# Load dataset
df = pd.read_csv("C:/Users/latha/OneDrive/Desktop/Employee_wellbeing_project/data/raw data/Banking_HR (2).csv")
print("Dataset loaded successfully!")
# Display dataset
print("\nFirst 5 rows:")
print(df.head())
# Check rows and columns
print("\nDataset shape:")
print(df.shape)
# Check column names
print("\nColumn names:")
print(df.columns)
# Check dataset information
print("\nDataset information:")
df.info()
# Check numerical and categorical columns
print("\nNumerical columns:")
print(df.select_dtypes(include="number").columns)
print("\nCategorical columns:")
print(df.select_dtypes(include="object").columns)
# Statistical summary
print("\nStatistical summary:")
print(df.describe())
# Check missing values
print("\nMissing values:")
print(df.isnull().sum())
# Check duplicate records
print("\nDuplicate records:")
print(df.duplicated().sum())