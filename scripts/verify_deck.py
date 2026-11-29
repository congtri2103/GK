#!/usr/bin/env python3
"""Validate the active short deck, excluding diagrams/tables/code from prose counts."""
from pathlib import Path
import re,json
ROOT=Path(__file__).resolve().parents[1]
DECK=ROOT/'Slide_Apache_Spark_Beamer_Overleaf'
def uncomment(s):return re.sub(r'(?m)(?<!\\)%[^\n]*','',s)
def expand(p):
 s=uncomment(p.read_text())
 return re.sub(r'\\input\{([^}]+)\}',lambda m:expand(DECK/m[1]) if m[1].startswith('sections/') else '',s)
def without_arg(s,cmd):
 pattern=re.compile(r'\\'+cmd+r'\s*\{')
 while m:=pattern.search(s):
  k=m.end();depth=1
  while k<len(s) and depth:
   if s[k]=='{' and (k==0 or s[k-1]!='\\'):depth+=1
   if s[k]=='}' and (k==0 or s[k-1]!='\\'):depth-=1
   k+=1
  s=s[:m.start()]+' '+s[k:]
 return s
def words(s):
 s=uncomment(s)
 for env in ['tikzpicture','tabularx','tabular','codebox']:
  s=re.sub(r'\\begin\{'+env+r'\}.*?\\end\{'+env+r'\}',' ',s,flags=re.S)
 s=without_arg(s,'InlineCode')
 s=re.sub(r'\$[^$]*\$|\\\[.*?\\\]',' ',s,flags=re.S)
 s=re.sub(r'\\(?:begin|end)\{[^}]+\}(?:\[[^]]*\])?',' ',s)
 s=re.sub(r'\\(?:fontsize)\{[^}]*\}\{[^}]*\}',' ',s)
 for cmd in ['column','vspace','hspace','includegraphics','usebeamerfont','usebeamercolor','SetSource']:s=without_arg(s,cmd)
 s=re.sub(r'\\[A-Za-z@]+(?:\[[^]]*\])?',' ',s)
 s=re.sub(r'[{}&~\\]',' ',s)
 return re.findall(r'[^\W_]+(?:[.,:/–-][^\W_]+)*',s,re.U)
s=expand(DECK/'main.tex');frames=list(re.finditer(r'\\begin\{frame\}(?:\[[^]]*\])?(.*?)\\end\{frame\}',s,re.S));issues=[];report=[]
assert 29<=len(frames)<=32,len(frames)
assert len(frames)==32,len(frames)
ban=['Là gì?','Trong pipeline','Thao tác demo','Hướng nhóm','Giải pháp của nhóm','Đáp án độc lập','nghiệm thu','bàn giao','Đối chiếu gốc','Liên hệ:','2A','2B','PipelineBar','PartMap','PipelineLink','Cần nhớ:']
for t in ban:
 if t.casefold() in s.casefold():issues.append('Forbidden active content: '+t)
assert '\\includegraphics' not in s,'Screenshot active'
assert len(re.findall(r'\\section\{',s))==5,'Five sections required'
assert '\\SparkTakeaway{' not in s and '\\vfill' not in s,'Standalone closing text remains'
assert s.count('\\SparkLayout')==12,'One common layout on slides 7–18'
for i,m in enumerate(frames,1):
 b=m[1];title=re.match(r'\{([^}]+)\}',b);title=title[1] if title else 'Bìa'
 count=len(words(b));report.append({'page':i,'title':title,'words':count})
 # Slides 30–31 follow the user's supplied full-text reference images.
 limit=130 if i in (30,31) else 60
 if count>limit:issues.append(f'Slide {i}: {count} prose words (limit {limit})')
 for itemlist in re.findall(r'\\begin\{(?:itemize|enumerate)\}(.*?)\\end\{(?:itemize|enumerate)\}',b,re.S):
  items=re.split(r'\\item\b',itemlist)[1:]
  if len(items)>4:issues.append(f'Slide {i}: more than four bullets')
  for item in items:
   n=len(words(item))
   bullet_limit=24 if i==31 else 14
   if n>bullet_limit:issues.append(f'Slide {i}: bullet has {n} words')
 if 7<=i<=18:
  left=b.split('\\column{')[1].split('\\column{')[0]
  types=[env for env in ['tikzpicture','tabularx','codebox'] if '\\begin{'+env+'}' in left]
  assert len(types)==1,(i,types)
  assert len(re.findall(r'\\item',b))<=3,(i,'Spark bullets')
  for c in re.findall(r'\\begin\{codebox\}(.*?)\\end\{codebox\}',b,re.S):
   assert len(c.strip().splitlines())<=4,(i,'too many code lines')
 if i>1:
  assert not any(n in b for n in ['Phạm Nhật Quang','Trần Xuân Vũ','Nguyễn Ngọc Tuấn','Nguyễn Công Trí','Nguyễn Minh Thao'])
assert (DECK/'main.v35.tex').read_bytes()==(ROOT/'archive/v35-20261128/main.tex').read_bytes(),'v35 backup changed'
cover=lambda t:re.search(r'\\begin\{frame\}\[plain,t\].*?\\end\{frame\}',t,re.S)[0]
assert cover((DECK/'sections/00_mo_dau.tex').read_text())==cover((ROOT/'archive/v35-20261128/sections/00_mo_dau.tex').read_text()).replace('23001957','23001958'),'Cover changed beyond approved student ID correction'
for x in (DECK/'figures').glob('*.jpg'):
 assert x.read_bytes()==(ROOT/'archive/v35-20261128/figures'/x.name).read_bytes()
assert 'TODO-DEMO' in (DECK/'sections/demo_frames.tex').read_text()
assert 'Northwind' not in (DECK/'sections/application_frames.tex').read_text()
ROOT.joinpath('tmp/word-counts.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
for row in report:print(f"{row['page']:2} | {row['words']:2} | {row['title']}")
print('FAILURES',issues)
raise SystemExit(bool(issues))
