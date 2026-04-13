import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

Data = {'Year': [1920, 1930, 1940, 1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020],
        'Exchange Rate': [65, 69, 71, 64, 62, 59, 72, 71, 75, 78, 81]}

# convert a dict into dataframe

# df = pd.DataFrame(Data, columns= ['Year', 'Exchange Rate', 'LGBTQ'])
# df['LGBTQ'] = df['LGBTQ'].fillna(0) #fillna is used to fill the missing values with 0
df = pd.DataFrame(Data)

print(df)


# df.plot(x='Year', y='Exchange Rate', kind='bar') #plotting a bar graph with Year on x-axis and Exchange Rate on y-axis
# df.plot(x='Year', y='Exchange Rate', kind='barh') #plotting a horizontal bar graph with Year on x-axis and Exchange Rate on y-axis
# df.plot(x='Year', y='Exchange Rate', kind='line') #plotting a line graph with Year on x-axis and Exchange Rate on y-axis
# df.plot(x='Year', y='Exchange Rate', kind='area') #plotting a area graph with Year on x-axis and Exchange Rate on y-axis


# df.plot(x='Year', y='Exchange Rate', kind='scatter') #plotting a scatter plot with Year on x-axis and Exchange Rate on y-axis
# same scatter plot using matplotlib
# plt.scatter(df['Year'], df['Exchange Rate']) #plotting a scatter plot with Year on x-axis and Exchange Rate on y-axis
# plt.show()



# x = np.array([1,2,3,4,5])
# y = np.array([2,4,6,8,10])

# plt.scatter(x,y) #plotting a scatter plot with x on x-axis and y on y-axis
# plt.xlabel('X-axis') #labeling x-axis
# plt.ylabel('Y-axis') #labeling y-axis
# plt.show() #displaying the plot



# Data = {'Tasks': [100,500,300]}
# df = pd.DataFrame(Data, columns=['Tasks'], index=['Pending', 'Completed', 'Ongoing'])

# df.plot.pie(y='Tasks', figsize=(5,5), autopct='%1.1f%%') #plotting a pie chart with Tasks on y-axis and index as labels
# plt.show()


Churn_df = pd.read_csv('Churn_Modelling.csv')
print(Churn_df.head()) #head() is used to print the first 5 rows of the dataframe

# print(Churn_df.Geography.value_counts())
# Churn_df.Geography.value_counts().plot(kind='bar') #plotting a bar graph with Geography on x-axis and count on y-axis
# plt.show()    

# plt.bar(Churn_df['Geography'], Churn_df['Exited'], color='skyblue', edgecolor='black') #plotting a bar graph with Geography on x-axis and Exited on y-axis
plt.scatter(Churn_df['Age'], Churn_df['Tenure'], color='red', edgecolor='black') #plotting a scatter plot with Age on x-axis and Tenure on y-axis
plt.xlabel('Age')
plt.ylabel('Tenure')
plt.title('Scatter Plot of Age vs Tenure')
plt.show()