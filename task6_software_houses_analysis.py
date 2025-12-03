import pandas as pd
df=pd.read_csv('software_houses_pk.csv')
out={}
if 'city' in df.columns:
    loc=df['city'].value_counts().reset_index()
    loc.columns=['city','count']
    loc.to_csv('software_houses_by_city.csv',index=False)
    out['by_city']='software_houses_by_city.csv'
if 'industry' in df.columns:
    ind=df['industry'].value_counts().reset_index()
    ind.columns=['industry','count']
    ind.to_csv('software_houses_by_industry.csv',index=False)
    out['by_industry']='software_houses_by_industry.csv'
techcols=[c for c in df.columns if 'tech' in c.lower() or 'language' in c.lower()]
if techcols:
    techs={}
    for c in techcols:
        s=df[c].dropna().astype(str).str.split(',').explode().str.strip().value_counts().reset_index()
        s.columns=[c,'count']
        s.to_csv(f'tech_{c}.csv',index=False)
        techs[c]=f'tech_{c}.csv'
    out['tech_files']=techs
revcols=[c for c in df.columns if 'revenue' in c.lower() or 'year' in c.lower()]
if revcols:
    rev=df[revcols].head(100)
    rev.to_csv('revenues_sample.csv',index=False)
    out['revenues']='revenues_sample.csv'
import json
open('software_houses_summary.json','w').write(json.dumps(out))