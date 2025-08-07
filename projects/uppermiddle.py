
import pandas as pd
import matplotlib.pyplot as plt

# Load and clean dataset
df = pd.read_csv("tree-cover-loss.csv")
df["Tree cover loss (hectares)"] = pd.to_numeric(df["Total tree cover loss"], errors="coerce")
df = df.dropna(subset=["Total tree cover loss"])

# Filter region/income groups (entries WITHOUT ISO codes)
df_region = df[df["Code"].isna()]

# Group by region/income label
region_loss = df_region.groupby("Entity")["Total tree cover loss"].sum().sort_values(ascending=True)
region_loss.to_csv("uppermiddle.csv")
# Plot
plt.figure(figsize=(10, 6))
region_loss.plot(kind="barh", color="teal")
plt.xlabel("Total Tree Cover Loss (ha)")
plt.title("Tree Cover Loss by Region / Income Group (2001–2022)")

# Add labels
for i, v in enumerate(region_loss):
    plt.text(v + 1e6, i, f"{int(v):,}", va='center')

plt.tight_layout()
plt.savefig("uppermiddle.png", dpi=300, bbox_inches='tight')
plt.show()
