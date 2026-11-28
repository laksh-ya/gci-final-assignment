import json,numpy as np,pandas as pd,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
fm.fontManager.addfont('fonts/HankenGrotesk.ttf')
R='results/';O='fig/'
T='#2F5D50';A='#C8421F';G='#B9B3A6';D='#1A1F1D';L='#E9E4D8';P='#F5F2EB'
plt.rcParams.update({'font.family':'Hanken Grotesk','font.size':14,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':G,'axes.labelcolor':D,'xtick.color':D,'ytick.color':D,'figure.facecolor':P,'axes.facecolor':P,'savefig.facecolor':P})
r=json.load(open(R+'results.json'))
def save(f,n): f.savefig(O+n,dpi=200,bbox_inches='tight');plt.close(f)
# f1 equipment raw + tenure matched
d=pd.read_csv('data/Client.csv').merge(pd.read_csv('data/Record.csv'),on='Customer_ID')
eq=r['eda']['equipment'];lab=['0-90','91-180','181-300','301-600','600+']
f,ax=plt.subplots(figsize=(6.0,4.4));v=[e['mean']*100 for e in eq];ax.bar(lab,v,color=[G,G,G,A,A])
for i,x in enumerate(v): ax.text(i,x+1,f'{x:.0f}%',ha='center',fontsize=13,color=D)
ax.set_ylim(0,70);ax.set_ylabel('Churn rate (%)');ax.set_xlabel('Handset age (days)');save(f,'f1a.png')
f,ax=plt.subplots(figsize=(6.0,4.4))
for m,c in zip([12,18,24],[A,T,'#6B726E']):
    s_=d[d.months==m].copy();s_['q']=pd.qcut(s_.eqpdays,4,labels=False)
    y=s_.groupby('q').churn.mean()*100;ax.plot(range(4),y.values,marker='o',lw=2.8,color=c,label=f'{m} months of service');ax.text(3.08,y.values[-1],f'{y.values[-1]:.0f}%',va='center',color=c,fontsize=12);ax.text(-0.08,y.values[0],f'{y.values[0]:.0f}%',va='center',ha='right',color=c,fontsize=12)
ax.set_xticks(range(4));ax.set_xticklabels(['Newest','','','Oldest']);ax.set_xlim(-0.5,3.5)
ax.set_ylim(30,72);ax.legend(frameon=False,fontsize=12,loc='lower right');ax.set_ylabel('Churn rate (%)');ax.set_xlabel('Handset age quartile, within each tenure group');save(f,'f1b.png')
# f2 importance
p=pd.read_csv(R+'permutation-importance.csv').sort_values('mean_auc_drop').tail(8)
nm={'months':'Months of service','eqpdays':'Handset age (days)','change_mou':'Change in minutes of use','mou_Mean':'Mean minutes of use','totmrc_Mean':'Monthly recurring charge','avgqty':'Average call count','hnd_price':'Handset price','change_rev':'Change in revenue'}
f,ax=plt.subplots(figsize=(6.0,4.6));ax.barh([nm.get(x,x) for x in p.feature],p.mean_auc_drop,xerr=p['std'],color=T,error_kw={'ecolor':G})
ax.set_xlabel('AUC lost when the field is shuffled (mean of folds)');save(f,'f2.png')
# f3 model selection
s=pd.read_csv(R+'selection.csv').sort_values('auc');f,ax=plt.subplots(figsize=(5.8,2.4))
cols=[G,G,T];ax.barh(s.model,s.auc,color=cols);ax.set_xlim(0.5,0.7)
for i,x in enumerate(s.auc): ax.text(x+0.003,i,f'{x:.3f}',va='center',color=D)
ax.set_xlabel('ROC-AUC on the 10,000-row selection split');save(f,'f3.png')
# f4 capture
tp=pd.read_csv(R+'test-predictions.csv').sort_values('risk_sample',ascending=False);n=len(tp);tot=tp.y.sum()
cum=tp.y.cumsum().values/tot;x=np.arange(1,n+1)/n*100
f,ax=plt.subplots(figsize=(5.9,5.1));ax.plot(x,cum*100,color=T,lw=3,label='Model ranking');ax.plot([0,100],[0,100],color=G,ls='--',lw=2,label='Random contact')
k=int(.1*n);ax.scatter([10],[cum[k-1]*100],color=A,s=90,zorder=5);ax.annotate(f'Top 10% of customers\ncontain {cum[k-1]*100:.1f}% of churners',(10,cum[k-1]*100),(22,8),arrowprops=dict(arrowstyle='-',color=A),color=D,fontsize=13)
ax.set_xlabel('Customers contacted, highest risk first (%)');ax.set_ylabel('Churners reached (%)');ax.legend(frameon=False,loc='upper left');ax.set_xlim(0,100);ax.set_ylim(0,100);save(f,'f4.png')
print('capture',{kk:round(cum[int(kk/100*n)-1]*100,1) for kk in (5,10,20,50)})
# f5 deciles
tp['dec']=pd.qcut(tp.risk_sample.rank(method='first',ascending=False),10,labels=False)+1
g=tp.groupby('dec').agg(obs=('y','mean'),pred=('risk_sample','mean'),n=('y','size'))
f,ax=plt.subplots(figsize=(11.4,3.9));ax.bar(g.index,g.obs*100,color=T,label='Observed churn');ax.plot(g.index,g.pred*100,color=A,marker='o',lw=2.5,label='Model score (calibrated)')
ax.axhline(tot/n*100,color=G,ls='--');ax.text(10.4,tot/n*100+1,'sample average 49.6%',ha='right',color=D,fontsize=11)
ax.set_xlabel('Risk decile (1 = highest scored)');ax.set_ylabel('Churn rate (%)');ax.set_ylim(0,100);ax.set_xticks(range(1,11));ax.legend(frameon=False,loc='upper right',ncol=2);save(f,'f5.png')
print(g.round(3).to_string())
# f6 robustness
rb=pd.read_csv(R+'robustness-summary.csv');lab={'LightGBM-original':'LightGBM, all allowed fields','Logistic-original':'Logistic regression','LightGBM-service-only':'LightGBM, service fields only (48)'}
rb=rb.sort_values('oof_auc');f,ax=plt.subplots(figsize=(5.8,2.4));ax.barh([lab[m] for m in rb.model],rb.oof_auc,color=[G,G,T] if rb.model.iloc[-1]=='LightGBM-original' else T);ax.set_xlim(0.5,0.7)
for i,x in enumerate(rb.oof_auc): ax.text(x+0.003,i,f'{x:.3f}',va='center',color=D)
ax.set_xlabel('3-fold out-of-fold AUC, 70,000 training and selection rows');save(f,'f6.png')
# f7 break-even
b=pd.read_csv(R+'business-sensitivity.csv').drop_duplicates(['six_month_contribution_units','incentive_per_contact_units'])
f,ax=plt.subplots(figsize=(6.0,4.6))
for c,col in zip([60,120,240],[A,T,'#6B726E']):
    q=b[b.six_month_contribution_units==c];ax.plot(q.incentive_per_contact_units,q.break_even_delta*100,marker='o',lw=2.5,color=col,label=f'{c} units per save')
ax.set_xlabel('Incentive per contact (units)');ax.set_ylabel('Retention gain to break even (points)');ax.legend(frameon=False);ax.set_xticks([0,5,15]);save(f,'f7.png')
# f9 subgroup queue rate
sg=pd.read_csv(R+'subgroup-audit.csv');sg=sg[sg.n>=300];f,ax=plt.subplots(figsize=(6.0,4.6))
col={'ethnic':A,'income':T,'area':'#6B726E'}
for a,q in sg.groupby('attribute'): ax.scatter(q.auc,q.queue_rate*100,s=70,color=col[a],alpha=.75,label=a)
ax.axhline(10,color=G,ls='--');ax.set_xlabel('ROC-AUC within group (test rows)');ax.set_ylabel('Share of group in top-10% queue (%)');ax.legend(frameon=False,title=None);save(f,'f9.png')
print(sg.groupby('attribute').agg(auc_min=('auc','min'),auc_max=('auc','max'),q_min=('queue_rate','min'),q_max=('queue_rate','max'),n=('n','sum')))
