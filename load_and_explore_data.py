#Task1: Understand the dataset
#--
#Load the dataset using pandas
import pandas as pd
df=pd.read_csv("customer_data.csv")
#--
#display the first 10 rows
print(df.head(10))
#Identify the datatypes of each column
print("\ndatatypes:\n",df.dtypes)
#check the missing values
print("\nMissing Values:\n",df.isnull().sum())