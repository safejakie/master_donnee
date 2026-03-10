import pandas as pd
import json

df = pd.read_csv('ventes_data.csv')

#print(df)
#print(df.shape)

df['date'] = pd.to_datetime(df['date'])

#print(df.dtypes)
#print(df.isnull().sum())
#print(df.duplicated().sum())
#print(df.describe())

ca_total = df['prix_total'].sum()
ca_produit =df.groupby('produit')['prix_total'].sum()
ca_region = df.groupby('region')['prix_total'].sum()
ca_client = df.groupby('client')['prix_total'].sum()

print("CA total :", ca_total)
print("CA produit :\n", ca_produit)
print("CA région :\n", ca_region)
print("CA client :\n", ca_client)

stats = {
    'ca_total': round(ca_total, 2),
    'ca_produit': ca_produit.round(2).to_dict(),
    'ca_region': ca_region.round(2).to_dict(),
    'ca_client': ca_client.round(2).to_dict()
}

with open('stats.json', 'w', encoding='utf-8') as f:
    json.dump(stats, f, ensure_ascii=False, indent=2)

print("Fichier stats.json créé !")