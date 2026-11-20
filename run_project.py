# Run from the project root. Outputs are regenerated in results/ and figures/.
import os,time,json,hashlib,platform,warnings
from pathlib import Path
import numpy as np,pandas as pd,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import sklearn,lightgbm as lgb
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder,StandardScaler,OrdinalEncoder
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score,average_precision_score,brier_score_loss,log_loss,roc_curve
from sklearn.calibration import calibration_curve
from scipy.special import logit,expit
ROOT=Path.cwd();OUT=ROOT/'results';FIG=ROOT/'figures';OUT.mkdir(exist_ok=True);FIG.mkdir(exist_ok=True)
START=time.time();SEED=20261118
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'#faf9f6','axes.facecolor':'#faf9f6','axes.titleweight':'bold'})
COLORS=['#214d45','#c47c4e','#617d99','#a6aaa3']
versions={'python':platform.python_version(),'numpy':np.__version__,'pandas':pd.__version__,'sklearn':sklearn.__version__,'lightgbm':lgb.__version__}
print(versions)


client=pd.read_csv(ROOT/'data/Client.csv');record=pd.read_csv(ROOT/'data/Record.csv')
assert client.Customer_ID.is_unique and record.Customer_ID.is_unique
assert set(client.Customer_ID)==set(record.Customer_ID)
d=client.merge(record,on='Customer_ID',validate='one_to_one')
assert len(d)==100000 and set(d.churn.unique())=={0,1}
y=d.churn.astype(int)
hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [ROOT/'data/Client.csv',ROOT/'data/Record.csv']}
summary={'rows':len(d),'columns':len(d.columns),'churn_rate':float(y.mean()),'missing_cells':int(d.isna().sum().sum()),'duplicate_full_rows_without_id':int(d.drop(columns='Customer_ID').duplicated().sum()),'raw_hashes':hashes}
print(json.dumps(summary,indent=2))
missing=d.isna().mean().sort_values(ascending=False);missing.to_csv(OUT/'missingness.csv')
print('Highest missing fractions:',missing.head(12).to_dict())
fig,ax=plt.subplots(figsize=(8,4));missing.head(12).sort_values().plot.barh(ax=ax,color=COLORS[0]);ax.set(xlabel='Fraction missing',title='Missing data require a training-only policy');fig.tight_layout();fig.savefig(FIG/'missingness.png',dpi=160);plt.close(fig)


d['subs_departed']=d.uniqsubs-d.actvsubs
checks={}
for name,col,bins in [('tenure','months',[0,6,12,24,36,100]),('equipment','eqpdays',[-1,90,180,300,600,10000]),('overage','ovrmou_Mean',[-1,0,30,100,10000])]:
 b=pd.cut(d[col],bins,include_lowest=True);tab=d.groupby(b,observed=True).churn.agg(['size','mean']);checks[name]=tab.reset_index().astype({col:str}).to_dict(orient='records');print(name,tab)
fig,axes=plt.subplots(1,3,figsize=(13,4))
for ax,(name,col,bins) in zip(axes,[('Tenure / months','months',[0,6,12,24,36,100]),('Equipment age / days','eqpdays',[-1,90,180,300,600,10000]),('Overage / minutes','ovrmou_Mean',[-1,0,30,100,10000])]):
 tab=d.groupby(pd.cut(d[col],bins,include_lowest=True),observed=True).churn.agg(['size','mean']);ax.bar(range(len(tab)),tab['mean'],color=COLORS[0]);ax.set_xticks(range(len(tab)),[str(z) for z in tab.index],rotation=45,ha='right',fontsize=8);ax.set_title(name);ax.set_ylim(0,.7);ax.set_ylabel('Snapshot churn share')
fig.suptitle('Useful signals, not intervention effects',fontsize=16);fig.tight_layout();fig.savefig(FIG/'eda-signals.png',dpi=160);plt.close(fig)


exclude=['Customer_ID','churn','crclscod','asl_flag','prizm_social_one','area','truck','rv','ownrent','lor','dwlltype','marital','adults','infobase','income','numbcars','HHstatin','dwllsize','forgntvl','ethnic','kid0_2','kid3_5','kid6_10','kid11_15','kid16_17','creditcd']
features=[c for c in d if c not in exclude]
X=d[features].copy();cat=list(X.select_dtypes('object').columns);num=[c for c in features if c not in cat]
idx=np.arange(len(d));train,rest=train_test_split(idx,test_size=.4,stratify=y,random_state=SEED)
select,rest=train_test_split(rest,test_size=.75,stratify=y.iloc[rest],random_state=SEED+1)
cal,test=train_test_split(rest,test_size=2/3,stratify=y.iloc[rest],random_state=SEED+2)
assert not(set(train)&set(test));splits={'train':train,'select':select,'calibration':cal,'test':test}
pd.DataFrame([(k,len(v),float(y.iloc[v].mean()))for k,v in splits.items()],columns=['split','n','churn_share']).to_csv(OUT/'split-summary.csv',index=False)
assignment={i:k for k,v in splits.items() for i in v}
pd.DataFrame({'Customer_ID':d.Customer_ID,'split':[assignment[i] for i in idx]}).to_csv(OUT/'split-manifest.csv',index=False)
print({k:len(v)for k,v in splits.items()},'features',len(features),'categorical',cat)
# VIF on training-only shortlisted numeric features. High VIF is redundancy, not automatic deletion for trees.
vif_cols=['months','eqpdays','rev_Mean','mou_Mean','ovrmou_Mean','custcare_Mean','change_mou','subs_departed']
vf=X.iloc[train][vif_cols].fillna(X.iloc[train][vif_cols].median());z=(vf-vf.mean())/vf.std();inv=np.linalg.pinv(z.corr().values);vifs={c:float(inv[i,i])for i,c in enumerate(vif_cols)};print('Shortlist VIF',vifs)


num_pipe=Pipeline([('impute',SimpleImputer(strategy='median',add_indicator=True)),('scale',StandardScaler())])
cat_pipe=Pipeline([('impute',SimpleImputer(strategy='most_frequent')),('encode',OneHotEncoder(handle_unknown='ignore',sparse_output=False))])
pre=ColumnTransformer([('num',num_pipe,num),('cat',cat_pipe,cat)])
logistic=Pipeline([('pre',pre),('model',LogisticRegression(C=.1,max_iter=400,solver='lbfgs'))])
logistic.fit(X.iloc[train],y.iloc[train]);ps=logistic.predict_proba(X.iloc[select])[:,1]
selection=[{'model':'Logistic regression','auc':roc_auc_score(y.iloc[select],ps),'ap':average_precision_score(y.iloc[select],ps)}]
enc=OrdinalEncoder(handle_unknown='use_encoded_value',unknown_value=-1,encoded_missing_value=-1)
enc.fit(X.iloc[train][cat])
def treeframe(ix):
 q=X.iloc[ix].copy();q[cat]=enc.transform(q[cat]);return q
Xt=treeframe(train);Xs=treeframe(select);models={'Logistic regression':logistic}
for name,leaves in [('LightGBM 7 leaves',7),('LightGBM 15 leaves',15)]:
 m=lgb.LGBMClassifier(objective='binary',n_estimators=250,learning_rate=.04,num_leaves=leaves,min_child_samples=150,reg_lambda=10,verbosity=-1,n_jobs=2,random_state=SEED,deterministic=True,force_col_wise=True)
 m.fit(Xt,y.iloc[train],categorical_feature=cat);p=m.predict_proba(Xs)[:,1];models[name]=m;selection.append({'model':name,'auc':roc_auc_score(y.iloc[select],p),'ap':average_precision_score(y.iloc[select],p)})
sel=pd.DataFrame(selection).sort_values('auc',ascending=False);chosen=sel.iloc[0]['model'];winner=models[chosen]
print(sel.to_string(index=False));print('Chosen on selection set:',chosen);sel.to_csv(OUT/'selection.csv',index=False)
def predict(ix,model=winner):return model.predict_proba(X.iloc[ix] if isinstance(model,Pipeline) else treeframe(ix))[:,1]
pc=predict(cal);sigmoid=LogisticRegression(C=100000).fit(logit(np.clip(pc,1e-7,1-1e-7)).reshape(-1,1),y.iloc[cal])
def calibrate(p):return sigmoid.predict_proba(logit(np.clip(p,1e-7,1-1e-7)).reshape(-1,1))[:,1]


yt=y.iloc[test].to_numpy();pt=predict(test);p=calibrate(pt);pl=logistic.predict_proba(X.iloc[test])[:,1]
def metrics(a,p):return {'auc':float(roc_auc_score(a,p)),'average_precision':float(average_precision_score(a,p)),'brier':float(brier_score_loss(a,p)),'log_loss':float(log_loss(a,p))}
results={'selected_model':chosen,'uncalibrated':metrics(yt,pt),'calibrated':metrics(yt,p),'logistic_test':metrics(yt,pl),'constant_test':metrics(yt,np.repeat(y.iloc[train].mean(),len(test)))}
k=int(.1*len(test));order=np.argsort(-p,kind='stable');top=order[:k];precision=float(yt[top].mean());recall=float(yt[top].sum()/yt.sum());lift=precision/yt.mean()
results['top10']={'n':k,'positives':int(yt[top].sum()),'precision':precision,'recall':recall,'lift':float(lift),'random_expected_positives':float(k*yt.mean())}
rng=np.random.default_rng(SEED);boot=[]
for b in range(300):
 ii=rng.integers(0,len(test),len(test));a=yt[ii];pp=p[ii];oo=np.argsort(-pp,kind='stable')[:k];boot.append([roc_auc_score(a,pp),a[oo].mean(),a[oo].sum()/a.sum()])
results['bootstrap_95']={m:list(np.quantile(np.array(boot)[:,j],[.025,.975]).astype(float))for j,m in enumerate(['auc','precision_top10','recall_top10'])}
print(json.dumps(results,indent=2));pd.DataFrame({'Customer_ID':d.Customer_ID.iloc[test].values,'y':yt,'risk_sample':p}).to_csv(OUT/'test-predictions.csv',index=False)
fig,axes=plt.subplots(1,3,figsize=(13,4))
for name,pp,c in [('Selected',p,COLORS[0]),('Logistic',pl,COLORS[1])]:
 f,t,_=roc_curve(yt,pp);axes[0].plot(f,t,label=name,color=c)
axes[0].plot([0,1],[0,1],':',c='gray');axes[0].legend();axes[0].set(xlabel='False positive rate',ylabel='True positive rate',title='Held-out ROC')
obs,pred=calibration_curve(yt,p,n_bins=10,strategy='quantile');axes[1].plot(pred,obs,'o-',color=COLORS[0]);axes[1].plot([0,1],[0,1],':',c='gray');axes[1].set(xlabel='Predicted sample probability',ylabel='Observed sample fraction',title='Calibration on this sample only')
xs=np.arange(1,len(test)+1)/len(test);g=np.cumsum(yt[order])/yt.sum();axes[2].plot(xs,g,color=COLORS[0]);axes[2].plot([0,1],[0,1],':',c='gray');axes[2].axvline(.1,color=COLORS[1],ls='--');axes[2].set(xlabel='Queue fraction',ylabel='Share of observed churners',title='Capacity is not treatment uplift')
fig.tight_layout();fig.savefig(FIG/'model-evaluation.png',dpi=160);plt.close(fig)


importance=[]
if not isinstance(winner,Pipeline):
 gains=pd.Series(winner.booster_.feature_importance(importance_type='gain'),index=features).sort_values(ascending=False)
 q=treeframe(test);base=roc_auc_score(yt,p)
 for c in gains.head(12).index:
  drops=[]
  for z in range(3):
   qp=q.copy();qp[c]=rng.permutation(qp[c].values);drops.append(base-roc_auc_score(yt,winner.predict_proba(qp)[:,1]))
  importance.append({'feature':c,'mean_auc_drop':float(np.mean(drops)),'std':float(np.std(drops))})
 imp=pd.DataFrame(importance).sort_values('mean_auc_drop');imp.to_csv(OUT/'permutation-importance.csv',index=False)
 fig,ax=plt.subplots(figsize=(8,4));ax.barh(imp.feature,imp.mean_auc_drop,color=COLORS[0]);ax.set(xlabel='Held-out ROC-AUC decrease after permutation',title='Predictive signals are not intervention levers');fig.tight_layout();fig.savefig(FIG/'importance.png',dpi=160);plt.close(fig)
# A pre-specified-for-this-run ID-block stress test using the same model specification, retrained on the lowest IDs.
sort=np.argsort(d.Customer_ID.values);st,sv=sort[:80000],sort[80000:];stress=winner.__class__(**winner.get_params()) if not isinstance(winner,Pipeline) else __import__('sklearn').base.clone(winner)
if isinstance(stress,Pipeline):stress.fit(X.iloc[st],y.iloc[st]);sp=stress.predict_proba(X.iloc[sv])[:,1]
else:
 stressenc=OrdinalEncoder(handle_unknown='use_encoded_value',unknown_value=-1,encoded_missing_value=-1);stressenc.fit(X.iloc[st][cat]);qa=X.iloc[st].copy();qb=X.iloc[sv].copy();qa[cat]=stressenc.transform(qa[cat]);qb[cat]=stressenc.transform(qb[cat]);stress.fit(qa,y.iloc[st],categorical_feature=cat);sp=stress.predict_proba(qb)[:,1]
results['id_block_stress']={'auc':float(roc_auc_score(y.iloc[sv],sp)),'test_churn_share':float(y.iloc[sv].mean()),'note':'ID block, NOT chronological validation'}
audits=[]
for col in ['ethnic','income','area']:
 group=d.iloc[test][col].fillna('MISSING').astype(str).values
 for level in np.unique(group):
  mask=group==level;n=int(mask.sum())
  if n<200:continue
  audits.append({'attribute':col,'group':level,'n':n,'churn_share':float(yt[mask].mean()),'auc':float(roc_auc_score(yt[mask],p[mask])) if len(np.unique(yt[mask]))==2 else None,'queue_rate':float(np.isin(np.where(mask)[0],top).mean())})
pd.DataFrame(audits).to_csv(OUT/'subgroup-audit.csv',index=False);print('ID-block stress:',results['id_block_stress']);print('Subgroup monitoring rows',len(audits))


scenarios=[]
for contribution in [60,120,240]:
 for incentive in [0,5,15]:
  for delta in [.01,.03,.05]:
   contact_cost=2;net=1000*(delta*contribution-contact_cost-incentive)
   scenarios.append({'contacts':1000,'six_month_contribution_units':contribution,'contact_cost_units':contact_cost,'incentive_per_contact_units':incentive,'incremental_retention_absolute':delta,'net_contribution_units':net,'break_even_delta':(contact_cost+incentive)/contribution})
pd.DataFrame(scenarios).to_csv(OUT/'business-sensitivity.csv',index=False)
# Prior shift sensitivity: assumption only, not a deployment probability estimate.
prior=[];sample_prior=float(y.iloc[train].mean())
for pi in [.05,.10,.20,.50]:
 adj=expit(logit(np.clip(p,1e-7,1-1e-7))+logit(pi)-logit(sample_prior));prior.append({'assumed_population_churn':pi,'mean_adjusted_risk':float(adj.mean()),'top10_mean_adjusted_risk':float(adj[top].mean())})
pd.DataFrame(prior).to_csv(OUT/'prior-shift-sensitivity.csv',index=False)
# Bernoulli power approximation for a single two-arm pilot endpoint, not conditioned on model test labels.
from scipy.stats import norm
pilot={}
for control,event_reduction in [(.10,.02),(.20,.03),(.50,.03)]:
 treatment=control-event_reduction;pbar=(control+treatment)/2
 n=(norm.ppf(.975)*np.sqrt(2*pbar*(1-pbar))+norm.ppf(.8)*np.sqrt(control*(1-control)+treatment*(1-treatment)))**2/event_reduction**2
 pilot[str(control)]={'control_churn_assumed':control,'detectable_absolute_reduction':event_reduction,'n_per_arm_approx':int(np.ceil(n))}
results['pilot_power_assumptions']=pilot
results['runtime_seconds']=time.time()-START;results['versions']=versions;results['data_summary']=summary;results['selection']=selection;results['vif']=vifs;results['feature_policy']={'included':features,'excluded':exclude};results['eda']=checks
(OUT/'results.json').write_text(json.dumps(results,indent=2));print('Illustrative pilot sizes:',pilot);print('Executed CPU wall time seconds:',results['runtime_seconds'])

