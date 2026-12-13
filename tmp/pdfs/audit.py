from pathlib import Path
import fitz,re,collections
from bs4 import BeautifulSoup
d=fitz.open('main.pdf')
ch=[Path(f'chapter{i}.tex').read_text() for i in range(1,7)]
alltex='\n'.join(ch)
print("Pages",len(d))
print("Chapter structure",[(s.count('\\section'),s.count('\\solution'),s.count('\\problem '),s.count('\\scshape Problem}')) for s in ch])
toc=d.get_toc()
assert [s for l,s,p in toc if l==2]==re.findall(r'\\section(?:\[.*?\])?\{(.*?)\}',alltex)
assert [s for l,s,p in toc if l==1][2:-1]==re.findall(r'\\chapter(?:\[.*?\])?\{(.*?)\}',alltex.replace(r'\protect\footnotemark',''))
assert [int(i) for i in re.findall(r'\\origpage\{(\d+)\}',alltex)]==list(range(1,185))
figs=[Path(s+'.tex') for s in re.findall(r'\\input\{(figures/[^}]+)\}',alltex)]
assert figs==sorted(Path('figures').glob('*.tex'))
assert all(f.read_text().count(r'\begin{tikzpicture}')==f.read_text().count(r'\end{tikzpicture}')==1 for f in figs)
assert not any(p.get_images() for p in d)
txt='\n'.join(p.get_text() for p in d)
assert list(map(int,re.findall(r'^Fig\. (\d+)$',txt,re.M)))==list(range(1,35))
print('Figures',len(figs))
print('Solutions in PDF',len(re.findall(r'^Solution\.',txt,re.M)))
labels=re.findall(r'\\tag\{(\d+\.\d+[a-z]?)\}',alltex)
labels=[f'1.{i}' for i in range(1,9)]+labels
frompdf=[s[1:-1] for p in d for b in p.get_text('dict')['blocks'] for l in b.get('lines',[]) if abs(l['bbox'][2]-525.69)<.1 for s in [''.join(sp['text'] for sp in l['spans'])] if re.fullmatch(r'\(\d+\.\d+[a-z]?\)',s)]
print('Equations',len(labels),len(frompdf),'missing',collections.Counter(labels)-collections.Counter(frompdf),'extra',collections.Counter(frompdf)-collections.Counter(labels))
for n in range(1,49):
 ns=[int(i.split('.')[1]) for i in labels if i.startswith(str(n)+'.') and i[-1].isdigit()]
 if ns!=list(range(1,len(ns)+1)):print("Gap",n,ns)
print('No matching equation',set(re.findall(r'\((\d+\.\d+[a-z]?)\)',alltex))-set(labels))
names=d.resolve_names()
links=[l for p in list(d)[-3:] for l in p.get_links()]
print('links',len(links))
assert [l['nameddest'] for l in links]==['original.'+s for s in re.findall(r'\\iref\{([^}]+)\}',Path("index.tex").read_text())]
assert all(l['page']==names[l['nameddest']]['page'] and l['page']>=4 for l in links)
print('Warning/overflow check',re.findall(r'^.*(?:Warning:|Overfull|Underfull|Missing character).*$',Path('main.log').read_text(),re.M))
ocr=''
for i in range(6,188):
 soup=BeautifulSoup(Path('tmp/pdfs/pages/%03d.html'%i).read_text(),'html.parser')
 ocr+='\n'+'\n'.join(a.get_text().strip() for a in soup.find_all('div'))
print('OCR problem count',len(re.findall(r'^PROBLEM\b',ocr,re.M)),len(re.findall(r'^SOLUTION\b',ocr,re.M)))
print('OCR only eqs',set(re.findall(r'\((\d+\.\d+[a-z]?)\)',ocr))-set(labels))
print('TeX only eqs',set(labels)-set(re.findall(r'\((\d+\.\d+[a-z]?)\)',ocr)))
