from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
ocr = (root / "tmp/chapter1_ocr.tex").read_text(encoding="utf-8")
chapter = (root / "chapter1.tex").read_text(encoding="utf-8")

start = ocr.index(r"\section{§2.")
ocr = ocr[start:]

# Restore the book's section scheme; Pandoc otherwise retains the printed § marker.
ocr = re.sub(r"\\section\{§\d+\. ([^}]*)\}", r"\\section{\1}", ocr)
ocr = re.sub(r"\\label\{[^}]*\}", "", ocr)
ocr = ocr.replace(r"\section{PROBLEMS}", r"\problems")
ocr = ocr.replace(r"\section{PROBLEM}", r"\problems")

# Replace the one raster figure detected in Chapter I by the redrawn TikZ source.
ocr = re.sub(
    r"\\includegraphics(?:\[[^]]*\])?\{_page_29_Figure_14\.jpeg\}",
    "\\\\begin{figure}[htbp]\n"
    "  \\\\centering\n"
    "  \\\\input{figures/fig01_hertz_contact}\n"
    "  \\\\caption{Geometry of two elastic bodies near their point of contact.}\n"
    "  \\\\label{fig:hertz-contact}\n"
    "\\\\end{figure}",
    ocr,
)

# The source uses a few literal Greek glyphs in prose.  \ensuremath works both
# inside and outside math mode and keeps the source compatible with Tectonic.
greek = {
    "α": r"\ensuremath{\alpha}", "β": r"\ensuremath{\beta}",
    "γ": r"\ensuremath{\gamma}", "δ": r"\ensuremath{\delta}",
    "ε": r"\ensuremath{\epsilon}", "ζ": r"\ensuremath{\zeta}",
    "η": r"\ensuremath{\eta}", "θ": r"\ensuremath{\theta}",
    "κ": r"\ensuremath{\kappa}", "λ": r"\ensuremath{\lambda}",
    "μ": r"\ensuremath{\mu}", "ν": r"\ensuremath{\nu}",
    "ξ": r"\ensuremath{\xi}", "ρ": r"\ensuremath{\rho}",
    "σ": r"\ensuremath{\sigma}", "τ": r"\ensuremath{\tau}",
    "φ": r"\ensuremath{\phi}", "χ": r"\ensuremath{\chi}",
    "ψ": r"\ensuremath{\psi}", "ω": r"\ensuremath{\omega}",
    "Δ": r"\ensuremath{\Delta}", "Σ": r"\ensuremath{\Sigma}",
    "Π": r"\ensuremath{\Pi}", "Ω": r"\ensuremath{\Omega}",
}
for char, tex in greek.items():
    ocr = ocr.replace(char, tex)

# Normalize characters commonly introduced by OCR and Unicode typography.
ocr = ocr.replace("−", "-").replace("–", "--").replace("—", "---")
ocr = ocr.replace("≈", r"\ensuremath{\approx}").replace("∞", r"\ensuremath{\infty}")
ocr = ocr.replace("≤", r"\ensuremath{\leq}").replace("≥", r"\ensuremath{\geq}")
ocr = ocr.replace("×", r"\ensuremath{\times}").replace("∫", r"\ensuremath{\int}")

(root / "chapter1.tex").write_text(chapter.rstrip() + "\n\n" + ocr.strip() + "\n", encoding="utf-8")
