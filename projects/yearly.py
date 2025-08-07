import pandas as pd
import matplotlib.pyplot as plt

# Load and clean data
df = pd.read_csv("tree-cover-loss.csv")
df["Total tree cover loss"] = pd.to_numeric(df["Total tree cover loss"], errors='coerce')
df = df.dropna(subset=["Total tree cover loss"])

# Filter valid countries
df_countries = df[df["Code"].notna() & (df["Code"].str.len() == 3)]

# Group by year (global total tree loss per year)
yearly = df_countries.groupby("Year")["Total tree cover loss"].sum().reset_index()

# Calculate year-over-year % change
yearly["YoY Change (%)"] = yearly["Total tree cover loss"].pct_change() * 100

# Plot dual axis
fig, ax1 = plt.subplots(figsize=(12, 6))

# Bar: total tree loss
ax1.bar(yearly["Year"], yearly["Total tree cover loss"], color='seagreen', alpha=0.6, label="Total Tree Loss")
ax1.set_ylabel("Total Tree Cover Loss")
ax1.set_xlabel("Year")

# Line: YoY %
ax2 = ax1.twinx()
ax2.plot(yearly["Year"], yearly["YoY Change (%)"], color='crimson', marker='o', label="YoY % Change")
ax2.set_ylabel("YoY % Change")

# Title and legend
fig.suptitle("Year-on-Year Global Tree Cover Loss and % Change (2001–2022)", fontsize=14)
fig.legend(loc="upper left", bbox_to_anchor=(0.1, 0.9))
plt.tight_layout()
fig.savefig("yearly.png")
plt.show()
