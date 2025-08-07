import pandas as pd
import matplotlib.pyplot as plt

# Load and clean data
df = pd.read_csv("tree-cover-loss.csv")
df["Total tree cover loss"] = pd.to_numeric(df["Total tree cover loss"], errors='coerce')
df = df.dropna(subset=["Total tree cover loss"])

# Filter valid countries
df_countries = df[df["Code"].notna() & (df["Code"].str.len() == 3)]

# Filter data for the last 5 years
recent_years = df_countries[df_countries["Year"] >= 2018]

# Group by country and year, then sum
trend = recent_years.groupby(["Entity", "Year"])["Total tree cover loss"].sum().reset_index()

# Pivot table for heatmap or trend detection
pivot = trend.pivot(index="Year", columns="Entity", values="Total tree cover loss")

# Calculate overall increase over 5 years
change = pivot.iloc[-1] - pivot.iloc[0]
top5_increasing = change.sort_values(ascending=False).head(5).index.tolist()

# Plot small multiples (5 mini line charts)
plt.figure(figsize=(12, 8))
for i, country in enumerate(top5_increasing):
    plt.subplot(3, 2, i+1)
    plt.plot(pivot.index, pivot[country], marker='o', color='darkred')
    plt.title(country)
    plt.ylabel("Tree Loss")
    plt.grid(True)
    plt.xticks(pivot.index)

plt.suptitle("Top 5 Countries with Increasing Tree Cover Loss (2018–2022)", fontsize=16)
plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig("top-5-increas.png", dpi=300)
plt.show()
