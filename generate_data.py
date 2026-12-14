from pathlib import Path
import numpy as np
import pandas as pd
r=np.random.default_rng(42)
n=30000
group=r.choice(['control','treatment'],n)
device=r.choice(['mobile','desktop'],n,p=[.7,.3])
converted=r.binomial(1,np.where(group=='control',.10,.112))
p=Path(__file__).resolve().parent/'data'
p.mkdir(exist_ok=True)
pd.DataFrame({'user_id':np.arange(1,n+1),'variant':group,'device':device,'converted':converted}).to_csv(p/'experiment.csv',index=False)
