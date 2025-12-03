import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv('mobiles.csv')
s=df['sentiment'].value_counts()
s.to_csv('sentiment_counts.csv')
plt.figure()
plt.pie(s,labels=s.index,autopct='%1.1f%%')
plt.tight_layout()
plt.savefig('sentiment_pie.png')