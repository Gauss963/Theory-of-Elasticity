import fitz, re
from pathlib import Path
import numpy as np
from scipy.ndimage import maximum_filter
from PIL import Image,ImageFilter,ImageChops
r=Path(__file__).parent
d=fitz.open(r/'charts.pdf')
for n,p in enumerate(d,1):
 b=p.read_contents()
 def img(buf):
  d.update_stream(p.get_contents()[0],buf)
  q=p.get_pixmap(clip=(64,55,531,344),matrix=fitz.Matrix(5,5),colorspace=fitz.csGRAY)
  return Image.frombytes('L',(q.width,q.height),q.samples).point(lambda x:255 if x<215 else 0)
 drawing=img(re.sub(rb'BT .*?ET',b'',b,flags=re.S))

 labels=img(re.sub(rb' (?:(?:[fB]|\bS)\*?) ',b' n ',b))
 if not labels.getbbox():continue
 box=labels.getbbox()
 print(n,end=" ",flush=True)
 for width in (1,5,11):
  hit=ImageChops.multiply(Image.fromarray(maximum_filter(np.asarray(labels),size=width)),drawing).getbbox()
  if hit:
   print('Fig',n,'clearance <',width/10,'pt',hit)
   break
