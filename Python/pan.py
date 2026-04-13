import pandas as pd
import numpy as np

df = pd.read_csv('Churn_Modelling.csv')
print(df.head()) #prints the first 5 rows of the dataframe
print(df.tail()) #prints the last 5 rows of the dataframe
print(df.info()) #prints the summary of the dataframe, including data types and non-null counts
print(df.describe()) #prints the statistical summary of the numerical columns in the dataframe
print(df.columns) #prints the column names of the dataframe
print(df.shape) #prints the number of rows and columns in the dataframe
print(df.T) #transposes the dataframe, swapping rows and columns
print(df['Balance']) #accessing a specific column in the dataframe
df['new balance'] = df['Balance'] + 1000 #creating a new column in the dataframe by performing an operation on an existing column
print(df.head(5)) #accessing the newly created column
print(df[10:13]) #accessing specific rows in the dataframe using slicing
print(df[df['Age'] > 30]) #filtering the dataframe based on a condition

# dataframe is a 2D data structure with rows and columns, similar to a table in a database or an Excel spreadsheet. It is a part of the pandas library in Python and is used for data manipulation and analysis. Each column in a dataframe can have a different data type (e.g., integer, float, string), and it provides various functions for filtering, grouping, and summarizing data.


