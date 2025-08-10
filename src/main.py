#importing necessary packages
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

#loading dataset
df = pd.read_csv("../data/mission_launches.csv")

#basic info
print(df.shape)
print(df.columns)
print(df.head())

#data cleaning
df.drop(columns=['Unnamed: 0.1', 'Unnamed: 0'], inplace=True)
df.dropna(inplace=True)
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df["Price_clean"] = (df["Price"].astype(str).str.replace(r'[^0-9]','',regex=True).replace('',pd.NA).astype('float'))
df["Mission_Status"] = df["Mission_Status"].astype(str).str.strip().str.title()
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month
df["Weekday"] = df["Date"].dt.day_name()
df["Country"] = df["Location"].astype(str).str.split(",").str[-1].str.strip()
print(df.info())
print(df.describe(include="all"))

#plotting
launches_per_year = df.groupby("Year").size()
plt.figure(figsize=(10,6))
launches_per_year.plot(kind="line")
plt.title("Launches Per Year")
plt.xlabel("Year")
plt.ylabel("Launch Count")
plt.show()

top_organisations = df["Organisation"].value_counts().head(20)
plt.figure(figsize=(10,6))
top_organisations.plot(kind="barh")
plt.title("Top Organisations")
plt.gca().invert_yaxis()
plt.show()

plt.figure(figsize=(10,6))
sns.lineplot(data=df, x="Year", y="Mission_Status")
plt.title("Success by Year")
plt.xlabel("Year")
plt.xticks(rotation=45)
plt.ylabel("Mission Status")
plt.show()

plt.figure(figsize=(10,6))
sns.countplot(data=df, x="Organisation", hue="Mission_Status")
plt.title("Success by organisation")
plt.xlabel("Organisation")
plt.xticks(rotation=45)
plt.show()

plt.figure(figsize=(10,6))
df.boxplot(column="Price_clean", by="Mission_Status", vert=False)
plt.title("Price distribution by Mission Status")
plt.suptitle("")
plt.show()

monthly = df.set_index("Date").resample("ME").size()
plt.figure(figsize=(10,6))
monthly.plot()
plt.title("Monthly Launches")
plt.show()

plt.figure(figsize=(10,6))
sns.countplot(data=df, x="Month")
plt.title("Launches by month")
plt.xlabel("Month")
plt.show()

plt.figure(figsize=(10,6))
sns.countplot(data=df, x="Weekday")
plt.title("Launches by weekday")
plt.xlabel("Weekdays")
plt.show()

country_counts = df["Country"].value_counts().reset_index()
country_counts.columns = ["Country", "Launches"]

fig = px.choropleth(
    country_counts,
    locations="Country",
    locationmode="country names",
    color="Launches",
    hover_name="Country",
    color_continuous_scale="Viridis",
    title="Number of Launches by Country"
)
fig.show()