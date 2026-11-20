from pathlib import Path
import numpy as np,pandas as pd,json
from scipy.special import logit,expit
from sklearn.metrics import roc_auc_score,average_precision_score,brier_score_loss
P=Path.cwd();o=pd.read_csv(P/'results/test-predictions.csv');y=o.y.to_numpy();p=o.risk_sample.to_numpy();rho=y.mean();rows=[]
for pi in [.05,.1,.2,.5]:
 w=np.where(y==1,pi/rho,(1-pi)/(1-rho));p_adj=expit(logit(np.clip(p,1e-7,1-1e-7))+logit(pi)-logit(rho));order=np.argsort(-p,kind='stable');ww=w[order];yy=y[order];limit=.1*w.sum();before=np.r_[0,np.cumsum(ww)[:-1]];take=np.minimum(ww,np.maximum(0,limit-before));pos=(take*yy).sum();precision=pos/take.sum();recall=pos/(w*y).sum()
 rows.append({'assumed_population_churn':pi,'sample_churn':rho,'weighted_churn':np.average(y,weights=w),'queue_fraction_weighted':take.sum()/w.sum(),'queue_precision_scenario':precision,'recall_scenario':recall,'lift_scenario':precision/pi,'weighted_auc':roc_auc_score(y,p,sample_weight=w),'weighted_ap':average_precision_score(y,p,sample_weight=w),'weighted_brier_prior_adjusted':brier_score_loss(y,p_adj,sample_weight=w),'weighted_mean_prior_adjusted':np.average(p_adj,weights=w)})
pd.DataFrame(rows).to_csv(P/'results/label-shift-weighted-sensitivity.csv',index=False)
print(pd.DataFrame(rows).to_string(index=False))
