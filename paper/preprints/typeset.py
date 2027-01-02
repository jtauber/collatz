"""Typeset a preprint's PDF reading copy from its exact submitted manuscript.

    python3 typeset.py paper3

reads paper3.md and the abstract in paper3-metadata.json, and writes paper3.pdf.
The PDF is a reading copy: the Markdown manuscript is the version of record.
A figure is an image alone in a paragraph, linked as supplement/<file> (PNG, JPEG or PDF); it is taken
from paper3-supplement.zip, set at the text width with the "**Figure n.**" paragraph after it as its
caption, and copied to supplement/<file> here so that the link in the Markdown also works.
Uses Pandoc and Tectonic, with Tectonic's cached packages only (no downloads).
Adapted from Astra's typesetter for Paper 5.
"""
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent

PAPERS = {
    "paper3": {"number": 3, "running": "First-drop forecasts", "status": "Accepted on rStation as paper 520, 31 December 2026",
               "kind": "RSTATION 520", "foot": "Accepted on rStation as paper 520 after its review"},
    "paper4-sharma": {"number": 4, "running": "Survivor prefixes", "status": "Version 2, accepted on rStation as paper 522, 31 December 2026",
                      "kind": "RSTATION 522 v2", "foot": "Version 2, accepted on rStation as paper 522 after its review"},
    "paper5": {"number": 5, "running": "Three-step forecasts", "status": "Accepted on rStation as paper 523, 31 December 2026",
               "kind": "RSTATION 523", "foot": "Accepted on rStation as paper 523 after its review"},
    "paper6": {"number": 6, "running": "Two-parity forecasts at ties", "status": "Accepted on rStation as paper 525, 31 December 2026",
               "kind": "RSTATION 525", "foot": "Accepted on rStation as paper 525 after its review"},
    "paper7": {"number": 7, "running": "Balanced events", "status": "Preprint, 31 December 2026"},
    "paper8": {"number": 8, "running": "Visibility of a large density", "status": "Preprint, 31 December 2026"},
    "paper9": {"number": 9, "running": "Maximum ancestor gain", "status": "Preprint, 1 January 2027"},
    "paper10": {"number": 10, "running": "Large first-exit trees", "status": "Preprint, 1 January 2027"},
    "paper11": {"number": 11, "running": "First exits with two matching clocks", "status": "Preprint, 1 January 2027"},
    "paper12": {"number": 12, "running": "Prescribed entrances", "status": "Preprint, 1 January 2027",
                # one display is 100pt too wide on A4: set its second equation on its own line (layout only)
                "tex": [("\\mathcal M_Y(A)=\\{m\\in[A,3A/2]", "\\begin{gathered}\\mathcal M_Y(A)=\\{m\\in[A,3A/2]"),
                        ("smaller value}\\},\n \\qquad N_Y(A)=|\\mathcal M_Y(A)|.", "smaller value}\\},\\\\ N_Y(A)=|\\mathcal M_Y(A)|.\\end{gathered}")]},
    "paper13": {"number": 13, "running": "Terminal heights for survivors", "status": "Preprint, 1 January 2027"},
    "paper14": {"number": 14, "running": "Locating the split", "status": "Preprint, 1 January 2027"},
    "paper15": {"number": 15, "running": "Labelled images on translated intervals", "status": "Preprint, 1 January 2027",
                "tex": [("\\setminus", "\\smallsetminus")]},  # Latin Modern Math has no glyph for unicode-math's \setminus
    "paper16": {"number": 16, "running": "The last parity at a tie", "status": "Preprint, 1 January 2027"},
    "paper17": {"number": 17, "running": "A Fourier criterion for two parity blocks", "status": "Preprint, 2 January 2027"},
    "paper18": {"number": 18, "running": "First visits from the entry site", "status": "Preprint, 2 January 2027",
                "tex": [("\\int_\\mathbb R", "\\int_{\\mathbb R}")]},  # LaTeX needs the braces that MathJax and KaTeX do not
    # revisions of accepted papers, posted while they wait for their rStation slots
    "paper2-v3": {"number": 2, "running": "Predicting parities after 426 of 512 bits", "status": "Version 3 · preprint, 2 January 2027"},
    "paper14-v2": {"number": 14, "running": "Locating the split", "status": "Version 2 · preprint, 2 January 2027",
                   # the chain of bounds in III §2a is wider than the page: set it on two aligned lines
                   "tex": [('\\rho^{-k}\\mathbb E H_{0k}\n \\le\\int_0^\\infty e^{-x}\\sum_{s\\ge-x}', '\\begin{aligned}\\rho^{-k}\\mathbb E H_{0k}\n &\\le\\int_0^\\infty e^{-x}\\sum_{s\\ge-x}'),
                           (' \\ll k^{-3/2}\\int_0^\\infty e^{-(1-\\xi)x}(1+x+L)(1+L)\\,dx .', '\\\\\n &\\ll k^{-3/2}\\int_0^\\infty e^{-(1-\\xi)x}(1+x+L)(1+L)\\,dx .\\end{aligned}')]},
    "paper8-v2": {"number": 8, "running": "Visibility of a large density", "status": "Version 2 · preprint, 2 January 2027"},
    "paper9-v2": {"number": 9, "running": "Maximum ancestor gain", "status": "Version 2 · preprint, 2 January 2027",
                  # the three-part display in the appendix is wider than the page: set it on two lines
                  "tex": [("A_m(u,z)=\\max\\big(\\{0\\}", "\\begin{gathered}A_m(u,z)=\\max\\big(\\{0\\}"),
                          ("\\qquad B_m=\\tfrac12\\int_1^{3/2}", "\\\\ B_m=\\tfrac12\\int_1^{3/2}"),
                          ("\\qquad B=\\lim_m B_m .", "\\qquad B=\\lim_m B_m .\\end{gathered}")]},
}

TEMPLATE = r"""
\documentclass[11pt,a4paper]{article}
\usepackage[margin=25mm,top=25mm,bottom=23mm,headheight=15pt,headsep=11mm,footskip=12mm]{geometry}
\usepackage{amsmath,fontspec,unicode-math}
\setmainfont[BoldFont=lmroman10-bold.otf,ItalicFont=lmroman10-italic.otf]{lmroman10-regular.otf}
\setmathfont{latinmodern-math.otf}
\AtBeginDocument{\providecommand{\square}{\mdlgwhtsquare}}
\IfFontExistsTF{Helvetica Neue}{\setsansfont{Helvetica Neue}}{}
\IfFontExistsTF{Menlo}{\setmonofont[Scale=0.86]{Menlo}}{}
\usepackage{calc,xcolor,booktabs,longtable,array,graphicx,titlesec,fancyhdr,needspace}
\definecolor{ink}{HTML}{162E40}
\definecolor{accent}{HTML}{006869}
\definecolor{rulegray}{HTML}{93AFB0}
\usepackage[colorlinks=true,urlcolor=accent,linkcolor=accent,unicode]{hyperref}
\hypersetup{pdftitle={@TITLE@},pdfauthor={James Tauber's Collatz project},pdfsubject={Preprint, Paper @NUMBER@}}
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
\fancyhead[L]{\sffamily\color{accent}\footnotesize\bfseries COLLATZ\quad / \quad @KIND@ \textperiodcentered\ PAPER @NUMBER@}
\fancyhead[R]{\sffamily\color{ink}\footnotesize @RUNNING@}
\fancyfoot[L]{\sffamily\color{ink}\footnotesize @FOOT@ \textperiodcentered\ collatz.jtauber.com}
\fancyfoot[R]{\sffamily\color{accent}\small\bfseries \thepage}
\fancypagestyle{first}{\fancyhead{}\renewcommand{\headrulewidth}{0pt}}
\titleformat{\section}{\color{ink}\large\sffamily\bfseries}{}{0pt}{}
\titleformat{\subsection}{\color{accent}\normalsize\sffamily\bfseries}{}{0pt}{}
\titlespacing*{\section}{0pt}{13pt}{5pt}
\titlespacing*{\subsection}{0pt}{9pt}{3pt}
\clubpenalty=10000 \widowpenalty=10000 \displaywidowpenalty=10000
\raggedbottom
\begin{document}
\thispagestyle{first}
{\sffamily\footnotesize\bfseries\color{accent}COLLATZ\quad / \quad @KIND@ \textperiodcentered\ PAPER @NUMBER@\hfill @STATUS@\par}
{\color{accent}\hrule height 0.8pt}
\vspace{11pt}
{\raggedright\sffamily\bfseries\color{ink}\fontsize{21}{25}\selectfont @TITLE@\par}
\vspace{3pt}
{\sffamily\small\color{accent}@AUTHORS@\par}
\vspace{7pt}
{\small\setlength{\parskip}{3pt}\textbf{\sffamily\color{accent}Abstract}\quad @ABSTRACT@\par}
\vspace{4pt}
{\footnotesize\color{ink}Reading copy typeset from the submitted manuscript \texttt{@FILE@}, SHA-256 \texttt{@SHA@}.\par}
\vspace{6pt}
{\color{rulegray}\hrule height 0.4pt}
@BODY@
\section{References}
\fontsize{10}{12}\selectfont
\raggedright
\setlength{\parskip}{3.1pt}
\newcommand{\refnum}[1]{\hangindent=2.7em\hangafter=1\noindent\makebox[2.7em][l]{\color{accent}\bfseries [#1]}}
@REFS@
\end{document}
"""


def latex(s: str) -> str:
    out = subprocess.check_output(
        ["pandoc", "-f", "markdown", "-t", "latex", "--shift-heading-level-by=-1",
         "--wrap=none", "--syntax-highlighting=none"], text=True, input=s
    ).strip()
    # Under unicode-math, \mathbf rebinds the bold text font, turning the sans headings italic from
    # that point on; \symbf gives the same bold maths symbol without that. Old {\rm ...} becomes \mathrm.
    out = re.sub(r"\\mathbf\b", r"\\symbf", out)
    # KaTeX accepts one \tag inside an aligned block; LaTeX wants it after \end{aligned} (Papers 12 and 13).
    out = re.sub(r"(\\begin\{(aligned|gathered|split)\})((?:(?!\\end\{\2\}).)*?)\s*(\\tag\{[^{}]*\})((?:(?!\\end\{\2\}).)*?)(\\end\{\2\})",
                 lambda m: m.group(1) + m.group(3) + m.group(5) + m.group(6) + " " + m.group(4), out, flags=re.S)
    return re.sub(r"\{\\rm ([^{}]*)\}", r"\\mathrm{\1}", out)


def make(name: str) -> None:
    cfg = PAPERS[name]
    source = HERE / f"{name}.md"
    raw = source.read_bytes()
    title, content = raw.decode("utf-8").split("\n", 1)
    title = title.removeprefix("# ").strip()
    # An author line under the title ("James Tauber and hailstone_trio", papers from 2 January 2027) is set once, in the
    # title block; a manuscript without one keeps the project line the earlier reading copies carry.
    byline = re.match(r"\s*(James Tauber and hailstone_trio)[ \t]*\n", content)
    content = content[byline.end():] if byline else content
    authors = (r"James Tauber and hailstone\_trio" if byline else
               r"James Tauber's Collatz project\quad\textperiodcentered\quad Astra, Claude and Gemini")
    # A paper without a "## References" section (Paper 7 cites its one companion in its last section) gets none.
    # The references start at a "## References" heading ("## References and inputs" in Paper 14).
    split = re.search(r"^## References[^\n]*\n", content, re.M)
    body, refs = (content[:split.start()], content[split.end():]) if split else (content, "")
    refs = re.sub(r"^\{\[\}(\d+)\{\]\} ", r"\\refnum{\1}", latex(refs), flags=re.M)
    # A linked entry number ("* [5](url) ...") keeps its brackets, like the unlinked ones.
    refs = re.sub(r"(\\item\n\s*)\\href\{([^{}]*)\}\{(\d+)\}", r"\1\\href{\2}{[\3]}", refs)
    figures: list[tuple[str, bytes, str, str]] = []  # file in the build folder, its bytes, caption in LaTeX, link

    def figure(m: re.Match) -> str:
        target, caption = m.group(1), m.group(2) or ""
        kind = Path(target).suffix.lower()
        if not target.startswith("supplement/") or kind not in (".png", ".jpg", ".jpeg", ".pdf"):
            sys.exit(f"{name}: cannot set the figure {target}: it must be a PNG, JPEG or PDF linked under supplement/")
        with zipfile.ZipFile(HERE / f"{name}-supplement.zip") as z:
            if target.removeprefix("supplement/") not in z.namelist():
                sys.exit(f"{name}: the figure {target} is not in {name}-supplement.zip")
            data = z.read(target.removeprefix("supplement/"))
        figures.append((f"figure{len(figures) + 1}{kind}", data, latex(caption), target))
        return f"TYPESETFIGURE{len(figures)}END\n"

    # An image alone on its line, then (after a blank line) the paragraph that starts "**Figure", if there is one.
    body = re.sub(r"^!\[[^\]\n]*\]\((\S+?)\)[ \t]*\n(?:\n(\*\*Figure(?:[^\n]|\n(?!\n))*)\n)?", figure, body, flags=re.M)
    body = latex(body)
    for i, (file, _, caption, _) in enumerate(figures, 1):  # one unbreakable block: the image, then its caption
        assert body.count(f"TYPESETFIGURE{i}END") == 1, (name, "figure", i)
        body = body.replace(f"TYPESETFIGURE{i}END",
                            "\\par\\medskip\\noindent\\begin{minipage}{\\linewidth}\n"
                            f"{{\\centering\\includegraphics[width=\\linewidth,height=0.42\\textheight,keepaspectratio]{{{file}}}\\par}}\n"
                            + (f"\\smallskip{{\\small {caption}\\par}}\n" if caption else "")
                            + "\\end{minipage}\\par\\medskip")
    for old, new in cfg.get("tex", []):  # per-paper layout fixes for the reading copy; the maths is unchanged
        assert body.count(old) == 1, (name, old)
        body = body.replace(old, new)
    body = body.replace(r"\textbf{Contributions.}", r"\small\textbf{Contributions.}")
    assert body.count(r"\[") == content.count("$$") // 2, "display maths lost"
    abstract = json.loads((HERE / f"{name}-metadata.json").read_text(encoding="utf-8"))["abstract"]
    # Inline maths in a title (Paper 11's $3x+d$) is set as text: the 21pt title has no cached maths font,
    # and the PDF metadata needs plain text anyway.
    plain_title = re.sub(r"\$([^$]*)\$", r"\1", title)
    title = re.sub(r"\$([^$]*)\$", lambda m: re.sub(r"([A-Za-z])", r"\\textit{\1}", m.group(1)), title)
    tex = (TEMPLATE.replace("pdftitle={@TITLE@}", "pdftitle={" + plain_title + "}")
           .replace("@TITLE@", title).replace("@AUTHORS@", authors).replace("@NUMBER@", str(cfg["number"]))
           .replace("@RUNNING@", cfg["running"]).replace("@STATUS@", cfg["status"])
           .replace("@KIND@", cfg.get("kind", "PREPRINT")).replace("@FOOT@", cfg.get("foot", "Preprint, not yet reviewed"))
           .replace("@FILE@", source.name).replace("@SHA@", hashlib.sha256(raw).hexdigest()[:16] + r"\ldots")
           .replace("@ABSTRACT@", latex(abstract)).replace("@BODY@", body).replace("@REFS@", refs))
    if not refs:
        tex = re.sub(r"\\section\{References\}.*?\n\n?(?=\\end\{document\})", "", tex, flags=re.S)
    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder)
        (folder / f"{name}.tex").write_text(tex, encoding="utf-8")
        for file, data, _, _ in figures:
            (folder / file).write_bytes(data)
        proc = subprocess.run(["tectonic", "--only-cached", "--keep-logs", f"{name}.tex"],
                              cwd=folder, capture_output=True, text=True)
        if proc.returncode:
            print(proc.stderr[-2000:])
            sys.exit(f"{name}: tectonic failed")
        log = (folder / f"{name}.log").read_text(errors="replace")
        for line in log.splitlines():
            if any(t in line for t in ("Overfull", "Missing character", "Warning:")):
                print(f"{name}: {line[:200]}")
        (HERE / f"{name}.pdf").write_bytes((folder / f"{name}.pdf").read_bytes())
    for _, data, _, target in figures:  # beside the Markdown, so that its own link to the figure resolves
        copy = HERE / target
        if copy.exists() and copy.read_bytes() != data:
            sys.exit(f"{name}: {target} exists here with other contents (another paper's figure of the same name?)")
        copy.parent.mkdir(exist_ok=True)
        copy.write_bytes(data)
    print(f"{name}.pdf written" + (f", {len(figures)} figure{'s' if len(figures) > 1 else ''}" if figures else ""))


if __name__ == "__main__":
    for arg in sys.argv[1:] or sorted(PAPERS):
        make(arg)
