from pathlib import Path
import json,datetime
from pptx import Presentation
from pptx.util import Inches,Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN,MSO_ANCHOR
from pptx.enum.chart import XL_CHART_TYPE,XL_LEGEND_POSITION,XL_LABEL_POSITION,XL_TICK_LABEL_POSITION
from pptx.chart.data import CategoryChartData
P=Path(__file__).resolve().parent;R=json.loads((P/'results/results.json').read_text())
prs=Presentation();prs.slide_width=Inches(13.333);prs.slide_height=Inches(7.5)
INK='251F21';MUT='585254';TEAL='478575';SAND='F4EFEC';RULE='EAE9EA';ORANGE='C47C4E'
refs={
'D':'Official course telecom dataset and assignment README, accessed 18 Nov 2026. https://drive.google.com/drive/folders/1ukp7rSVVg-S0BMNehL5PZniqr5qSyXZh',
'V':'Verizon 2025 Form 10-K, Competition and Related Trends. https://www.verizon.com/about/sites/default/files/2025-Annual-Report-on-Form-10k.pdf',
'A':'Eva Ascarza (2018), Retention Futility. Journal of Marketing Research. https://www.hbs.edu/faculty/Pages/item.aspx?num=54936',
'S1':'scikit-learn, Common pitfalls and recommended practices. https://scikit-learn.org/stable/common_pitfalls.html',
'S2':'scikit-learn, Probability calibration. https://scikit-learn.org/stable/modules/calibration.html',
'S3':'scikit-learn, Metrics and scoring. https://scikit-learn.org/stable/modules/model_evaluation.html',
'L':'LightGBM, Parameters. https://lightgbm.readthedocs.io/en/stable/Parameters.html'}
refs['D'] += '\nOfficial course dataset overview: https://docs.google.com/document/d/12Zqlb-YgzYhT_uY6-XMAv4wYU2tVZ4J_/edit?usp=drivesdk&ouid=110547458660387992202&rtpof=true&sd=true&authuser=lakshyarathi23%40gmail.com'
def rect(s,x,y,w,h,c):
 z=s.shapes.add_shape(1, Inches(x), Inches(y), Inches(w), Inches(h));z.fill.solid();z.fill.fore_color.rgb=RGBColor.from_string(c);z.line.fill.background();return z

def text(s,x,y,w,h,t,size=20,color=INK,bold=False,font='Aptos',align=None):
 z=s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h));tf=z.text_frame;tf.word_wrap=True
 for i,line in enumerate(t.split('\n')):
  p=tf.paragraphs[0] if i==0 else tf.add_paragraph();p.text=line;p.font.name=font;p.font.size=Pt(size);p.font.bold=bold;p.font.color.rgb=RGBColor.from_string(color);p.space_after=Pt(9)
  if align is not None:p.alignment=align
 return z

def slide(title,kicker='GCI FINAL ASSIGNMENT',sources='D',note=''):
 s=prs.slides.add_slide(prs.slide_layouts[6]);s.background.fill.solid();s.background.fill.fore_color.rgb=RGBColor.from_string('FFFFFF')
 text(s,.6,.25,11,.25,kicker,11,MUT,True);text(s,.6,.73,12.05,.85,title,31,INK,False,'Georgia')
 rect(s,.6,6.93,12.1,.012,RULE);text(s,.6,7.05,11.7,.22,'AI-assisted analytical draft | 18 Nov 2026 | Sources: '+sources+' | Review and adapt before submission',10,MUT);text(s,12.2,7.03,.5,.25,str(len(prs.slides)),11,MUT)
 s.notes_slide.notes_text_frame.text='\n'.join(refs[k] for k in sources.split(',') if k in refs)+'\n'+note
 return s

def bullets(s,x,y,w,items,size=20):return text(s,x,y,w,4.6,'\n'.join('• '+a for a in items),size)
def chart(s,cats,series,x,y,w,h,kind=XL_CHART_TYPE.COLUMN_CLUSTERED,fmt='0.0%'):
 data=CategoryChartData();data.categories=cats
 for name,vals in series:data.add_series(name,vals)
 c=s.shapes.add_chart(kind,Inches(x),Inches(y),Inches(w),Inches(h),data).chart;c.has_legend=len(series)>1
 if c.has_legend:c.legend.position=XL_LEGEND_POSITION.BOTTOM;c.legend.font.size=Pt(12)
 c.category_axis.tick_labels.font.size=Pt(13);c.value_axis.tick_labels.font.size=Pt(12);c.value_axis.tick_labels.number_format=fmt
 if min(v for _,vals in series for v in vals)>=0:c.value_axis.minimum_scale=0
 c.category_axis.tick_label_position=XL_TICK_LABEL_POSITION.LOW
 for i,se in enumerate(c.series):
  se.format.fill.solid();se.format.fill.fore_color.rgb=RGBColor.from_string([TEAL,ORANGE,'617D99'][i%3]);se.format.line.fill.background()
 c.plots[0].has_data_labels=True;c.plots[0].data_labels.font.size=Pt(13);c.plots[0].data_labels.number_format=fmt
 return c

s=slide('A retention queue should earn its right to scale',sources='D,A')
text(s,.7,1.95,7.1,1.6,'Score risk. Test help.\nScale only incremental value.',37,INK,False,'Georgia')
text(s,.7,4.02,6.8,1.65,'A capacity-aware telecom retention pilot built from 100,000 customer snapshots, with an executed model and an explicit causal-evidence gap.',22)
rect(s,8.4,1.9,4.2,4.35,SAND);text(s,8.75,2.25,3.5,.7,'1.57×',47,TEAL,True);text(s,8.75,3.15,3.45,1.2,'Observed churn concentration in the model\'s top 10% queue.',22);text(s,8.75,4.9,3.45,.95,'Internal sample result.\nNot retention uplift or live risk.',16,MUT)

s=slide('Compete on useful contact, not blanket discounts',sources='V,A,D')
bullets(s,.7,1.9,6.1,['Market context: Verizon describes intense competition across price, customer service and network quality.','Research warning: highest churn risk does not necessarily identify customers most responsive to retention.','Client-specific PoC: use the snapshot to create an operational triage candidate, then test whether contact helps.'],22)
rect(s,7.25,1.95,5.25,4.65,SAND);text(s,7.6,2.25,4.55,.6,'What we will not assume',25,bold=True);bullets(s,7.6,3.1,4.5,['The anonymous client is Verizon.','Modern market rates describe this historical course snapshot.','AUC or high-risk precision proves campaign ROI.'],21)

s=slide('The snapshot is useful, but not a deployment contract',sources='D')
for x,big,label in [(.7,'100,000','customers; one-to-one join'),(4.9,'49.56%','observed churn share'),(9.1,'100','joined columns incl. ID/target')]:
 text(s,x,1.85,3.5,.75,big,37,TEAL,True);text(s,x,2.75,3.5,.9,label,19)
bullets(s,.8,4.0,11.6,['Client.csv + Record.csv: unique IDs, identical ID sets, no duplicate full rows without ID.','342,969 missing cells. Imputation and category dictionaries fit on training rows only.','Dictionary: churn 31-60 days after observation. Row dates and sampling design absent.'],21)

s=slide('Equipment age is a signal, not a discount prescription',sources='D')
chart(s,['0-90','91-180','181-300','301-600','601+'],[('Snapshot churn share',[.399016,.438192,.375304,.563415,.562959])],.7,1.9,7.35,3.85)
text(s,1.1,5.85,6.4,.45,'Equipment age bins / days; raw unadjusted associations',14,MUT)
bullets(s,8.55,2.02,3.95,['Earlier deep EDA weakened the apparent 300-day cliff after tenure adjustment.','Do not infer handset replacement prevents churn.','Use observed signals to form hypotheses and stratify a test.'],21)

s=slide('Separate fitting, selection, calibration and evaluation',sources='D,S1,S2')
for x,num,cap in [(.7,'60,000','Fit transforms + models'),(3.9,'10,000','Select one model'),(7.1,'10,000','Fit sigmoid calibration'),(10.3,'20,000','Evaluate model fitting holdout')]:
 rect(s,x,2.05,2.35,2.35,SAND);text(s,x+.17,2.35,2.05,.55,num,29,TEAL,True);text(s,x+.17,3.15,2.0,1.0,cap,18)
text(s,.8,4.85,11.8,1.25,'Important: earlier EDA used the whole snapshot. This holdout is isolated from this run\'s model fitting, not pristine at the project level. Scores are exploratory internal validation; a prospective cohort is still required.',21)

s=slide('A small tree model beats the linear baseline',sources='D,S3,L')
chart(s,['Logistic','LGBM 7 leaves','LGBM 15 leaves'],[('Selection ROC-AUC',[.6229489,.6734322,.6824507])],.7,1.9,7.3,3.9,fmt='0.000')
text(s,8.55,2.1,3.7,.7,'0.6871',40,TEAL,True);text(s,8.55,3.03,3.7,1.7,'Selected LightGBM model\n20,000-row test ROC-AUC\n95% bootstrap: 0.6795-0.6940',20)
text(s,.8,6.05,11.7,.55,'Fixed 250 trees, 15 leaves, learning rate 0.04; selection only on the 10k selection split. Logistic test AUC: 0.6205.',16,MUT)

s=slide('At 10% capacity, capture 15.7% of observed churners',sources='D,S3')
chart(s,['Random queue\n(expected)','Model queue\n(observed)'],[('Churners in 2,000 contacts',[991.3,1556])],.8,1.95,6.7,3.9,fmt='0')
rect(s,8.0,1.95,4.5,4.4,SAND);text(s,8.35,2.3,3.8,.65,'564.7 more',32,TEAL,True);text(s,8.35,3.12,3.8,1.08,'Observed churn labels in the queue than random selection in this sample.',20);text(s,8.35,4.75,3.8,1.25,'Not saved customers. Risk ranking is not offer response.',19,bold=True)

s=slide('A good sample ranking is not a live probability',sources='D,S2')
text(s,.85,1.95,3.8,.65,'0.2229',39,TEAL,True);text(s,.85,2.8,3.75,1.2,'Calibrated Brier score\n(vs. 0.2233 before calibration)',21)
bullets(s,5.35,1.95,6.8,['Sigmoid calibration uses a separate 10,000 rows. No test calibration fitting.','49.56% observed churn cannot be assumed to be the operator\'s live prevalence.','Unknown sampling and unverified row timing prevent a valid live probability or lifetime-value estimate.','Prior-shift scenarios are included in the notebook, not presented as observed risk.'],21)
text(s,.85,5.75,3.8,.65,'Lower Brier is better; constant baseline is about 0.25.',16,MUT)

s=slide('Predictive signals guide diagnosis, not causal fixes',sources='D')
chart(s,['Tenure','Equipment age','Usage change','Monthly usage','Monthly charge'],[('Test AUC drop after permutation',[.042172,.039004,.028811,.023518,.012436])],.7,2.0,7.4,3.85,kind=XL_CHART_TYPE.BAR_CLUSTERED,fmt='0.000')
bullets(s,8.55,2.05,3.9,['Demographic, credit, household-wealth and geographic fields excluded from scoring.','Other fields can still proxy protected traits.','Correlated signals and uncertain timing limit interpretation.'],21)

s=slide('The pilot must beat an explicit break-even hurdle',sources='D,A',note='Scenario assumptions, not empirical ROI: per 1000 contacts, 120 currency-units six-month contribution, 2 contact cost, all contacted customers incur any incentive. 3 percentage-point incremental retention yields 30 incremental saves.')
chart(s,['Service review\nNo incentive','Service review\n5-unit incentive'],[('Net units / 1,000 contacts',[1600,-3400])],.7,1.95,7.0,3.9,fmt='#,##0;(#,##0)')
text(s,8.35,1.95,4.1,.75,'Illustrative only',25,bold=True);bullets(s,8.35,2.85,4.05,['120-unit six-month contribution per incremental save.','2 units per contact; 3pp absolute retention improvement assumed.','Break-even: 1.67pp with no incentive; 5.83pp with 5 units per contact.'],20)
text(s,.8,6.13,11.8,.35,'Scenario units are not verified dollars. The data establish no causal improvement, customer margin or real campaign return.',15,MUT)

s=slide('Randomize within risk bands before scaling offers',sources='A,D')
for x,title,body in [(.7,'Freeze eligibility','Verify consent, feature cutoff, label horizon and contact capacity.'),(4.75,'Randomize contact','High / middle / low risk strata; contact vs business-as-usual in each.'),(8.8,'Measure value','Measure ITT value; retention, complaints and opt-outs.')]:
 rect(s,x,2.05,3.8,3.25,SAND);text(s,x+.25,2.4,3.3,.9,title,26,bold=True);text(s,x+.25,3.55,3.25,1.45,body,21)
text(s,.8,5.7,11.6,.82,'Illustration: detect 10% → 8% churn at 80% power, two-sided 5% alpha: approximately 3,213 per arm before attrition or subgroup sizing. These are assumed rates, not snapshot forecasts.',18)

s=slide('Protect customers and test transport, not just fit',sources='D,S1')
bullets(s,.8,1.9,5.6,['ID-block stress AUC: 0.7125; it is not time validation. Test churn share shifts to 41.61%.','Sensitive fields are reserved for auditing, not offer scoring.','Observed queue rates vary by subgroup. No parity or causal-fairness guarantee is claimed.'],21)
rect(s,7.1,1.95,5.35,4.6,SAND);text(s,7.45,2.3,4.65,.9,'Stop / repair conditions',26,bold=True);bullets(s,7.45,3.2,4.65,['Feature timestamps or consent cannot be verified.','Contact harm, opt-outs or access gaps breach agreed limits.','Prospective lift or net contribution fails the decision gate.'],20)

s=slide('Start with a measured service pilot, not a promise',sources='D,A')
for y,n,title,body in [(1.9,'01','Validate the data contract','Confirm target window, sampling, feature availability, margins and permissions.'),(3.4,'02','Run one pre-specified experiment','Use holdouts and risk strata; do not treat churn risk as treatment response.'),(4.9,'03','Scale only earned value','Require positive incremental contribution with uncertainty and guardrails; learn uplift after randomized evidence.')]:
 text(s,.8,y,.75,.6,n,28,TEAL,True);text(s,1.8,y,10.5,.5,title,24,bold=True);text(s,1.8,y+.62,10.3,.65,body,20)

s=slide('What this PoC does, and what review must still settle',sources='D')
bullets(s,.8,1.95,5.65,['Done: reproducible joins, focused EDA, three model comparisons, calibration, capacity metrics, uncertainty and sensitivity.','Done: concrete randomized pilot and conditional business economics.','Not done: causal uplift, prospective validation, live probability calibration or organizer approval.'],21)
rect(s,7.1,1.95,5.35,4.65,SAND);text(s,7.45,2.3,4.6,.6,'Student review before submission',23,bold=True);bullets(s,7.45,3.1,4.6,['Explain and adapt the narrative and model choices in your own words.','Resolve a compliant AI reference and personally answer the understanding survey.','Original 100-hour / 1000-inference depth request is not fulfilled by this project draft.'],19)

s=slide('References and provenance',sources='D,V,A,S1,S2,S3,L')
items=[('D','Course dataset + README','drive.google.com/drive/folders/1ukp7rSVVg-S0BMNehL5PZniqr5qSyXZh'),('V','Verizon 2025 annual report, competition context','verizon.com/about/sites/default/files/2025-Annual-Report-on-Form-10k.pdf'),('A','Ascarza (2018), Retention Futility','hbs.edu/faculty/Pages/item.aspx?num=54936'),('S1','scikit-learn: leakage and pipelines','scikit-learn.org/stable/common_pitfalls.html'),('S2','scikit-learn: probability calibration','scikit-learn.org/stable/modules/calibration.html'),('S3','scikit-learn: metrics and scoring','scikit-learn.org/stable/modules/model_evaluation.html'),('L','LightGBM: parameter reference','lightgbm.readthedocs.io/en/stable/Parameters.html')]
for i,(key,label,url) in enumerate(items):
 y=1.78+i*.62;text(s,.8,y,.45,.3,key,12,TEAL,True);text(s,1.4,y,10.8,.28,label,15,bold=True);text(s,1.4,y+.29,10.8,.26,url,11,MUT)
text(s,.8,6.35,11.6,.3,'All data/model numbers are own computations on the course snapshot. Exact URLs and AI-reference gap are in references.txt.',13,MUT)
assert len(prs.slides)==15
prs.save(P/'slides/lakshyar-draft.pptx')
(P/'slides/source-notes.txt').write_text('\n\n'.join(refs.values())+'\nAccessed 18 November 2026. Market claims are not treated as dataset provenance. Course project, not brand-specific. Default editorial design, no client logo invented. Native editable charts and text throughout; original matplotlib charts remain separately in figures/.')
(P/'slides/slide-plan.txt').write_text('Create mode. Audience: anonymous telecom client executives. Purpose: approve a bounded randomized PoC, not a full rollout. Fifteen slides including references. Editable native PowerPoint text, shapes and charts. Georgia titles / Aptos body. White, warm sand and dark ink with teal evidence marks. No sourced brand template needed for one-off course assignment. DRAFT until student review and adaptation.')
print('Saved 15 slides')
