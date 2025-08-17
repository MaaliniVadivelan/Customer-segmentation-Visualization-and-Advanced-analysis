# Task 4: Customer Segmentation Visualization
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset (replace with your actual file)
df = pd.read_csv("cleaned_data.csv")

# --- Tenure Groups ---
def tenure_group(tenure):
    if tenure <= 12:
        return "0-12 months"
    elif tenure <= 36:
        return "13-36 months"
    elif tenure <= 60:
        return "37-60 months"
    else:
        return "61+ months"

df['TenureGroup'] = df['tenure'].apply(tenure_group)

# 1. Pie chart for Tenure Distribution
tenure_counts = df['TenureGroup'].value_counts()

plt.figure(figsize=(6,6))
plt.pie(tenure_counts, labels=tenure_counts.index, autopct='%1.1f%%', startangle=90)
plt.title("Customer Tenure Distribution")
plt.show()

# 2. Countplot for Churn by Contract Type
plt.figure(figsize=(6,4))
sns.countplot(x="contract", hue="churn", data=df)
plt.title("Churn by Contract Type")
plt.show()

# 3. Histogram of Monthly Charges
plt.figure(figsize=(6,4))
sns.histplot(df['monthlycharges'], kde=True, bins=30, color="skyblue")
plt.title("Distribution of Monthly Charges")
plt.xlabel("Monthly Charges")
plt.ylabel("Count")
plt.show()

# 4. Boxplot: Monthly Charges by Churn
plt.figure(figsize=(6,4))
sns.boxplot(x="churn", y="monthlycharges", data=df)
plt.title("Monthly Charges vs Churn")
plt.show()