from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
F='fig/'
PAPER='F5F2EB';INK='1A1F1D';MUT='6B726E';RUST='C8421F';GRN='2F5D50';LINE='D6D0C2'
H='Faculty Glyphic';B='Hanken Grotesk'
def rgb(h): return RGBColor.from_string(h)
P=Presentation();P.slide_width=Inches(13.333);P.slide_height=Inches(7.5)
n=[0]
def slide(bg=PAPER):
    s=P.slides.add_slide(P.slide_layouts[6]);n[0]+=1
    f=s.background.fill;f.solid();f.fore_color.rgb=rgb(bg);return s
def tx(s,x,y,w,h,text,size=16,font=B,color=INK,align=PP_ALIGN.LEFT,anchor=MSO_ANCHOR.TOP,ls=1.15,sp=0):
    t=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h));tf=t.text_frame;tf.word_wrap=True
    tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0;tf.vertical_anchor=anchor
    paras=text if isinstance(text,list) else [text]
    for i,p in enumerate(paras):
        para=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        runs=p if isinstance(p,list) else [(p,{})]
        for r_ in runs:
            if isinstance(r_,str): r_=(r_,{})
            r=para.add_run();r.text=r_[0];o=r_[1]
            r.font.name=o.get('font',font);r.font.size=Pt(o.get('size',size));r.font.color.rgb=rgb(o.get('color',color))
        para.alignment=align;para.line_spacing=ls;para.space_after=Pt(sp)
    return t
def rule(s,x,y,w,color=LINE,wt=1):
    l=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(x),Inches(y),Inches(w),Pt(wt));l.fill.solid();l.fill.fore_color.rgb=rgb(color);l.line.fill.background();l.shadow.inherit=False
def vrule(s,x,y,h,color=LINE):
    l=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(x),Inches(y),Pt(1),Inches(h));l.fill.solid();l.fill.fore_color.rgb=rgb(color);l.line.fill.background();l.shadow.inherit=False
def title(s,text,w=11.6,color=INK):
    tx(s,0.7,0.55,w,1.3,text,size=30,font=H,color=color,ls=1.08)
def foot(s,src,dark=False):
    c='A8A89E' if dark else MUT
    tx(s,0.7,7.0,10.5,0.3,src,size=10.5,color=c)
    tx(s,12.0,7.0,0.65,0.3,str(n[0]),size=10.5,color=c,align=PP_ALIGN.RIGHT)
def pic(s,name,x,y,w=None,h=None):
    kw={}
    if w: kw['width']=Inches(w)
    if h: kw['height']=Inches(h)
    return s.shapes.add_picture(F+name,Inches(x),Inches(y),**kw)
def bignum(s,x,y,num,label,w=3.6,color=RUST,size=60):
    tx(s,x,y,w,1.1,num,size=size,font=H,color=color,ls=1.0)
    tx(s,x,y+size/72*1.25,w,1.0,label,size=15,color=INK)
# 1 title
s=slide(INK)
tx(s,0.7,0.7,8,0.4,'GCI WORLD 2026 FINAL ASSIGNMENT',size=12,color='A8A89E')
tx(s,0.7,2.0,10.6,2.6,'Who to call before they leave',size=60,font=H,color='F5F2EB',ls=1.02)
tx(s,0.7,4.35,8.2,1.2,'A telecom retention plan built on what 100,000 customer records say about handset age, tenure and usage, and a randomised pilot to learn whether calling them works.',size=18,color='D8D3C6',ls=1.3)
rule(s,0.7,6.35,11.9,'45504C')
tx(s,0.7,6.5,8,0.35,'Lakshya Rathi  |  Business proposal for Company A, anonymous telecom operator',size=12,color='A8A89E')
sh=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(11.7),Inches(0.7),Inches(0.9),Inches(0.12));sh.fill.solid();sh.fill.fore_color.rgb=rgb(RUST);sh.line.fill.background()
# 2 problem
s=slide();title(s,'The business question is who to contact, not who will churn')
bignum(s,0.7,2.2,'0.93%','monthly postpaid phone churn at T-Mobile US in FY2025. A real operator loses about one customer in a hundred each month.',w=4.6,color=MUT)
bignum(s,0.7,4.5,'49.6%','of the 100,000 customers in our data are labelled churners. The sample was balanced for modelling, so this is not a market rate.',w=4.6,color=RUST)
vrule(s,5.7,2.2,4.3)
tx(s,6.1,2.2,6.4,4.4,[[('Retention offers cost money and contacts have limits.',{'font':H,'size':22})],
 'A team can call a few thousand customers a month, not all of them. If it calls the wrong ones, it spends on people who would have stayed.',
 'So the job is a ranking. Put the customers most likely to leave at the top, contact from the top, and check that the contact actually changes behaviour.',
 [('Course data: Client.csv and Record.csv, 100 columns, 342,969 missing cells, split 60 / 10 / 10 / 20 into train, selection, calibration and test.',{'size':13,'color':MUT})]],size=16,ls=1.3,sp=12)
foot(s,'Sources: course dataset; [1] T-Mobile US FY2025 results, SEC exhibit 99.2')
# 3 handset
s=slide();title(s,'Older handsets churn more, and tenure does not explain it away')
pic(s,'f1a.png',0.7,1.9,w=5.5);pic(s,'f1b.png',6.85,1.9,w=5.5)
tx(s,0.7,6.15,5.7,0.7,'Raw churn jumps from 38-44% to 56% once the handset is older than 300 days.',size=14)
tx(s,6.85,6.15,5.7,0.7,'Holding tenure fixed, the newest-handset quartile churns least: 38% against 56% at 24 months.',size=14)
foot(s,'Source: Client.csv + Record.csv, 100,000 customers; quartiles within 12, 18 and 24 months of service')
# 4 signals
s=slide();title(s,'Three signals carry most of the model: time with us, handset age, falling usage')
pic(s,'f2.png',6.6,1.9,w=6.0)
tx(s,0.7,2.2,5.4,4.5,[[('Months of service',{'font':H,'size':20})],'The strongest signal. Churn is not highest among the newest customers; the 12 to 24 month band churns most (52%).',
 [('Handset age',{'font':H,'size':20})],'Customers on old equipment are a natural target for a handset-refresh offer.',
 [('Change in minutes of use',{'font':H,'size':20})],'Usage that is shrinking is an early warning: 54% churn where minutes fell by more than 120, against 47% where usage grew.'],size=15,ls=1.28,sp=8)
foot(s,'Source: permutation importance, 5 repeats, selection split; AUC lost when a field is shuffled')
# 5 queue
s=slide();title(s,'About 78% of the top-10% queue churned in this sample, against 50% overall')
pic(s,'f4.png',0.7,1.9,w=5.7)
bignum(s,7.1,2.1,'77.8%','of the 2,000 highest-scored test customers churned (1,556). The test base rate is 49.6%. These customers were scored, not called.',w=5.4)
bignum(s,7.1,4.35,'+565','more churners in this queue than 2,000 randomly chosen customers would hold (1,556 against 991). The queue holds 15.7% of all test churners.',w=5.4,color=GRN)
tx(s,7.1,6.35,5.4,0.6,'Lift is a modest 1.57x. This is a useful ranking, not a crystal ball.',size=14,color=MUT)
foot(s,'Source: 20,000-row test split, LightGBM, calibrated scores')
# 6 calibration
s=slide();title(s,'In this study sample the scores track churn; they are not deployment probabilities')
pic(s,'f5.png',1.3,1.75,w=10.4)
tx(s,0.9,5.95,11.5,0.9,'Predicted and observed churn move together across the ten deciles, from 78% to 21%. This holds for a sample where half the customers churn. Real churn is near 1% a month, so absolute probabilities would need re-weighting to the operator\u2019s own rate before use. Calibration cuts the Brier score from 0.2233 to 0.2229, against 0.25 for the average.',size=14.5,ls=1.3)
foot(s,'Source: 20,000-row test split, 2,000 customers per decile')
# 7 model
s=slide();title(s,'Boosted trees beat a linear model, and the gap survives a harder test')
tx(s,0.7,1.85,5.8,0.3,'Model choice on the selection split',size=13,color=MUT);pic(s,'f3.png',0.7,2.2,w=5.8)
tx(s,0.7,4.55,5.8,0.3,'Same comparison, 3-fold out-of-fold on 70,000 rows',size=13,color=MUT);pic(s,'f6.png',0.7,4.9,w=5.8)
vrule(s,7.0,1.9,4.9)
bignum(s,7.4,1.9,'0.687','test AUC, with a 95% bootstrap interval of 0.680 to 0.694. Logistic regression scores 0.621.',w=5.2,color=GRN,size=54)
tx(s,7.4,4.5,5.2,2.4,['Splitting by customer ID block instead of at random gives 0.713, so the result does not hinge on one lucky split. ID order is not time, so this is not a chronological test.',
 'Dropping handset, tenure and account-history fields cuts AUC to 0.621. Those fields do the work, which is why their timing must be confirmed before scoring.'],size=14,ls=1.3,sp=10)
foot(s,'Source: results.json, selection.csv, robustness-summary.csv')
# 8 subgroup
s=slide();title(s,'The queue does not pile onto one group')
pic(s,'f9.png',0.7,1.95,w=5.9)
tx(s,7.1,2.2,5.5,4.4,[[('Each dot is a customer group in the test data: income band, area or ethnicity code.',{'font':H,'size':19})],
 'Share of each group landing in the top-10% queue runs from 7.0% to 12.5%, around the 10% a neutral rule would give. Within-group AUC runs from 0.65 to 0.73.',
 'Small groups swing more, so this is a screen for problems, not a clearance. Any live contact policy needs the same check on real, current data.'],size=15,ls=1.3,sp=12)
foot(s,'Source: subgroup-audit.csv, groups with at least 300 test rows')
# 9 action
s=slide();title(s,'Proposed action: a handset-and-usage retention call, tested on the top 10%')
cols=[('1','Target','Score every customer monthly. Take the top 10% by risk, and flag the ones with an old handset or falling usage.'),
('2','Offer','Match the offer to the reason. Old handset: a refresh deal. Falling usage: a plan check-in. Keep a no-offer group.'),
('3','Measure','Hold out a random group inside the queue and compare churn after the contact window. Scale only if it pays.')]
rule(s,0.7,3.05,11.9,INK,2)
for i,(k,h_,t) in enumerate(cols):
    x=0.7+i*4.1
    tx(s,x,2.3,0.8,0.7,k,size=38,font=H,color=RUST)
    tx(s,x+0.7,2.45,3.0,0.5,h_,size=22,font=H)
    tx(s,x,3.4,3.7,2.2,t,size=16,ls=1.32)
tx(s,0.7,5.75,11.9,0.9,'Risk tells us who is likely to leave. It does not tell us who a call will change, and targeting by risk alone can be ineffective [2]. That is why step 3 comes before any scale-up.',size=17,font=H,color=GRN,ls=1.25)
foot(s,'Proposal; offer types are options to test, not results. [2] Ascarza (2018)')
# 10 economics
s=slide();title(s,'A call pays off if it moves retention by only a point or two')
pic(s,'f7.png',0.7,1.9,w=5.9)
tx(s,7.1,2.1,5.5,4.7,[[('Assumed unit economics, to be replaced with the operator\u2019s own.',{'font':H,'size':19})],
 'A saved customer is worth 120 units of six-month contribution and a contact costs 2.',
 'With no incentive, a contact breaks even if it lifts retention by 1.7 points. With a 5-unit offer on every contact the bar is 5.8 points; at 15 units it is 14.2.',
 'Halve the customer value and every bar doubles. Rich offers on every contact are the first thing to avoid.'],size=15,ls=1.3,sp=10)
foot(s,'Source: business-sensitivity.csv; unit values are assumptions, not company data')
# 11 pilot
s=slide();title(s,'How the pilot would run, and how big it must be')
steps=[('Freeze','Confirm consent, feature cutoff and contact capacity.'),('Randomise','Contact or business as usual, within each risk band.'),('Read out','Compare churn, complaints and opt-outs after the window.')]
for i,(h_,t) in enumerate(steps):
    x=0.7+i*2.5
    tx(s,x,2.05,2.3,0.4,h_,size=19,font=H,color=RUST);tx(s,x,2.55,2.2,1.4,t,size=14,ls=1.3)
rule(s,0.7,4.15,7.3)
tx(s,0.7,4.35,7.2,2.4,'Sample size is the plain constraint. If the true churn among uncontacted customers is 10% and the contact cuts it to 8%, each arm needs about 3,213 customers at 80% power. These are assumed rates, not forecasts from our sample.',size=15,ls=1.32)
vrule(s,8.4,2.0,4.6)
tx(s,8.8,2.0,3.8,0.4,'Customers needed per arm',size=13,color=MUT)
rows=[('10% to 8%','3,213'),('20% to 17%','2,629'),('50% to 47%','4,356')]
for i,(a,b) in enumerate(rows):
    y=2.6+i*1.2;tx(s,8.8,y,2.0,0.4,a,size=15,color=MUT);tx(s,8.8,y+0.35,3.5,0.8,b,size=38,font=H,color=INK if i else RUST);rule(s,8.8,y+1.12,3.7)
foot(s,'Source: two-sided 5% alpha, 80% power; pilot_power assumptions in results.json')
# 12 limits
s=slide();title(s,'What these results do and do not show')
L=[('Balanced sample.','Half the file churns. The 49.6% is a study construct, so population precision and lift need the real prior; a prior-shift table is in the notebook.'),
('Feature timing.','The course defines churn as days 31 to 60 after sampling, but feature dates are not given. The data matches the Duke/Teradata churn study described by Lemmens and Croux [3]; identity of this exact file is not verified.'),
('Association, not cause.','Handset age predicts churn. Whether a refresh offer reduces it is exactly what the pilot tests.'),
('Same data throughout.','Models were chosen and checked on one dataset. The ID-block test is not chronological, and no later cohort was available.')]
for i,(h_,t) in enumerate(L):
    x=0.7+(i%2)*6.1;y=2.0+(i//2)*2.4
    tx(s,x,y,5.5,0.4,h_,size=19,font=H,color=RUST);tx(s,x,y+0.5,5.5,1.7,t,size=14.5,ls=1.3)
rule(s,0.7,4.3,11.9)
tx(s,0.7,6.45,11.9,0.4,'An earlier private analysis of the same files by teammate Harsh Tripathi points to similar signals. No numbers here come from it.',size=12.5,color=MUT)
foot(s,'Sources: course brief; [3] Lemmens and Croux (2006)')
# 13 AI
s=slide();title(s,'AI assistance and scope')
tx(s,0.7,2.0,5.6,4.5,[[('What was done',{'font':H,'size':20,'color':GRN})],'Reproducible joins and checks, three model comparisons, calibration, a top-decile queue, uncertainty ranges and a subgroup screen. Every figure comes from the notebook run on the course data.',
 [('Proposed, not run',{'font':H,'size':20,'color':RUST})],'The randomised pilot and its economics.'],size=15,ls=1.3,sp=10)
vrule(s,6.7,2.0,4.4)
tx(s,7.1,2.0,5.5,4.5,[[('AI use',{'font':H,'size':20})],'Generative AI assisted the market research, analysis code, modelling, slides and references.',
 'A shareable AI chat history is not provided with this work.',
 [('Not claimed',{'font':H,'size':20})],'Causal uplift, prospective validation, live calibration or organiser approval.'],size=15,ls=1.3,sp=10)
foot(s,'Notebook: lakshyar.ipynb; deck: lakshyar.pdf')
# 14 refs
s=slide();title(s,'References')
R=[('1','T-Mobile US, Q4 and full-year 2025 results, Exhibit 99.2 (postpaid phone churn 0.93% FY2025).','https://www.sec.gov/Archives/edgar/data/1283699/000128369926000007/tmus12312025ex992.htm'),
('2','Ascarza, E. (2018). Retention futility: targeting high-risk customers might be ineffective. Journal of Marketing Research.','https://journals.sagepub.com/doi/10.1509/jmr.16.0163'),
('3','Lemmens, A. and Croux, C. (2006). Bagging and boosting classification trees to predict churn. J. Marketing Research.','https://www.aurelielemmens.com/wp-content/uploads/2018/07/Bagging-and-boosting-classification-trees-to-predict-churn.pdf'),
('4','GCI World 2026 final assignment brief and dataset (Client.csv, Record.csv), course Drive folder.','https://drive.google.com/drive/folders/1ukp7rSVVg-S0BMNehL5PZniqr5qSyXZh')]
for i,(k,t,u) in enumerate(R):
    y=1.95+i*1.1
    tx(s,0.7,y,0.5,0.4,k,size=18,font=H,color=RUST);tx(s,1.3,y,11.2,0.4,t,size=14.5);tx(s,1.3,y+0.42,11.2,0.35,u,size=11.5,color=MUT)
foot(s,'Cited in slides: [1] slide 2, [2] slide 9, [3] slide 12')
P.save('lakshyar.pptx');print(n[0])
