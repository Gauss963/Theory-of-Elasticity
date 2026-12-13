from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import tempfile,subprocess,fitz
files=[Path(f+'.tex') for f in ['main','cover','preface','notation',*[f'chapter{i}' for i in range(1,7)],'index']]+sorted(Path('figures').glob('*.tex'))
r=Path(__file__).parent
with ZipFile(r/'edition.zip','w',compression=ZIP_DEFLATED) as z:
 for f in files:z.write(f)
with tempfile.TemporaryDirectory() as t,ZipFile(r/'edition.zip') as z:
 assert not z.testzip() and len(z.namelist())==45
 z.extractall(t)
 subprocess.run(['tectonic','main.tex'],cwd=t,check=True)
 a=fitz.open('main.pdf')
 b=fitz.open(Path(t)/'main.pdf')
 assert len(a)==len(b)==188 and all(x.get_text()==y.get_text() for x,y in zip(a,b))
 assert not b[1].get_text() and not b[1].get_drawings()
 assert not any(p.get_images() for p in b)
 assert a[0].get_pixmap().samples==b[0].get_pixmap().samples
 print('Clean build, 45 TeX source files, cover identical')
(r/'edition.zip').replace('elasticity-latex.zip')
