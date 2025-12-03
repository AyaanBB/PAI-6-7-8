import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv('mobiles.csv')
out=df.groupby('brand')['price_usd'].mean().reset_index()
out.to_csv('avg_price_by_brand.csv',index=False)
plt.figure()
plt.bar(out['brand'],out['price_usd'])
plt.xticks(rotation=45,ha='right')
plt.tight_layout()
plt.savefig('avg_price_by_brand.png')