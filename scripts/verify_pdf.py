#!/usr/bin/env python3
"""PDF content/geometry checks and page rendering for the current 32-slide deck."""
from pathlib import Path
from decimal import Decimal
from collections import defaultdict
import csv,re,json
import pymupdf as fitz
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1];P=R/'Slide_Apache_Spark_Beamer_Overleaf';A=R/'archive/v35-20261128';O=R/'tmp/deck-review';O.mkdir(parents=True,exist_ok=True)
D=fitz.open(P/'main.pdf');assert len(D)==32
issues=[]
for i,page in enumerate(D):
 page.get_pixmap(matrix=fitz.Matrix(2.4,2.4)).save(O/f'page-{i+1:02}.png')
 s=page.get_text()
 if i and f'{i+1}/32' not in s:issues.append(f'Footer {i+1}')
 if page.get_images():issues.append(f'Raster image in slide {i+1}')
 for link in page.get_links():
  b=link['from']
  if b.x0<-.2 or b.y0<-.2 or b.x1>page.rect.width+.2 or b.y1>page.rect.height+.2:issues.append(f'Link outside {i+1}: {b}')
 for block in page.get_text('dict')['blocks']:
  for line in block.get('lines',[]):
   for span in line['spans']:
    x0,y0,x1,y1=span['bbox'];t=span['text']
    if '\ufffd' in t:issues.append(f'Glyph {i+1}: {t}')
    if x0<-.3 or y0<-.3 or x1>page.rect.width+.3 or y1>page.rect.height+.3:issues.append(f'Outside {i+1}: {t}')
    if i and span['size']>9 and y1>page.rect.height-21:issues.append(f'Near footer {i+1}: {t}')
 if i:
  for name in ['Phạm Nhật Quang','Trần Xuân Vũ','Nguyễn Ngọc Tuấn','Nguyễn Công Trí','Nguyễn Minh Thao']:
   if name in s:issues.append(f'Presenter name in slide {i+1}')
text='\n'.join(p.get_text() for p in D)
for value in ['23001920','23001958','23001948','23001945','23001936','91','830','2.155','77','45.263,3825','39','9','1.807','1.265.793,0395','89','51.317','7.365,36','7.456,25','128']:
 # Math glyph extraction can insert spaces, so remove spaces for numeric vector checks.
 if value not in text and value not in re.sub(r'\s+','',text):issues.append('Missing value '+value)
for value in ['0,224','0,012','Trong pipeline','Là gì?','2A','2B','Liên hệ:','Đối chiếu gốc','Cần nhớ:']:
 if value in text:issues.append('Forbidden PDF '+value)
if re.search(r'(?<![\d.,])53(?![\d.,])',text):issues.append('Unverified 53 in PDF')
for file in (P/'figures').glob('*.jpg'):assert file.read_bytes()==(A/'figures'/file.name).read_bytes()
for file in (P/'data').iterdir():assert file.read_bytes()==(A/'data'/file.name).read_bytes()
old=fitz.open(A/'main.pdf')
assert '23001957' not in D[0].get_text(),'Obsolete student ID'
old_ids=old[0].search_for('23001957');new_ids=D[0].search_for('23001958')
assert len(old_ids)==len(new_ids)==1,'Student ID correction missing'
# Preserve the original cover layout and pixels except the approved ID field.
r=(old_ids[0]|new_ids[0])+(-2,-2,2,2);w,h=D[0].rect.width,D[0].rect.height
for clip in [fitz.Rect(0,0,w,r.y0),fitz.Rect(0,r.y1,w,h),fitz.Rect(0,r.y0,r.x0,r.y1),fitz.Rect(r.x1,r.y0,w,r.y1)]:
 assert D[0].get_pixmap(clip=clip).samples==old[0].get_pixmap(clip=clip).samples,'Cover changed outside the approved ID field'
monthly=list(csv.DictReader((P/'data/monthly.csv').open(encoding='utf-8-sig')))
assert sum(Decimal(x['Revenue']) for x in monthly)==Decimal('45263.3825')
assert max(monthly,key=lambda x:Decimal(x['Revenue']))['OrderMonth']=='1997-12-01'
notes=(R/'NOTES_THUYET_TRINH.md').read_text()
assert all(v in notes for v in ['10450','19/02/1997','396,8','28,32','425,12'])
assert Decimal('24.8')*20*Decimal('.8')==Decimal('396.8')
assert Decimal('5.9')*6*Decimal('.8')==Decimal('28.32')
assert Decimal('396.8')+Decimal('28.32')==Decimal('425.12')
calc=defaultdict(int)
for country,quantity,price in [('France',2,20),('France',4,10),('Germany',3,10)]:calc[country]+=quantity*price
assert dict(calc)=={'France':80,'Germany':30}
assert 1+2==3<5
for start in range(0,len(D),8):
 im=Image.new('RGB',(1600,1260),'#ddd');dr=ImageDraw.Draw(im)
 for j in range(start,min(start+8,len(D))):
  x=(j-start)%2*800;y=(j-start)//2*315;s=Image.open(O/f'page-{j+1:02}.png');s.thumbnail((790,296));im.paste(s,(x,y));dr.text((x+5,y+297),str(j+1),fill='black')
 im.save(O/f'contact-{start+1:02}.jpg')
log=(P/'build/main.log').read_text()
for marker in ['Overfull','Underfull','Missing character','LaTeX Warning:']:
 if marker in log:issues.append('Log '+marker)
report={'pages':len(D),'cover_verified':True,'corrected_student_id':'23001958','screenshots_embedded':0,'original_assets_unchanged':True,'monthly_sum':'45263.3825','toy_totals':dict(calc),'issues':issues}
(O/'checks.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps(report,ensure_ascii=False,indent=2))
raise SystemExit(bool(issues))
