from pathlib import Path
from bs4 import BeautifulSoup
import fitz,sys
from PIL import Image,ImageDraw,ImageOps,ImageChops
r=Path(__file__).parent
def draw(fig,n):
 fig=fig.convert("RGB")
 bounds=ImageChops.difference(fig,Image.new("RGB",fig.size,"white")).getbbox()
 fig=fig.crop(bounds)
 fig.thumbnail((600 if n in [31,29] else 420,580 if n in [1,25] else 420))
 images.append(fig)
images=[]
if sys.argv[1]=='ref':
 d=fitz.open("Theory of Elasticity note.pdf")
 for f in sorted(Path('tmp/pdfs/pages').glob('*.html')):
  for t in BeautifulSoup(f.read_text(),'html.parser').find_all('div'):
   if t['data-label'] not in ('Image','Picture','Figure','Diagram'): continue
   p=d[int(f.stem)-1]
   x,y,X,Y=map(int,t['data-bbox'].split())
   pix=p.get_pixmap(matrix=fitz.Matrix(3,3),clip=((x-12)*p.rect.width/1000,(y-5)*p.rect.height/1000,(X+12)*p.rect.width/1000,(Y+6)*p.rect.height/1000))
   draw(Image.frombytes("RGB",(pix.width,pix.height),pix.samples),len(images)+1)
else:
 for i,p in enumerate(fitz.open(r/'charts.pdf')):
  pix=p.get_pixmap(matrix=fitz.Matrix(2.5,2.5))
  draw(Image.frombytes("RGB",(pix.width,pix.height),pix.samples),i+1)
for j in range(0,34,6):
 group=images[j:j+6]
 w=max(m.width for m in group)+32
 h=max(m.height for m in group)+36
 sheet=Image.new("RGB",(3*w,2*h),(255,255,255))
 for k,m in enumerate(group):
  x,y=k%3*w,k//3*h
  sheet.paste(m,(x+(w-m.width)//2,y+(h-m.height)//2))
  ImageDraw.Draw(sheet).text((x+5,y+5),str(j+k+1),fill='#888888',size=15)
 sheet.save('tmp/pdfs/check/'+sys.argv[1]+str(j+1)+'.png')
