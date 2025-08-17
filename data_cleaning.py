import pandas as pd

# Load dataset
df = pd.read_csv("customer_data.csv")   # change to your dataset filename

# 🔹 1. Handle Missing Values
# Fill numeric missing values with mean
df.fillna(df.mean(numeric_only=True), inplace=True)

# Fill categorical missing values with mode (most frequent value)
for col in df.select_dtypes(include=['object']).columns:
    df[col].fillna(df[col].mode()[0], inplace=True)

# 🔹 2. Remove Duplicate Records
df.drop_duplicates(inplace=True)

# 🔹 3. Standardize Column Names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# Preview cleaned data
print("Cleaned Data Preview:")
print(df.head())

# Save cleaned dataset
df.to_csv("cleaned_data.csv", index=False)
print("\n Data cleaning complete. Saved as 'cleaned_data.csv'")