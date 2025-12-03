import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv('mobiles.csv')
out=df.groupby('brand')['rating'].mean().reset_index()
out.to_csv('avg_rating_by_brand.csv',index=False)
plt.figure()
plt.bar(out['brand'],out['rating'])
plt.xticks(rotation=45,ha='right')
plt.tight_layout()
plt.savefig('avg_rating_by_brand.png')