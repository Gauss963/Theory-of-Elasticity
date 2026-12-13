from pathlib import Path
exec(Path('tmp/pdfs/review/palette.py').read_text().split('profile=')[0])
update(1,('(.72,.563)','(.72,.569)'),('1.055,.418','1.055,.409'),('(1.32,.52)','(1.32,.514)'),('(1.32,-.52)','(1.32,-.514)'))
update(6,('2.35','2.74'))
update(7,('[decorate','[profile,decorate'))
update(8,('77.52:1.21','77.52:1.43'),('-70.1:.97','-70.1:1.05'))
update(17,(r'\draw[angle arc] (I) ++(210:.36) arc(210:333.66:.36);',r'''\draw[semithick,dashed,FieldTeal] (I)--($(I)!-.46!(T)$);
\pic[draw,angle arc,angle radius=4mm] {angle=T--I--A};'''),(r'\node[AngleInk] at ($(I)+(271:.64)$)',r'\node[AngleInk] at ($(I)+(181.8:.69)$)'),('210:.67','210:1.12'),('(210:1.82)','(210:2.25)'),(r'\pic[draw,angle arc,angle radius=4mm] {angle=T--I--A};',r'''\coordinate (U) at ($(I)!-.46!(T)$);
\coordinate (V) at (210:2.25);
\pic[draw,angle arc,angle radius=4mm] {angle=U--I--V};'''),('181.8:.69','186.72:.72'))
update(23,('1.360,-0.949','1.360,-1.004'),('1.500,-0.749','1.500,-0.789'),('1.640,-0.549','1.640,-0.581'),('1.780,-0.349','1.780,-0.378'),('(-0.560,-1.429)','(-0.560,-1.60)'),('(-0.220,-1.509)','(-0.220,-1.65)'),('(0.120,-1.589)','(0.120,-1.72)'),('(0.460,-1.669)','(0.460,-1.79)'))
update(24,(r'(-1.95,0) .. controls (-.65,.39) and (.65,.39) .. (1.95,0);',r'(-1.95,0) .. controls (-.64,.16) and (.68,.16) .. (1.95,0);'),('(-1.34,.733).. controls (-.51,.45) and (.51,-.45)..(1.34,-.733);','(-1.34,.733).. controls (-.51,.46) and (.65,-.25)..(1.34,-.733);'),('(-2.03,-.87)','(-2.08,-.87)'),('(-.73,-.9366)','(-.73,-.93657)'),('mark=at position .1 ','mark=at position .06 '),('mark=at position .61','mark=at position .62'))
update(32,(r'''\foreach \y in {-2.64,-1.55,-.46,.63,1.72}''',r'''\ifnum\a=1
      \draw[FieldTeal,dashed,semithick] (1.37,-2.64)
        .. controls (.87,-2.64) and (.595,-2.47) .. (.4,-2.14)
        .. controls (.205,-1.81) and (.19,-1.49) .. (.155,-1.09);
    \else
      \draw[FieldTeal,dashed,semithick] (.4,-2.14)
        .. controls (.205,-1.81) and (.19,-1.49) .. (.155,-1.09);
    \fi
    \foreach \y in {-1.55,-.46,.63,1.72}'''),('AngleInk,fill=white,inner sep=1.4pt','AngleInk'),('209.71:.69','209.71:.68'))
for f in sorted(Path().glob('chapter*.tex')):
 s=f.read_text()
 s=s.replace(r'\pi i/3',r'\pi \ii/3').replace(r'\e^{2i(',r'\e^{2\ii(').replace(r'\ii \kappa',r'\ii\kappa')
 s=s.replace(r'\ii k \cdot r',r'\ii\vect k \cdot \vect r')
 if f.name=='chapter2.tex':
  s=s.replace(r'\dd t/\dd l',r'\dd\vect t/\dd l').replace(r'\dd F/\dd l',r'\dd\vect F/\dd l').replace(r'\dd\vect F/\dd l = -K',r'\dd\vect F/\dd l = -\vect K')
  s=s.replace(r'$F \times \dd\vect t',r'$\vect F \times \dd\vect t').replace(r'$M = EIt \times \dd\vect t/\dd l + C\tau t$',r'$\vect M = EI\vect t \times \dd\vect t/\dd l + C\tau\vect t$')
  s=s.replace(r'$t$ may be regarded as a constant vector $t_0$',r'$\vect t$ may be regarded as a constant vector $\vect t_0$').replace('(the z-axis)','(the $z$-axis)')
  s=s.replace(r'$F + \dd F$ acts on the upper end, and $-F$',r'$\vect F + \dd\vect F$ acts on the upper end, and $-\vect F$').replace(r'differential $\dd F$',r'differential $\dd\vect F$').replace(r'$\dd F + \mathbf{K}',r'$\dd\vect F + \mathbf{K}')
  s=s.replace('where grad denotes',r'where $\grad$ denotes')
 s=s.replace(r'\, \dd',r'\,\dd')
 f.write_text(s)
