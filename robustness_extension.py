import time,json,platform
from pathlib import Path
import numpy as np,pandas as pd,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import lightgbm as lgb
from sklearn.model_selection import StratifiedKFold
from sklearn.preprocessing import OrdinalEncoder,OneHotEncoder,StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score,average_precision_score
P=Path.cwd();O=P/'results';F=P/'figures';START=time.perf_counter();SEED=20261119
r=json.loads((O/'results.json').read_text());d=pd.read_csv(P/'data/Client.csv').merge(pd.read_csv(P/'data/Record.csv'),on='Customer_ID',validate='one_to_one');d['subs_departed']=d.uniqsubs-d.actvsubs
manifest=pd.read_csv(O/'split-manifest.csv');allowed=set(manifest.loc[manifest.split.isin(['train','select']),'Customer_ID']);d=d[d.Customer_ID.isin(allowed)].reset_index(drop=True);y=d.churn.to_numpy()
assert len(d)==70000
all_features=r['feature_policy']['included'];restricted=[c for c in all_features if c.endswith('_Mean') or c in ['change_mou','change_rev']]
assert restricted
cv=StratifiedKFold(3,shuffle=True,random_state=SEED);preds={k:np.zeros(len(d)) for k in ['LightGBM-original','LightGBM-service-only','Logistic-original']};folds=[]
for fold,(tr,va) in enumerate(cv.split(d,y),1):
 for name,features in [('LightGBM-original',all_features),('LightGBM-service-only',restricted),('Logistic-original',all_features)]:
  x=d[features];cat=list(x.select_dtypes('object'));num=[c for c in features if c not in cat]
  if name.startswith('LightGBM'):
   a=x.iloc[tr].copy();b=x.iloc[va].copy()
   if cat:
    enc=OrdinalEncoder(handle_unknown='use_encoded_value',unknown_value=-1,encoded_missing_value=-1);a[cat]=enc.fit_transform(a[cat]);b[cat]=enc.transform(b[cat])
   model=lgb.LGBMClassifier(objective='binary',n_estimators=250,learning_rate=.04,num_leaves=15,min_child_samples=150,reg_lambda=10,verbosity=-1,n_jobs=2,random_state=20261118,deterministic=True,force_col_wise=True)
   model.fit(a,y[tr],categorical_feature=cat);pv=model.predict_proba(b)[:,1]
  else:
   pre=ColumnTransformer([('num',Pipeline([('impute',SimpleImputer(strategy='median',add_indicator=True)),('scale',StandardScaler())]),num),('cat',Pipeline([('impute',SimpleImputer(strategy='most_frequent')),('encode',OneHotEncoder(handle_unknown='ignore',sparse_output=False))]),cat)])
   model=Pipeline([('pre',pre),('model',LogisticRegression(C=.1,max_iter=400,solver='lbfgs'))]);model.fit(x.iloc[tr],y[tr]);pv=model.predict_proba(x.iloc[va])[:,1]
  preds[name][va]=pv;row={'fold':fold,'model':name,'n_train':len(tr),'n_valid':len(va),'auc':roc_auc_score(y[va],pv),'ap':average_precision_score(y[va],pv)};folds.append(row);print(row)
pd.DataFrame(folds).to_csv(O/'robustness-folds.csv',index=False)
curves=[];summary=[]
for name,p in preds.items():
 order=np.argsort(-p,kind='stable');summary.append({'model':name,'oof_auc':roc_auc_score(y,p),'oof_ap':average_precision_score(y,p)})
 for capacity in [.01,.025,.05,.1,.2,.3,.5,1.]:
  n=int(len(y)*capacity);positives=int(y[order[:n]].sum());precision=positives/n;curves.append({'model':name,'capacity':capacity,'queue_n':n,'positives':positives,'precision':precision,'recall':positives/y.sum(),'lift':precision/y.mean()})
rng=np.random.default_rng(SEED);diff=[]
for _ in range(500):
 ix=rng.integers(0,len(y),len(y));base=roc_auc_score(y[ix],preds['LightGBM-original'][ix]);diff.append([base-roc_auc_score(y[ix],preds[k][ix]) for k in ['LightGBM-service-only','Logistic-original']])
boot={k:np.quantile(np.array(diff)[:,i],[.025,.975]).tolist() for i,k in enumerate(['original_minus_service_only','original_minus_logistic'])}
res={'rows':len(d),'folds':3,'summary':summary,'paired_auc_difference_95_bootstrap':boot,'restricted_features':restricted,'elapsed_job_wall_seconds':time.perf_counter()-START,'limits':'Post-draft robustness, exposed snapshot, not prospective/causal validation; bootstrap conditional on folds and predictions, not all model-fitting uncertainty.'}
pd.DataFrame(summary).to_csv(O/'robustness-summary.csv',index=False);pd.DataFrame(curves).to_csv(O/'robustness-capacity.csv',index=False);(O/'robustness.json').write_text(json.dumps(res,indent=2));pd.DataFrame({'Customer_ID':d.Customer_ID,'y':y,**preds}).to_csv(O/'robustness-oof.csv',index=False)
print(json.dumps(res,indent=2))
fig,axes=plt.subplots(1,2,figsize=(11,4.2));colors=['#478575','#c47c4e','#617d99']
for (name,p),color in zip(preds.items(),colors):
 tab=pd.DataFrame(curves);tab=tab[tab.model==name];axes[0].plot(tab.capacity,tab.recall,'o-',label=name,color=color);axes[1].plot(tab.capacity,tab.lift,'o-',color=color)
axes[0].plot([0,1],[0,1],':',color='gray');axes[0].set(xlabel='Queue fraction',ylabel='Share of observed churners',title='Out-of-fold capacity curve');axes[0].legend(fontsize=8);axes[1].axhline(1,ls=':',color='gray');axes[1].set(xlabel='Queue fraction',ylabel='Sample lift',title='Ranking is not treatment response');fig.tight_layout();fig.savefig(F/'robustness.png',dpi=160);plt.close(fig)
