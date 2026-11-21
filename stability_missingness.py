"""Fixed-fold descriptive missingness and importance sensitivity. Not model selection."""
import time,json,hashlib,itertools
from pathlib import Path
import numpy as np,pandas as pd
import lightgbm as lgb
from sklearn.preprocessing import OrdinalEncoder
from sklearn.model_selection import StratifiedKFold
from sklearn.metrics import roc_auc_score,average_precision_score
P=Path.cwd();O=P/'results';START=time.perf_counter();SEED=20261119
r=json.loads((O/'results.json').read_text());features=r['feature_policy']['included']
manifest=pd.read_csv(O/'split-manifest.csv');allowed=manifest[manifest.split.isin(['train','select'])].Customer_ID
raw=pd.read_csv(P/'data/Client.csv').merge(pd.read_csv(P/'data/Record.csv'),on='Customer_ID',validate='one_to_one');raw['subs_departed']=raw.uniqsubs-raw.actvsubs
d=raw[raw.Customer_ID.isin(allowed)].reset_index(drop=True);assert len(d)==70000
assert not set(d.Customer_ID)&set(manifest[manifest.split.isin(['calibration','test'])].Customer_ID)
y=d.churn.to_numpy();x=d[features];cat=list(x.select_dtypes('object'));num=[c for c in features if c not in cat]
# Groups are named from the dictionary, not chosen by validation association. Group permutation preserves within-group rows.
groups={'tenure':['months'],'equipment_age':['eqpdays'],'handset':['hnd_price','models','phones','refurb_new','hnd_webcap'],'account_history':['totmrc','totrev','totmou','avgrev','avgmou','avgqty','avg3rev','avg3mou','avg3qty','avg6rev','avg6mou','avg6qty'],'household_subscriber_counts':['uniqsubs','actvsubs','subs_departed'],'recent_change':['change_mou','change_rev'],'service_usage':[c for c in features if c.endswith('_Mean')]}
groups={k:[c for c in v if c in features] for k,v in groups.items()};assert all(groups.values())
assert len(set(sum(groups.values(),[])))==len(sum(groups.values(),[]))
remaining=[c for c in features if c not in sum(groups.values(),[])];groups['other_included']=remaining
assert set(sum(groups.values(),[]))==set(features)
cv=StratifiedKFold(3,shuffle=True,random_state=SEED);names=['native-missing','median-imputed','missingness-only'];pred={k:np.zeros(len(d)) for k in names};fold_col=np.zeros(len(d),int);metrics=[];imp=[];gains=[];strata=[]
for fold,(tr,va) in enumerate(cv.split(x,y),1):
 fold_col[va]=fold;a=x.iloc[tr].copy();b=x.iloc[va].copy()
 if cat:
  enc=OrdinalEncoder(handle_unknown='use_encoded_value',unknown_value=-1,encoded_missing_value=-1);a[cat]=enc.fit_transform(a[cat]);b[cat]=enc.transform(b[cat])
 for name in names:
  aa=a.copy();bb=b.copy();cats=cat
  if name=='median-imputed':
   med=aa[num].median();aa[num]=aa[num].fillna(med);bb[num]=bb[num].fillna(med)
   # Category encoding stays unchanged; negative missing codes are missing to LightGBM.
  elif name=='missingness-only':
   aa=x.iloc[tr].isna().astype('int8');bb=x.iloc[va].isna().astype('int8');cats=[]
  model=lgb.LGBMClassifier(objective='binary',n_estimators=250,learning_rate=.04,num_leaves=15,min_child_samples=150,reg_lambda=10,verbosity=-1,n_jobs=2,random_state=20261118,deterministic=True,force_col_wise=True)
  model.fit(aa,y[tr],categorical_feature=cats);pv=model.predict_proba(bb)[:,1];pred[name][va]=pv;base=roc_auc_score(y[va],pv)
  row={'fold':fold,'policy':name,'n_train':len(tr),'n_valid':len(va),'auc':base,'ap':average_precision_score(y[va],pv)};metrics.append(row);print(row,flush=True)
  if name=='native-missing':
   gain=model.booster_.feature_importance(importance_type='gain');gains.extend({'fold':fold,'feature':c,'gain':float(g),'gain_share':float(g/gain.sum())} for c,g in zip(features,gain))
   rng=np.random.default_rng(SEED+fold)
   for group,cols in groups.items():
    for repeat in range(3):
     z=bb.copy();perm=rng.permutation(len(z));z[cols]=bb[cols].iloc[perm].to_numpy();score=roc_auc_score(y[va],model.predict_proba(z)[:,1]);imp.append({'fold':fold,'group':group,'repeat':repeat,'baseline_auc':base,'permuted_auc':score,'auc_drop':base-score})
  nmissing=x.iloc[va].isna().sum(axis=1).to_numpy()
  for lo,hi,label in [(0,0,'none'),(1,2,'one_to_two'),(3,999,'three_or_more')]:
   m=(nmissing>=lo)&(nmissing<=hi)
   strata.append({'fold':fold,'policy':name,'missing_fields':label,'n':int(m.sum()),'churn_share':float(y[va][m].mean()) if m.any() else None,'auc':float(roc_auc_score(y[va][m],pv[m])) if len(np.unique(y[va][m]))==2 else None})
summary=[{'policy':k,'oof_auc':roc_auc_score(y,v),'oof_ap':average_precision_score(y,v)} for k,v in pred.items()]
old=pd.read_csv(O/'robustness-oof.csv');j=pd.DataFrame({'Customer_ID':d.Customer_ID,'native':pred['native-missing']}).merge(old[['Customer_ID','LightGBM-original']],on='Customer_ID',validate='one_to_one');maxdiff=float(np.max(np.abs(j.native-j['LightGBM-original'])))
assert maxdiff<1e-12
rng=np.random.default_rng(SEED+100);deltas=[]
for rep in range(300):
 ix=rng.integers(0,len(y),len(y));base=roc_auc_score(y[ix],pred['native-missing'][ix]);deltas.append([base-roc_auc_score(y[ix],pred[n][ix]) for n in names[1:]])
ci={n:np.quantile(np.array(deltas)[:,k],[.025,.975]).tolist() for k,n in enumerate(names[1:])}
importance=pd.DataFrame(imp);foldimp=importance.groupby(['fold','group'],as_index=False).auc_drop.mean();ranks=foldimp.pivot(index='group',columns='fold',values='auc_drop').rank(ascending=False);rankcorr=ranks.corr(method='spearman')
res={'rows':len(d),'fold_seed':SEED,'folds':3,'summary':summary,'original_oof_max_absolute_difference':maxdiff,'auc_difference_95_conditional_bootstrap_native_minus_policy':ci,'group_definitions':groups,'fold_group_rank_spearman':{f'{a}_{b}':float(rankcorr.loc[a,b]) for a,b in itertools.combinations(rankcorr.columns,2)},'elapsed_job_wall_seconds':time.perf_counter()-START,'limitations':['Exploratory post-draft analysis on exposed snapshot; not new selection or prospective validation.','No original test/calibration rows in fitting or scoring.','Numeric median imputation fits only each fold training rows; categorical missing handling unchanged.','Group permutation can break between-group correlations and describes reliance, not causal effect.','Missingness-only fit describes collection-pattern association, not its mechanism or future stability.','Intervals resample fixed OOF predictions, conditional on folds/models; not full fitting uncertainty.']}
pd.DataFrame(metrics).to_csv(O/'missingness-folds.csv',index=False);pd.DataFrame(strata).to_csv(O/'missingness-strata.csv',index=False);pd.DataFrame(gains).to_csv(O/'importance-gain-by-fold.csv',index=False);importance.to_csv(O/'importance-group-permutations.csv',index=False);foldimp.to_csv(O/'importance-group-by-fold.csv',index=False);pd.DataFrame({'Customer_ID':d.Customer_ID,'fold':fold_col,'y':y,**pred}).to_csv(O/'missingness-oof.csv',index=False);(O/'stability-missingness.json').write_text(json.dumps(res,indent=2));print(json.dumps(res,indent=2))

# Figure: regenerate figures/stability-missingness.png from the artifacts computed above.
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
COLORS=['#214d45','#c47c4e','#617d99']
FIG=P/'figures';FIG.mkdir(exist_ok=True)
order=foldimp.groupby('group').auc_drop.mean().sort_values().index.tolist()
labels={'service_usage':'service usage','tenure':'tenure','equipment_age':'equipment age','recent_change':'recent change','account_history':'account history','handset':'handset','household_subscriber_counts':'household subscriber counts','other_included':'other included'}
fig,axes=plt.subplots(1,2,figsize=(12,5))
for k,fold in enumerate([1,2,3]):
 sub=foldimp[foldimp.fold==fold].set_index('group')
 axes[0].scatter([sub.loc[g,'auc_drop'] for g in order],list(range(len(order))),color=COLORS[k],label=f'Fold {fold}',s=26)
axes[0].set_yticks(range(len(order)));axes[0].set_yticklabels([labels[g] for g in order],fontsize=9)
axes[0].set(xlabel='ROC-AUC decrease after group permutation',title='Similar group reliance across three folds');axes[0].legend(fontsize=8)
auc={s['policy']:s['oof_auc'] for s in summary}
pols=['native-missing','median-imputed','missingness-only']
axes[1].barh(range(3),[auc[p] for p in pols],color=COLORS)
axes[1].set_yticks(range(3));axes[1].set_yticklabels(pols,fontsize=9)
axes[1].axvline(.5,ls=':',color='gray');axes[1].set_xlim(.47,.71);axes[1].set(xlabel='Pooled out-of-fold ROC-AUC',title='Native vs numeric imputation vs indicators')
fig.suptitle('Exploratory train+selection diagnostics, not causal or prospective validation')
fig.tight_layout();fig.savefig(FIG/'stability-missingness.png',dpi=160);plt.close(fig)
print('figure written:',FIG/'stability-missingness.png',flush=True)
