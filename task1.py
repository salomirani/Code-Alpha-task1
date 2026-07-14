import pandas as pd

#load the dataset
df=pd.read_csv("Titanic-dataset.csv")
print(df.columns)

#display the first 5 rows
print("first 5 rows:")
print(df.head())

#dataset information
print("\n dataset information:")
print(df.info())

#missing values
print("\n missing values:")
print(df.isnull().sum())

#summary statics
print("\n summary statics:")
print(df.describe())

#average age
print("\n average age:")
print(df["Age"].mean())

#gender count
print("\n gender count:")
print(df["Sex"].value_counts())

#survival count
print("\n survival count:")
print(df["Survived"].value_counts())

import matplotlib.pyplot as plt

#survival count bar chart
df["Survived"].value_counts().plot(kind="bar")
plt.title("Survival count")
plt.xlabel("Survived")
plt.ylabel("passengers")
plt.show()

#gender pie chart
df["Sex"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Gender Distribution")
plt.ylabel("")
plt.show()


#age distribution
plt.hist(df["Age"],bins=10)
plt.title("Age distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()


#fare distribution
df["Fare"].plot(kind="hist", bins=10)

plt.title("Fare Distribution")
plt.xlabel("Fare")
plt.ylabel("passengers")
plt.show()

