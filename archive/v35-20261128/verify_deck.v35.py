#!/usr/bin/env python3
"""Static checks for this Beamer deck; excludes TikZ, math and code from word counts."""
from pathlib import Path
import re, json
ROOT = Path(__file__).resolve().parents[1]
DECK = ROOT / 'Slide_Apache_Spark_Beamer_Overleaf'
def expand(path):
    s = path.read_text()
    return re.sub(r'\\input\{([^}]+)\}', lambda m: expand(DECK / m[1]) if m[1].startswith('sections/') else '', s)
def plain(s):
    s = re.sub(r'(?m)(?<!\\)%[^\n]*', '', s)
    for name in ['tikzpicture', 'codebox', 'axis']:
        s = re.sub(r'\\begin\{'+name+r'\}.*?\\end\{'+name+r'\}', '', s, flags=re.S)
    s = re.sub(r'\$[^$]*\$|\\\[.*?\\\]', '', s, flags=re.S)
    s = re.sub(r'\\(?:PipelineBar|includegraphics|vspace|column)\s*(?:\[[^]]*\])?\{[^}]*\}', '', s)
    s = re.sub(r'\\(?:begin|end)\{[^}]*\}(?:\[[^]]*\])?(?:\{[@{}A-Za-z0-9.\\ ]+\})?', '', s)
    s = re.sub(r'\\href\{[^}]*\}', '', s)
    s = re.sub(r'\\fontsize\{[^}]*\}\{[^}]*\}', '', s)
    s = re.sub(r'\\[A-Za-z@]+(?:\[[^]]*\])?', ' ', s)
    s = re.sub(r'[{}&~\\]', ' ', s)
    return re.findall(r'[^\W_]+(?:[.,:/–-][^\W_]+)*', s, flags=re.U)
s = expand(DECK/'main.tex')
frames = list(re.finditer(r'\\begin\{frame\}(?:\[[^]]*\])?(.*?)\\end\{frame\}', s, re.S))
ban=['Hướng nhóm chọn','Quy tắc nhóm xây dựng','Giải pháp của nhóm','Đáp án độc lập','Nơi lưu khác định dạng','Đạt phạm vi demo local','Thao tác demo:','hồ sơ nghiệm thu','sản phẩm bàn giao','bản/mã phiên bản băm']
fail=[]; report=[]
for i,m in enumerate(frames,1):
    body=m[1]; title=re.match(r'\{([^}]+)\}',body)
    n=len(plain(body)); report.append({'page':i,'title':title[1] if title else 'Bìa','words':n})
    if n>60: fail.append(f'page {i}: {n} words')
    for b in ban:
        if b.casefold() in body.casefold(): fail.append(f'page {i}: banned phrase {b}')
    for ls in re.findall(r'\\begin\{(?:itemize|enumerate)\}(.*?)\\end\{(?:itemize|enumerate)\}',body,re.S):
        items=re.split(r'\\item',ls)[1:]
        if len(items)>4:fail.append(f'page {i}: >4 bullets')
        # Reference entries have paragraph text; only ordinary bullets use <=12.
        if i!=34:
            for item in items:
                if len(plain(item))>12: fail.append(f'page {i}: bullet >12 words')
assert len(frames)==35, len(frames)
sections=re.findall(r'\\section\{([^}]+)\}',s)
assert len(sections)==5, sections
assert s.count('\\PipelineLink{')==11, '11 complete Spark subtopics'
for i in list(range(7,21))+list(range(21,28)):
    assert '\\PipelineBar{' in frames[i-1][1], f'progress missing page {i}'
for file in DECK.rglob('*.orig.tex'):
    rel=file.relative_to(DECK); orig=ROOT/'tmp/original/source'/str(rel).replace('.orig.tex','.tex')
    assert file.read_bytes()==orig.read_bytes(), f'backup differs {file}'
(ROOT/'tmp').mkdir(exist_ok=True)
(ROOT/'tmp/word-counts.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
for row in report: print(f"{row['page']:2} | {row['words']:2} | {row['title']}")
print('SECTIONS',sections)
print('FAILURES',fail)
raise SystemExit(bool(fail))
