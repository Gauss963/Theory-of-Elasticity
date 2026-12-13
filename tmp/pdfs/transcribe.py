from bs4 import BeautifulSoup, NavigableString
from pathlib import Path
import re,sys
root=Path('tmp/pdfs')
first,last=map(int,sys.argv[1:3])
def tex(s):
    for c,t in [('§',r'\S{}'),('–','--'),('—','---'),('…',r'\dots{}'),('“',chr(96)*2),('”',"''"),('’',"'"),('&',r'\&'),('%',r'\%'),('#',r'\#'),('ﬁ','fi'),('ﬂ','fl')]:
        s=s.replace(c,t)
    return re.sub(r'\b(i\.e\.|e\.g\.|cf\.|Fig\.) ',r'\1~',s)
def equation(s):
    s=s.strip().replace('−','-').replace('′',"'").replace('∂',r'\partial ').replace('⋅',r'\cdot ')
    s=s.replace(r'\mathbf{grad}',r'\grad ').replace(r'\mathbf{curl}',r'\curl ').replace(r'\operatorname{div}',r'\divg ')
    s=re.sub(r'\\(?:frac|dfrac)\{\\partial\^2\s*(\\[a-zA-Z]+|[a-zA-Z])\}\{\\partial\s*([a-z])\^2\}',r'\\pdd{\1}{\2}',s)
    s=re.sub(r'\\frac\{\\partial\^2\s*(\\[a-zA-Z]+|[a-zA-Z])\}\{\\partial\s*([a-z])\s*\\partial\s*([a-z])\}',r'\\pdm{\1}{\2}{\3}',s)
    s=re.sub(r'\\frac\{\\partial\s*([^{}]*)\}\{\\partial\s*([a-z])\}',r'\\pd{\1}{\2}',s)
    return s
def span(t):
    if isinstance(t,NavigableString):return tex(str(t))
    if t.name=='math':
        e=equation(t.get_text())
        if e in [r'\dagger',r'\ddagger']:return '†' if e==r'\dagger' else '‡'
        if t.get('display')=='block':
            e=re.sub(r'\s*(?:\\[q]+uad\s*)?\((\d+(?:\.\d+)?[a-z]?)\)\s*$',r'\\tag{\1}',e)
            e=e.replace(r'\\ ',r'\\'+'\n')
            return r'\['+e+r'\]'
        return '$'+e+'$'
    s=''.join(span(a) for a in t.children)
    if t.name in ('i','em'):return r'\emph{'+s+'}'
    if t.name in ('sup','sub'):return '$'+('^' if t.name=='sup' else '_')+'{'+s+'}$'
    return s
def page(i):
    raw=(root/'pages'/f'{i:03}.html').read_text()
    if not raw.rstrip().endswith('</div>'):print(i,'truncated:',raw[-40:])
    d=BeautifulSoup(raw,'html.parser')
    body=[]
    notes={}
    for b in d.find_all('div'):
        label=b.get('data-label')
        s=span(b).strip()
        if label in ['Page-Header','Page-Footer','Image','Picture','Figure','Diagram']:continue
        if label=='Caption':
            match=re.search(r'(\d+)',s)
            if not match:print(i,'Caption?',s); continue
            n=int(match[1])
            s=r'\begin{figure}[htbp]'+'\n'+r'  \centering\input{figures/fig%02d}'%n+'\n'+r'  \caption{}\label{fig:%d}'%n+'\n'+r'\end{figure}'
        elif label=='Footnote':
            for part in re.split('(?=[†‡])',s):
                if part.strip():
                    key=part[0] if part[0] in '†‡' else next(reversed(notes),'†')
                    notes[key]=(notes.get(key,'')+' '+part.lstrip('†‡ ')).strip()
            continue
        elif label=='Section-Header' or re.match(r'^\\S\{\}\s*\d+\.',s):
            if s.startswith('CHAPTER '):continue
            if s=='PROBLEMS':s=r'\problems'
            elif s=='PROBLEM':s=r'\par\medskip\centerline{\scshape Problem}\par\nobreak\smallskip'
            elif s.startswith(r'\S{}'):s=r'\section{'+re.sub(r'^\\S\{\}\s*\d+\.?\s*','',s)+'}'
            else:s=r'\chapter{'+s.title().replace(' Of ',' of ').replace(' And ',' and ').replace(' In ',' in ')+'}'
        elif label not in ['Equation-Block','Text']:print(i,label,s[:65])
        s=re.sub(r'^(?:\\emph\{)?PROBLEM\s+\d+[\.:]\}?\s*',r'\\problem ',s,flags=re.I)
        s=re.sub(r'^(?:\\emph\{)?SOLUTION[\.:]\}?\s*',r'\\solution ',s,flags=re.I)
        s=re.sub(r'^ANSWER\.\s*',r'\\problemtitle{Answer.} ',s,flags=re.I)
        if s:body.append(s)
    out=''
    for s in body:
        if out and not (s.startswith(r'\[') or out.endswith(r'\]') or s.startswith(r'\end{')):out+='\n'
        out+='\n'+s
    for k,v in notes.items():
        if k in out:out=out.replace(k,r'\fn{'+v+'}',1)
        else:print(i,'unplaced note',v[:35]);out+=r'\fn{'+v+'}'
    if '†' in out or '‡' in out:print(i,'missing note')
    return out.strip()
out=''
for i in range(first,last+1):
    body=page(i)
    if out and (body[0].isupper() or body.startswith((r'\section',r'\problem',r'\solution'))) and out.endswith(('.',r'.\]','}')):out+='\n'
    out+='\n% Source PDF '+str(i)+'\n'+body+'\n'
(root/f'{first}.tex').write_text(out.strip()+'\n')
