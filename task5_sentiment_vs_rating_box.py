import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv('mobiles.csv')
groups=df.groupby('sentiment')['rating'].apply(list)
plt.figure()
plt.boxplot([groups.get(k,[]) for k in groups.index],labels=groups.index)
plt.xlabel('Sentiment')
plt.ylabel('Rating')
plt.tight_layout()
plt.savefig('sentiment_vs_rating_box.png')