import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv('mobiles.csv')
mean_price=df['price_usd'].mean()
mean_rating=df['rating'].mean()
df['overpriced']=(df['price_usd']>mean_price)&(df['rating']<mean_rating)
df.to_csv('overpriced_models.csv',index=False)
plt.figure()
plt.scatter(df['price_usd'],df['rating'])
pts=df[df['overpriced']]
plt.scatter(pts['price_usd'],pts['rating'])
for i,r in pts.iterrows():
    plt.annotate(r.get('model',r.get('name',str(i))),(r['price_usd'],r['rating']))
plt.xlabel('Price USD')
plt.ylabel('Rating')
plt.tight_layout()
plt.savefig('overpriced_scatter.png')