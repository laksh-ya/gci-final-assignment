"""Independent read-only recompute of GCI final-assignment headline claims.
Inputs (paths below). Source hashes verified:
 Record.csv sha256 5bd563bb77b357920832510b78d6842060d928cb5de8c0aaf79aa2a647e2271a
 Client.csv sha256 264a58512dc857fff29e11ef43fd53bc4407be23aac9dcc2c0df23536c800778
Conventions: eqpdays bins are LEFT-closed [a,a+w); ovrmou quartiles use qcut on ovrmou>0;
care = custcare_Mean>0; zone = months 6..12 inclusive & eqpdays 300..400 inclusive."""
import sys, pandas as pd, numpy as np, warnings
warnings.filterwarnings('ignore')
R = sys.argv[1] if len(sys.argv)>1 else 'Record.csv'; C = sys.argv[2] if len(sys.argv)>2 else 'Client.csv'
df = pd.read_csv(R).merge(pd.read_csv(C, low_memory=False), on='Customer_ID')
print('shape', df.shape, 'churn', round(df.churn.mean(),5))
print('\n[1] avg6mou missingness / churn by months'); print(df.groupby('months').agg(n=('churn','size'),avg6_miss=('avg6mou',lambda s:s.isna().mean()),churn=('churn','mean')).head(8).round(4))
b = df[df.avg6mou.isna()]; print('block n',len(b),'churn',round(b.churn.mean(),4),'mean months',round(b.months.mean(),2))
for lab,m in [('m6',b.months==6),('m7',b.months==7),('m8+',b.months>=8),('m12-48',b.months.between(12,48))]: print(lab,int(m.sum()),round(b[m].churn.mean(),4))
print('\n[2] eqpdays 30d bins [a,a+30)'); e=df[df.eqpdays.between(0,600)]; print(e.groupby((e.eqpdays//30)*30).churn.agg(['size','mean']).round(3).loc[210:360])
print('\n[3] zone / missing flags'); z=df.months.between(6,12)&df.eqpdays.between(300,400); print('zone',int(z.sum()),round(df[z].churn.mean(),4))
for c in ['change_mou','hnd_webcap','hnd_price']: m=df[c].isna(); print(c,'missing',int(m.sum()),round(df[m].churn.mean(),4))
print('\n[4] overage'); o=df.ovrmou_Mean; print('zero share',round((o==0).mean(),3),'churn',round(df[o==0].churn.mean(),3)); pos=df[o>0]; print(pos.groupby(pd.qcut(pos.ovrmou_Mean,4)).churn.agg(['size','mean']).round(3))
s=(df.ovrrev_Mean/df.rev_Mean.where(df.rev_Mean>0)).clip(0,1); print(df.groupby(pd.qcut(s[s>0],6,duplicates='drop')).churn.agg(['size','mean']).round(3))
low=df.totmrc_Mean<=df.totmrc_Mean.quantile(.2); hi=o>=o[o>0].quantile(.75); print('low-rev&top-overage',int((low&hi).sum()),round(df[low&hi].churn.mean(),4))
print('\n[5] care by tenure'); care=df.custcare_Mean>0
for lab,(a,bb) in {'6-9':(6,9),'10-12':(10,12),'13-24':(13,24),'25+':(25,99)}.items():
    s=df[df.months.between(a,bb)]; k=care[s.index]; print(lab,'yes',int(k.sum()),round(s[k].churn.mean(),3),'no',round(s[~k].churn.mean(),3))
print('\n[6] CONFOUND CHECK: eqpdays>=300 vs tenure')
print('months<=9 & eqpdays>=300:',int(((df.months<=9)&(df.eqpdays>=300)).sum()))
for m in (10,11,12): print('share eqpdays>=300 at months',m, round((df[df.months==m].eqpdays>=300).mean(),3))
print('churn by months | eqpdays<300'); print(df[df.eqpdays<300].groupby('months').churn.agg(['size','mean']).round(3).loc[8:14].T.to_string())
print('churn by months | eqpdays>=300'); print(df[df.eqpdays>=300].groupby('months').churn.agg(['size','mean']).round(3).loc[10:16].T.to_string())
for lab,s in [('months>=24',df[df.months>=24]),('months 13-23',df[df.months.between(13,23)])]:
    s=s.assign(b=(s.eqpdays//20)*20); print(lab,'20d eqpdays bins'); print(s[s.b.between(240,360)].groupby('b').churn.agg(['size','mean']).round(3).T.to_string())
print('\n[7] decile churn-range screen (median-filled, descriptive only)')
y=df.churn.values; res=[]
for c in [x for x in df.select_dtypes('number').columns if x not in('churn','Customer_ID')]:
    x=df[c].fillna(df[c].median())
    try: g=pd.Series(y).groupby(pd.qcut(x,10,duplicates='drop').values,observed=True).mean(); res.append((c,g.max()-g.min()))
    except Exception: pass
print(pd.DataFrame(res,columns=['col','range']).sort_values('range',ascending=False).head(25).round(3).to_string(index=False))
