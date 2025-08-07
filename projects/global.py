import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
# global tree cover loss trend(2001-2022)
# load data from csv file
df = pd.read_csv("tree-cover-loss.csv")
# clean and convert numeric data
df['Total tree cover loss']=pd.to_numeric(df['Total tree cover loss'],errors='coerce')
df=df.dropna(subset=['Total tree cover loss'])
# Filter only actual countries (entries that have ISO codes)
df_countries = df[df["Code"].notna() & (df['Code'].str.len()==3)]

# global tree loss in years between 2016 and 2017
df_2016_2017 = df_countries[(df_countries['Year'] == 2016) | (df_countries['Year'] == 2017)]
df_2016_2017 = df_2016_2017.groupby('Entity')['Total tree cover loss'].sum().reset_index()
df_2016_2017 = df_2016_2017.sort_values('Total tree cover loss', ascending=False)
df_2016_2017 = df_2016_2017.head(10)

#plot tree los in years between 2016 and 2017
fig = px.line(df_2016_2017, x='Entity', y='Total tree cover loss', title='Top 10 Countries with the highest Tree Cover Loss(2016-2017)')
fig.write_image("top10_2016_2017.png")

fig.show()