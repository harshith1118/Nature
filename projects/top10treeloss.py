import pandas as pd
import matplotlib.pyplot as plt


# load data from csv file
df = pd.read_csv("tree-cover-loss.csv")
# clean and convert numeric data
df['Total tree cover loss']=pd.to_numeric(df['Total tree cover loss'],errors='coerce')
df=df.dropna(subset=['Total tree cover loss'])
# Filter only actual countries (entries that have ISO codes)
df_countries = df[df["Code"].notna() & (df['Code'].str.len()==3)]


# Group by country and sum the total tree cover loss
top_5 = df_countries.groupby('Entity')['Total tree cover loss'].sum().nlargest(10)
print(top_5)   

# Plot the top 10 countries with the highest tree cover loss
top_5.plot(kind='barh', figsize=(10, 6))

plt.xlabel('Total Tree Cover Loss')
plt.ylabel('Country')
plt.title('Top 10 Countries with the highest Tree Cover Loss(2001-2022)')
plt.tight_layout()
for i, v in enumerate(top_5):
    plt.text( v + 0.1,i, str(v), va='center')
plt.savefig("top10_tree_loss.png", dpi=300, bbox_inches='tight')
plt.show()

