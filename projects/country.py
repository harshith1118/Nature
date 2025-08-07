import pandas as pd
import plotly.express as px

# Load the dataset
df = pd.read_csv("tree-cover-loss.csv")

# Clean the tree cover loss column
df["Tree cover loss (hectares)"] = pd.to_numeric(df["Total tree cover loss"])
df = df.dropna(subset=["Total tree cover loss"])

# Keep only valid countries (exclude regions)
df_countries = df[df["Code"].notna() & (df["Code"].str.len() == 3)]

# Group by country
country_loss = df_countries.groupby(['Entity', 'Code'])["Total tree cover loss"].sum().reset_index()

# Plot choropleth map
fig = px.choropleth(
    country_loss,
    locations="Code",  
    color="Total tree cover loss",
    hover_name="Entity",
    color_continuous_scale="Reds",
    title=" World Map of Tree Cover Loss (2001–2022)",
)
fig.write_image("world_map.png")
fig.show()
