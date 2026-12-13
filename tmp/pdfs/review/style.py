from fonts import *
import zipfile
old=zipfile.ZipFile(Path(__file__).parent/'elasticity-latex.zip')
for f in files[:6]:
 ch=int(f.name[7])
 src=old.read(f.name).decode()
 counts=collections.Counter()
 def edit(m):
  s=m.group()
  out=[]
  for match in re.finditer('[die]',hide(s)):
   i=match.start()
   line=src[:m.start()+i].count('\n')+1
   c=s[i]
   nxt=s[i+1:]
   prev=s[:i]
   macro=''
   if c=='d':
    if prev.endswith('_') or prev.endswith(r'\rm a') or re.search(r'D_\{[23]$',prev):continue
    if ch==2 and (line in [253,293,400,401,416,418,504,633,635] and not nxt.startswith(('x','y',r'\zeta','r}')) or line==145 and nxt.startswith((' =',r' \log'))):continue
    if ch==3 and line in [200,202,203,204,207,491]:continue
    if ch==4 and (nxt.startswith('_') or line>=476 and not nxt.startswith(('x','y',r'\xi','z','V','f'))):continue
    macro=r'\dd'
   elif c=='i':
    if re.search(r'(?:[_^]|[_^]\{[A-Za-z0-9]*|[_^]\{\\[a-z]+ ?|\\(?:rm|rmfamily) )$',prev) or (s[i:i+2]=='iv' and prev.endswith('(')):continue
    if ch==1 and line not in (1134,1136,1140,1156,1226) or (ch,line) in [(2,654),(3,158),(4,98),(6,462)]:continue
    macro=r'\ii'
   elif c=='e' and nxt.startswith('^{'):
    macro=r'\e'
   if not macro:continue
   counts[c]+=1
   if c=='d' and 'int' in prev and not re.search(r'(?:\\[,;!]|\{|/|=|\+|-|\(|\\(?:i*int|oint)(?:_[a-zA-Z0-9])?)\s*$',prev) and not re.match(r'[a-zA-Z]?/',nxt):
    macro=r'\,'+macro
   out.append((i,macro+(' ' if re.match('[a-zA-Z]',nxt) else '')))
  for i,macro in reversed(out):s=s[:i]+macro+s[i+1:]
  s=s.replace(r'_{cr}',r'_{\mathrm{cr}}')
  s=re.sub(r'\{\\rm (ad|el|surf)\}',r'{\\mathrm{\1}}',s)
  s=re.sub(r'\\text\{(ad|rod|iso|mech|nem|tot|eff|max)\}',r'\\mathrm{\1}',s)
  for a,b in [('grad','grad'),('curl','curl'),('div','divg'),('re','Real')]:s=re.sub(r'\\text\{'+a+r' ?\}',lambda m:'\\'+b+' ',s)
  s=s.replace(r'\operatorname{div}',r'\divg ')
  s=s.replace(r'^{(iv)}',r'^{(\mathrm{iv})}')
  if ch==2 and 721<=src[:m.start()].count('\n')+1<=731:s=s.replace(r'\dd\phi',r'\dd\bm{\phi}')
  return s
 result=math.sub(edit,src)
 print(ch,counts)
 f.write_text(result)
