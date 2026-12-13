from pathlib import Path
exec(Path('tmp/pdfs/review/palette.py').read_text().split('profile=')[0])
update(1,('3.85cm','4.08cm'),(r'  \node at (-2.7,.18)',r'''  \begin{scope}[yscale=1.16]
  \node at (-2.7,.18)'''),('(.72,.569)','(.72,.5702)'),('1.055,.409','1.055,.4146'),('1.32,.514','1.32,.527'),('1.32,-.514','1.32,-.527'),(r'\end{tikzpicture}',r'''  \end{scope}
\end{tikzpicture}'''))
p=Path('figures/fig17.tex')
s=p.read_text()
s=s[:s.index(r'\coordinate (T)')]+r'''% A cubic with zero curvature at the support and horizontal tangent at B.
% The point and the direction at t=.65 follow from de Casteljau subdivision.
\coordinate (P) at (-60:.9);
\coordinate (Q) at (-60:1.8);
\coordinate (U) at ($(A)!.65!(P)$);
\coordinate (V) at ($(P)!.65!(Q)$);
\coordinate (W) at ($(Q)!.65!(B)$);
\coordinate (H) at ($(U)!.65!(V)$);
\coordinate (K) at ($(V)!.65!(W)$);
\coordinate (T) at ($(H)!.65!(K)$);
\coordinate (Y) at (210:2.21);
\coordinate (I) at (intersection of H--K and A--Y);
'''+s[s.index(r'\draw[construction]'):]
s=s.replace('(210:2.25)','(Y)')
s=s[:s.index(r'    \coordinate (J)')]+r'''    \draw[profile] (0,0) .. controls (-60:.9) and (-60:1.8) .. (2.63,-1.558846);
'''+s[s.index(r'  \end{scope}}'):]
s=s.replace('-1.56','-1.558846').replace('186.72:.72','182.78:.72')
s=s.replace(r'\coordinate (U) at ($(I)!-.46!(T)$);',r'\coordinate (E) at ($(I)!-.46!(T)$);').replace(r'\coordinate (V) at (Y);'+'\n','').replace('U--I--V','E--I--Y')
p.write_text(s)
update(24,('(-1.95,0) .. controls (-.64,.16) and (.68,.16) .. (1.95,0);','(-1.88,-.268) .. controls (-.62,-.06) and (.62,.06) .. (1.88,.268);'),('(-1.34,.733).. controls (-.51,.46) and (.65,-.25)..(1.34,-.733);','(-1.34,.733).. controls (-.51,.46) and (.51,-.46)..(1.34,-.733);'),('(1.4,0)--(2.64,0)','(1.27,-.17)--(2.64,-.37)'),('position .06','position .105'))
update(23,(r'\draw[profile] (-0.560,-0.430) -- (-0.560,-1.60);',r'''\draw[profile] (-0.560,-0.430) -- (-0.560,-1.60);
\draw[thin,Guide] (-.42,-.230)--(-.42,-.60) (-.28,-.03)--(-.28,-.4) (-.14,.17)--(-.14,-.20);'''))
update(28,('(-1.1,1.457)--(-.35,2.36)','(-.5,1.225)--(.22,2.36)'),('(-.315,-.445)','(-.322,-.418)'),('(-.9,-.45)','(-.82,0)'),('(-.9,.45)','(-.82,0)'))
update(5,('(4.3,.477)','(4.3,.476)'))
