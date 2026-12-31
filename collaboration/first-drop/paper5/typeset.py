"""Build the reading copy locally with Pandoc and cached Tectonic packages."""
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "release"


def latex(s):
    return subprocess.check_output(
        ["pandoc", "-f", "markdown", "-t", "latex", "--shift-heading-level-by=-1",
         "--wrap=none", "--syntax-highlighting=none"], text=True, input=s
    ).strip()


TEMPLATE = r"""
\documentclass[11pt,a4paper]{article}
\usepackage[margin=25mm,top=25mm,bottom=23mm,headheight=15pt,headsep=11mm,footskip=12mm]{geometry}
\usepackage{amsmath,amssymb,fontspec,unicode-math}
\setmainfont[BoldFont=lmroman10-bold.otf,ItalicFont=lmroman10-italic.otf]{lmroman10-regular.otf}
\setmathfont{latinmodern-math.otf}
\IfFontExistsTF{Helvetica Neue}{\setsansfont{Helvetica Neue}}{}
\IfFontExistsTF{Menlo}{\setmonofont[Scale=0.86]{Menlo}}{}
\usepackage{xcolor,booktabs,longtable,array,graphicx,titlesec,fancyhdr,needspace}
\definecolor{ink}{HTML}{162E40}
\definecolor{accent}{HTML}{006869}
\definecolor{rulegray}{HTML}{93AFB0}
\usepackage[colorlinks=true,urlcolor=accent,linkcolor=accent,unicode]{hyperref}
\hypersetup{pdftitle={@TITLE@},pdfauthor={James Tauber's Collatz project},pdfsubject={Finite first descent and prediction}}
\usepackage{bookmark}
\setcounter{secnumdepth}{0}
\setlength{\parindent}{0pt}
\setlength{\parskip}{3pt plus 1pt}
\setlength{\emergencystretch}{2em}
\setlength{\LTpre}{4pt}
\setlength{\LTpost}{5pt}
\renewcommand{\arraystretch}{1.06}
\renewcommand{\headrulewidth}{0.3pt}
\renewcommand{\footrulewidth}{0pt}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\sffamily\color{accent}\footnotesize\bfseries COLLATZ\quad / \quad RESEARCH NOTE 5}
\fancyhead[R]{\sffamily\color{ink}\footnotesize First-descent prediction}
\fancyfoot[L]{\sffamily\color{ink}\footnotesize 31 December 2026}
\fancyfoot[R]{\sffamily\color{accent}\small\bfseries \thepage}
\fancypagestyle{first}{\fancyhead{}\renewcommand{\headrulewidth}{0pt}}
\titleformat{\section}{\color{ink}\large\sffamily\bfseries}{}{0pt}{}
\titleformat{\subsection}{\color{accent}\normalsize\sffamily\bfseries}{}{0pt}{}
\titlespacing*{\section}{0pt}{13pt}{5pt}
\titlespacing*{\subsection}{0pt}{9pt}{3pt}
\clubpenalty=10000 \widowpenalty=10000 \displaywidowpenalty=10000
\linespread{0.986}
\raggedbottom
\begin{document}
\thispagestyle{first}
{\sffamily\footnotesize\bfseries\color{accent}COLLATZ\quad / \quad RESEARCH NOTE 5\hfill FIRST-DESCENT PREDICTION\par}
{\color{accent}\hrule height 0.8pt}
\vspace{11pt}
{\raggedright\sffamily\bfseries\color{ink}\fontsize{21}{25}\selectfont @PRINTTITLE@\par}
\vspace{3pt}
{\sffamily\small\color{accent}James Tauber's Collatz project\quad\textperiodcentered\quad Astra, Claude and Gemini\par}
\vspace{7pt}
{\small\setlength{\parskip}{3pt}\textbf{\sffamily\color{accent}Abstract}\quad @ABSTRACT@\par}
\vspace{6pt}
{\color{rulegray}\hrule height 0.4pt}
@BODY@
\clearpage
\section{References}
\fontsize{10}{12}\selectfont
\raggedright
\setlength{\parskip}{3.1pt}
\newcommand{\refnum}[1]{\hangindent=2.3em\hangafter=1\noindent\makebox[2.3em][l]{\color{accent}\bfseries #1}}
@REFS@
\end{document}
"""


def make():
    title, content = (OUT / "manuscript.md").read_text().split("\n", 1)
    title = title.removeprefix("# ")
    body, refs = content.split("## References\n")
    refs = re.sub(r"^\{\[\}(\d+)\{\]\} ", r"\\refnum{\1}", latex(refs), flags=re.M)
    body = latex(body)
    body = body.replace(r"\textbf{Contributions.}", r"\small\textbf{Contributions.}")
    for n in (2, 8, 9):
        body = body.replace(r"\section{" + str(n) + ".", r"\clearpage\section{" + str(n) + ".")
    assert body.count(r"\[") == content.count("$$") // 2
    assert body.count(r"\begin{longtable}") == 4

    tex = (TEMPLATE.replace("@TITLE@", title)
           .replace("@PRINTTITLE@", title.replace(" first-descent", r"\\first-descent").replace(" at every", r"\\at every"))
           .replace("@ABSTRACT@", latex((OUT / "abstract.md").read_text()))
           .replace("@BODY@", body).replace("@REFS@", refs))
    with tempfile.TemporaryDirectory(dir=ROOT) as folder:
        folder = Path(folder)
        (folder / "paper5.tex").write_text(tex)
        proc = subprocess.run(["tectonic", "--only-cached", "--keep-logs", "paper5.tex"],
                              cwd=folder, capture_output=True, text=True)
        if proc.returncode:
            print(proc.stderr[-1500:])
            for i, line in enumerate(tex.splitlines(), 1):
                if f":{i}:" in proc.stderr:
                    print(i, line[:200])
            proc.check_returncode()
        log = (folder / "paper5.log").read_text(errors="replace")
        for line in log.splitlines():
            if any(t in line for t in ("Overfull", "Missing character", "Warning:")):
                print(line[:200])
        (OUT / "paper5.pdf").write_bytes((folder / "paper5.pdf").read_bytes())


if __name__ == "__main__":
    make()
