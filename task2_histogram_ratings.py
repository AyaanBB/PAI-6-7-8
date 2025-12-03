import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv('mobiles.csv')
plt.figure()
plt.hist(df['rating'].dropna(),bins=10)
plt.xlabel('Rating')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('ratings_histogram.png')