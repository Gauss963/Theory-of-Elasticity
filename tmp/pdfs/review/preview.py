from pathlib import Path
pre=Path('main.tex').read_text().split(r'\begin{document}')[0]
files=sorted(Path("figures").glob("*.tex"))
Path('tmp/pdfs/review/charts.tex').write_text(pre+'\\begin{document}\\pagestyle{empty}\\centering\n'+'\n'.join(r'\input{../../../'+str(f)+r'}\clearpage' for f in files)+'\n\\end{document}')
