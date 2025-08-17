# Task 3: Exploratory Data Analysis (EDA)

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the cleaned dataset (after Task 2)
df = pd.read_csv("cleaned_data.csv")

# 2. Basic Information
print("\n--- Dataset Information ---")
print(df.info())

print("\n--- Statistical Summary ---")
print(df.describe(include='all'))

# 3. Check unique values for categorical columns
print("\n--- Unique values in categorical columns ---")
for col in df.select_dtypes(include=['object']).columns:
    print(f"{col}: {df[col].nunique()} unique values")

# 4. Missing values check (again after cleaning)
print("\n--- Missing values count ---")
print(df.isnull().sum())

# 5. Visualizations

# Select only numerical columns
numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns

# Histogram for numerical columns
df[numeric_cols].hist(figsize=(12, 8))
plt.suptitle("Distribution of Numerical Features")
plt.show()

# Boxplot for outlier detection
df[numeric_cols].plot(kind='box', subplots=True, layout=(2,3), figsize=(12,8), sharex=False, sharey=False)
plt.suptitle("Boxplots for Outlier Detection")
plt.show()

# Select only numeric columns
numeric_df = df.select_dtypes(include=['int64', 'float64'])

# Correlation Heatmap (only numerical features)
plt.figure(figsize=(10,6))
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap of Numerical Features")
plt.show()