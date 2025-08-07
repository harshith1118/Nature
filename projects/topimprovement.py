import pandas as pd
import matplotlib.pyplot as plt

# Load and clean data
df = pd.read_csv("tree-cover-loss.csv")
df['Total tree cover loss'] = pd.to_numeric(df['Total tree cover loss'], errors='coerce')
df = df.dropna(subset=['Total tree cover loss'])

# Filter valid countries
df_countries = df[df["Code"].notna() & (df['Code'].str.len() == 3)]

# Split dataset into early period (2001–2010) and recent (2013–2022)
early = df_countries[df_countries['Year'] <= 2010]
recent = df_countries[df_countries['Year'] >= 2013]

# Calculate total tree loss in both periods per country
early_loss = early.groupby('Entity')['Total tree cover loss'].sum()
recent_loss = recent.groupby('Entity')['Total tree cover loss'].sum()

# Join and compute change
change = (recent_loss - early_loss).dropna()
change = change.sort_values()

# Take top 5 improvements (most negative change)
top5_improved = change.head(5)
top5_improved.to_csv("top5_improvements.csv")

# Plot
top5_improved.plot(kind='barh', color='green', figsize=(10, 6))
plt.title("Top 5 Countries with Tree Loss Improvement")
plt.xlabel("Change in Tree Cover Loss (Recent - Early)")
plt.ylabel("Country")
for i, v in enumerate(top5_improved):
    plt.text(v - 0.5e6, i, f"{int(v):,}", va='center', color='black')
plt.tight_layout()
plt.savefig("topimprovements.png", dpi=300, bbox_inches='tight')
plt.show()
