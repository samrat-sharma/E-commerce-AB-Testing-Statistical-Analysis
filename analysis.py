from pathlib import Path
import pandas as pd
from scipy.stats import chisquare
from statsmodels.stats.proportion import proportions_ztest, confint_proportions_2indep, proportion_effectsize
from statsmodels.stats.power import NormalIndPower
ROOT = Path(__file__).resolve().parent
df = pd.read_csv(ROOT / 'data/experiment.csv')
assert df.user_id.is_unique and df.converted.isin([0,1]).all()
assert set(df.variant) == {'control','treatment'}
s = df.groupby('variant').converted.agg(users='size', conversions='sum', rate='mean').loc[['control','treatment']]
c,t = s.loc['control'],s.loc['treatment']
z,p = proportions_ztest([t.conversions,c.conversions],[t.users,c.users])
lo,hi = confint_proportions_2indep(int(t.conversions),int(t.users),int(c.conversions),int(c.users),method='newcomb',compare='diff')
srm = chisquare(s.users).pvalue
required = NormalIndPower().solve_power(effect_size=abs(proportion_effectsize(.10,.112)),alpha=.05,power=.8,ratio=1)
metrics = pd.DataFrame([{'absolute_uplift':t.rate-c.rate,'relative_uplift':t.rate/c.rate-1,'p_value':p,'ci_low':lo,'ci_high':hi,'srm_p_value':srm,'planned_users_per_group':required}])
(ROOT/'outputs').mkdir(exist_ok=True)
s.to_csv(ROOT/'outputs/variant_summary.csv')
metrics.to_csv(ROOT/'outputs/experiment_metrics.csv',index=False)
df.groupby(['variant','device']).converted.agg(users='size',conversions='sum',rate='mean').to_csv(ROOT/'outputs/device_summary.csv')
print(s.to_string()); print(metrics.to_string(index=False))
