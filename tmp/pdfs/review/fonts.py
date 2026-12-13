from pathlib import Path
import re,collections
files=sorted(Path('.').glob("chapter*.tex"))+[Path('notation.tex')]
math=re.compile(r'\$[^$]*?\$|\\\[.*?\\\]|\\begin\{(equation|align\*?|gather\*?)\}.*?\\end\{\1\}',re.S)
def formulas(s):return [m.group() for m in math.finditer(s)]
hidden=r'\\[a-zA-Z]+|\\.'
def hide(s):
 return re.sub(r'\\(?:begin|end|text(?:rm)?|mathrm|operatorname|mbox)\{[^{}]*\}|'+hidden,lambda m:' '*len(m[0]),s)
if __name__=='__main__':
 allm=[t for f in files for t in formulas(f.read_text())]
 print(collections.Counter(re.findall(r'\\(?:text|operatorname|mathrm|rm|mathit)\s*\{?[a-zA-Z ]+', '\n'.join(allm))).most_common(100))
 print(collections.Counter(t.group() for s in allm for t in re.finditer(r'[a-zA-Z]*d[a-zA-Z]*',hide(s))))
 print(collections.Counter(re.findall(r'[a-zA-Z]{3,}','\n'.join(map(hide,allm)))).most_common(100))
