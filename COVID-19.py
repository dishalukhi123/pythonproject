
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

data = pd.read_csv("covid19_sample_data.csv")

print("✅ Dataset Loaded Successfully!\n")
print(data.head())

print("\n--- Dataset Info ---")
print(data.info())
print("\n--- Statistical Summary ---")
print(data.describe())

plt.figure(figsize=(10,5))
plt.plot(data['date'], data['total_cases'], label='Total Cases', color='blue', marker='o')
plt.plot(data['date'], data['total_deaths'], label='Total Deaths', color='red', marker='x')
plt.title('COVID-19 Cases and Deaths Over Time (India)')
plt.xlabel('Date')
plt.ylabel('Count')
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.show()

plt.figure(figsize=(10,5))
sns.barplot(x='date', y='new_cases', data=data, color='skyblue')
plt.title('New COVID-19 Cases Per Day (India)')
plt.xlabel('Date')
plt.ylabel('New Cases')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

fig = px.line(data, x='date', y=['total_cases', 'total_deaths'],
              title='Interactive COVID-19 Cases and Deaths in India')
fig.show()
