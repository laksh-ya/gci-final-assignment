"""Fixed-fold logistic transformation sensitivity, exploratory and not model selection."""
from pathlib import Path
import time,json
import numpy as np,pandas as pd
from sklearn.model_selection import StratifiedKFold
from sklearn.preprocessing import OneHotEncoder,StandardScaler,FunctionTransformer
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score,average_precision_score
P=Path.cwd();O=P/'results';start=time.perf_counter();r=json.loads((O/'results.json').read_text());features=r['feature_policy']['included'];m=pd.read_csv(O/'split-manifest.csv');ids=m[m.split.isin(['train','select'])].Customer_ID
raw=pd.read_csv(P/'data/Client.csv').merge(pd.read_csv(P/'data/Record.csv'),on='Customer_ID',validate='one_to_one');raw['subs_departed']=raw.uniqsubs-raw.actvsubs;d=raw[raw.Customer_ID.isin(ids)].reset_index(drop=True);assert len(d)==70000
assert not set(d.Customer_ID)&set(m[m.split.isin(['calibration','test'])].Customer_ID)
x=d[features];y=d.churn.to_numpy();cat=list(x.select_dtypes('object'));num=[c for c in features if c not in cat];names=['standard-logistic','signed-log1p-logistic','winsorized-logistic'];pred={n:np.zeros(len(d)) for n in names};cv=StratifiedKFold(3,shuffle=True,random_state=20261119);rows=[];bounds=[];diagnostics=[]
for fold,(tr,va) in enumerate(cv.split(x,y),1):
 lo=x.iloc[tr][num].quantile(.005);hi=x.iloc[tr][num].quantile(.995)
 for c in num:
  a=x.iloc[tr][c];b=x.iloc[va][c];bounds.append({'fold':fold,'feature':c,'low_0p5':lo[c],'high_99p5':hi[c],'valid_nonmissing':int(b.notna().sum()),'valid_below':int((b<lo[c]).sum()),'valid_above':int((b>hi[c]).sum())})
 for name in names:
  a=x.iloc[tr].copy();b=x.iloc[va].copy()
  if name=='winsorized-logistic':a[num]=a[num].clip(lo,hi,axis=1);b[num]=b[num].clip(lo,hi,axis=1)
  if name=='signed-log1p-logistic':a[num]=np.sign(a[num])*np.log1p(abs(a[num]));b[num]=np.sign(b[num])*np.log1p(abs(b[num]))
  pre=ColumnTransformer([('num',Pipeline([('impute',SimpleImputer(strategy='median',add_indicator=True)),('scale',StandardScaler())]),num),('cat',Pipeline([('impute',SimpleImputer(strategy='most_frequent')),('encode',OneHotEncoder(handle_unknown='ignore',sparse_output=False))]),cat)])
  model=Pipeline([('pre',pre),('model',LogisticRegression(C=.1,max_iter=400,solver='lbfgs'))]);model.fit(a,y[tr]);pv=model.predict_proba(b)[:,1];pred[name][va]=pv;row={'fold':fold,'policy':name,'auc':roc_auc_score(y[va],pv),'ap':average_precision_score(y[va],pv),'iterations':int(max(model['model'].n_iter_))};rows.append(row);print(row,flush=True)
summary=[{'policy':n,'oof_auc':roc_auc_score(y,v),'oof_ap':average_precision_score(y,v)} for n,v in pred.items()];old=pd.read_csv(O/'robustness-oof.csv');j=pd.DataFrame({'Customer_ID':d.Customer_ID,'p':pred[names[0]]}).merge(old[['Customer_ID','Logistic-original']],on='Customer_ID',validate='one_to_one');maxdiff=float(abs(j.p-j['Logistic-original']).max());assert maxdiff<1e-9
rng=np.random.default_rng(20261121);boot=[]
for repeat in range(300):
 ix=rng.integers(0,len(y),len(y));base=roc_auc_score(y[ix],pred[names[0]][ix]);boot.append([roc_auc_score(y[ix],pred[n][ix])-base for n in names[1:]])
res={'rows':len(d),'folds':3,'fold_seed':20261119,'summary':summary,'baseline_previous_oof_max_difference':maxdiff,'auc_difference_95_conditional_bootstrap_policy_minus_standard':{n:np.quantile(np.array(boot)[:,i],[.025,.975]).tolist() for i,n in enumerate(names[1:])},'elapsed_job_wall_seconds':time.perf_counter()-start,'limits':['Post-draft exploratory analysis on exposed snapshot; no new selection or prospective validation.','All policies use original fixed C=.1 and 400 iterations. No transform, cap, feature or regularization search.','Winsor bounds .5th/99.5th percentiles fixed before this run and fit on each training fold only; indicators and scaler fit on same training fold.','Signed log1p preserves numeric sign; it is a representation choice, not proof observations are errors.','Intervals conditional on saved OOF predictions and fixed folds; not full fitting uncertainty.','Original calibration and fitting-holdout rows excluded.']}
pd.DataFrame(rows).to_csv(O/'transformation-folds.csv',index=False);pd.DataFrame(bounds).to_csv(O/'transformation-training-bounds.csv',index=False);pd.DataFrame({'Customer_ID':d.Customer_ID,'y':y,**pred}).to_csv(O/'transformation-oof.csv',index=False);(O/'transformation-sensitivity.json').write_text(json.dumps(res,indent=2));print(json.dumps(res,indent=2))
