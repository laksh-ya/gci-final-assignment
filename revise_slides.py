from pathlib import Path
from pptx import Presentation
from pptx.util import Inches,Pt
from pptx.dml.color import RGBColor
P=Path(__file__).resolve().parent;r=Presentation(P/'slides/lakshyar-draft.pptx')
INK='251F21';MUT='585254';TEAL='478575';SAND='F4EFEC'
def text(s,x,y,w,h,body,size=20,color=INK,bold=False):
 q=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h));t=q.text_frame;t.word_wrap=True
 for i,line in enumerate(body.split('\n')):
  p=t.paragraphs[0] if i==0 else t.add_paragraph();p.text=line;p.font.name='Aptos';p.font.size=Pt(size);p.font.bold=bold;p.font.color.rgb=RGBColor.from_string(color);p.space_after=Pt(9)
 return q
def rect(s,x,y,w,h):
 q=s.shapes.add_shape(1,Inches(x),Inches(y),Inches(w),Inches(h));q.fill.solid();q.fill.fore_color.rgb=RGBColor.from_string(SAND);q.line.fill.background()
def clearbody(s):
 for q in list(s.shapes):
  if q.top>=Inches(1.65) and q.top<Inches(6.9):q._element.getparent().remove(q._element)
def replace(s,old,new):
 for q in s.shapes:
  if q.has_text_frame and old in q.text:
   for p in q.text_frame.paragraphs:
    for run in p.runs:run.text=run.text.replace(old,new)
T='T-Mobile FY2025 SEC operational exhibit: https://www.sec.gov/Archives/edgar/data/1283699/000128369926000007/tmus12312025ex992.htm'
s=r.slides[1];clearbody(s);replace(s,'Sources: V,A,D','Sources: T,V,A,D')
text(s,.75,1.9,6.0,1.15,'0.86% → 0.93%',37,TEAL,True)
text(s,.75,3.0,6.0,1.22,'T-Mobile reported phone-churn KPI, full-year 2024 → 2025. Increase: 7 basis points.',21)
text(s,.75,4.53,6.0,1.63,'Verizon describes competition across price, service and network quality. Research warns that high risk need not mean high response to retention.',21)
rect(s,7.25,1.95,5.25,4.65);text(s,7.6,2.25,4.55,.6,'Use context, not false precision',23,INK,True)
text(s,7.6,3.08,4.55,2.85,'• Modern operator KPIs are not this anonymous client\'s rates.\n• Different periods and unknown sampling prevent direct comparison with 49.56% course churn.\n• Test helpful contact, not automatic discounts.',20)
s.notes_slide.notes_text_frame.text+='\n'+T+'\nThe cited table reports full-year columns, not cumulative customer-loss probabilities. Seven basis points calculated from 0.93%-0.86%. No claim that the dataset is T-Mobile or Verizon.'
s=r.slides[11];clearbody(s);replace(s,'Protect customers and test transport, not just fit','Verify feature timing before operational scoring')
text(s,.8,1.9,5.6,1.1,'0.6809 vs. 0.6205',32,TEAL,True)
text(s,.8,2.95,5.6,1.47,'Three-fold out-of-fold AUC:\nOriginal policy vs. 48-field service-only sensitivity policy.',21)
text(s,.8,4.55,5.6,1.7,'Only original 70k training + selection rows. No original test/calibration rows. Descriptive post-draft analysis, not new model selection or prospective validation.',19)
rect(s,7.1,1.95,5.35,4.6);text(s,7.45,2.3,4.65,.8,'Availability is a decision gate',25,INK,True)
text(s,7.45,3.25,4.65,2.8,'• Removing handset, tenure and account-history inputs lowers ranking quality. Not proof of leakage.\n• Verify timestamps and consent before scoring.\n• Audit access and contact harm; enforce stop limits.',20)
s.notes_slide.notes_text_frame.text+='\nOwn fixed three-fold robustness extension, seed 20261119. Original model configuration unchanged. Train-only transformations within folds. Original-policy pooled AUC 0.6809281341; restricted 0.6205160192; logistic 0.6166091941. Paired conditional bootstrap original-minus-restricted AUC difference 95% [0.0566553,0.0639906]. All scores retained. Snapshot previously exposed through EDA; not pristine validation. ID-block stress and subgroup tables remain in notebook.'
s=r.slides[13];replace(s,'Done: concrete randomized pilot and conditional business economics.','Done: cross-fold feature-policy sensitivity, randomized pilot and conditional economics.')
s=r.slides[14];clearbody(s);replace(s,'Sources: D,V,A,S1,S2,S3,L','Sources: D,T,V,A,S1,S2,S3,L')
items=[('D','Course dataset + README','drive.google.com/drive/folders/1ukp7rSVVg-S0BMNehL5PZniqr5qSyXZh'),('T','T-Mobile FY2025 operational metrics','sec.gov/Archives/edgar/data/1283699/000128369926000007/tmus12312025ex992.htm'),('V','Verizon 2025 annual report: competition','verizon.com/about/sites/default/files/2025-Annual-Report-on-Form-10k.pdf'),('A','Ascarza (2018), Retention Futility','hbs.edu/faculty/Pages/item.aspx?num=54936'),('S1','scikit-learn: leakage and pipelines','scikit-learn.org/stable/common_pitfalls.html'),('S2','scikit-learn: probability calibration','scikit-learn.org/stable/modules/calibration.html'),('S3','scikit-learn: metrics and scoring','scikit-learn.org/stable/modules/model_evaluation.html'),('L','LightGBM: parameter reference','lightgbm.readthedocs.io/en/stable/Parameters.html')]
for i,(k,label,url) in enumerate(items):
 y=1.72+i*.56;text(s,.8,y,.45,.29,k,12,TEAL,True);text(s,1.4,y,10.8,.27,label,14,INK,True);text(s,1.4,y+.26,10.8,.26,url,10,MUT)
text(s,.8,6.4,11.6,.3,'Model values are own computations. Exact source URLs and unresolved AI-reference requirement: references.txt.',12,MUT)
s.notes_slide.notes_text_frame.text+='\n'+T
assert len(r.slides)==15
s=r.slides[5];q=s.shapes[7];q.top=Inches(3.0);q.height=Inches(1.4)
for p in q.text_frame.paragraphs:
 p.space_after=Pt(7)
 for run in p.runs:run.font.size=Pt(19)
text(s,8.55,4.6,3.85,1.15,'Logistic: linear reference.\nTrees: nonlinear tabular patterns; native missing-value handling.',17)
s.notes_slide.notes_text_frame.text+='\nLogistic is the simple linear-log-odds reference. Fixed small boosted trees represent nonlinear relationships and interactions with native missing-value handling. Choose by separate selection ROC-AUC, not test score; not a deployment transport claim.'
r.save(P/'slides/lakshyar-draft-v4.pptx')
