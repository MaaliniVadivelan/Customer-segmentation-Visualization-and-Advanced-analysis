# Task 5: Train and Compare Multiple Models
# Task 5: Correlation Analysis
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("cleaned_data.csv")

# 1. Select only numeric columns for correlation
numeric_df = df.select_dtypes(include=['int64', 'float64'])

# 2. Correlation matrix
corr_matrix = numeric_df.corr()

# 3. Plot heatmap
plt.figure(figsize=(12, 8))
sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5)
plt.title("Correlation Heatmap of Numeric Features", fontsize=14)
plt.show()

# 4. Focus on correlation with 'Churn' (if Churn is in dataset)
if 'Churn' in df.columns:
    churn_corr = corr_matrix['Churn'].sort_values(ascending=False)
    print("Correlation of Features with Churn:\n")
    print(Churn_corr)
