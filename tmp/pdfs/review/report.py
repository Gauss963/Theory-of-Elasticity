from fonts import *
for f in files:
 for m in math.finditer(f.read_text()):
  s=m.group()
  for t in re.finditer(r'd(?![A-Za-z])',hide(s)):
   i=t.start()
   if re.match(r'd\\(phi|theta|chi|delta|alpha|beta|psi|tau|xi|sigma|Omega|omega|gamma|rho|mu|zeta|mathbf|vect|mathcal|bm|Phi|eta|varphi|lambda|epsilon|vartheta|pi|Sigma|Gamma|Delta)\b',s[i:]):continue
   print(f.name[7],f.read_text()[:m.start()+i].count('\n')+1,s[max(i-12,0):i+16].replace('\n',' '))
