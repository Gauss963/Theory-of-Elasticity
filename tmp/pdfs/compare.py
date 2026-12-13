from pathlib import Path
from bs4 import BeautifulSoup
import re,difflib,collections
base=Path('tmp/pdfs/pages')
def words(s):
 return re.findall("[a-z]{2,}",s.lower())
def text(s):
 s=re.sub(r'\\\[.*?\\\]|\\begin\{(equation|align\*?)\}.*?\\end\{\1\}|\$.*?\$'," ",s,flags=re.S)
 s=re.sub(r'\\(solution|problem)\b',r' \1 ',s)
 return words(re.sub(r'\\[a-zA-Z]+','',s))
allchap='\n'.join(Path('chapter%d.tex'%i).read_text() for i in range(1,7))
tex={int(n):v for n,v in re.findall(r'% Source PDF (\d+)\s*(.*?)(?=% Source PDF |\Z)',allchap,re.S)}
tags=set(re.findall(r'\\tag\{(\d+\.\d+[a-z]?)\}',allchap))
oddtags=[]
notes=[]
for page in range(6,188):
 d=BeautifulSoup((base/f'{page:03}.html').read_text(),'html.parser')
 s=tex[page]
 t=text(tex[page-1])[-125:]+text(s)+text(tex.get(page+1,''))[:125]
 src=[]
 for b in d.find_all("div"):
  if b['data-label'] in ('Page-Header','Page-Footer','Caption','Image','Picture'):continue
  for m in b.find_all('math'):
   if m.get('display')=='block':
    for tag in re.findall(r'\((\d+\.\d+[a-z]?)\)\s*$',m.get_text()):
     if tag not in tags: oddtags.append((page,tag))
   m.replace_with(' ')
  w=words(b.get_text())
  if len(w)<4:continue
  # independently find the longest matching sequences of words
  mat=difflib.SequenceMatcher(None,w,t,autojunk=False)
  diff=[(i,j) for op,i,j,k,l in mat.get_opcodes() if op in ('delete','replace') and j-i>=3]
  for i,j in diff:
   print(page,j-i,' '.join(w[max(i-2,0):i]),'>',' '.join(w[i:j])[:120],'<',' '.join(w[j:j+2]))
  src.extend(w)
 printflags=re.findall(r'\\fn\{[^}]*?(?:\\fn|\\tag|\\section)|\^\{\\fn|[¶†‡]|\\S\{\}(?![0-9 \\~])',s)
 if printflags:print('flags',page,printflags)
 if 'problem' in src and src.count('problem')>t.count('problem')+1:print('problems?',page)
print('tags?',oddtags)
