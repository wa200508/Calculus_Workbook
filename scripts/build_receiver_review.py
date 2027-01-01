#!/usr/bin/env python3
"""Build a navigable, standalone TeX excerpt of the receiver chapter."""

import json
import subprocess
import sys

if __name__ == '__main__' and not __package__:
    import build_content as book
    from check_pdf_layout import check_problems
else:
    from scripts import build_content as book
    from scripts.check_pdf_layout import check_problems

TOPICS = (
    'Local behavior and interval bounds',
    'Competing inequalities',
    'Integrals near a singular point',
    'Finite trigonometric sums',
    'Weighted averages',
    'Tails of improper integrals',
)

COVER = r"""
\hypersetup{pdftitle={Calculus for electrical engineers — Twelve mixed problems}}
\begin{document}
\thispagestyle{empty}
\begingroup\color{Ink}
{\sffamily\bfseries\large ELECTRICAL ENGINEERING\quad / \quad REVIEW COPY\par}
\medskip
{\sffamily\bfseries\fontsize{28}{31}\selectfont
Twelve mixed problems\\in calculus\par}
\medskip
Each pair changes one assumption. Predict how the answer will change
before you calculate it. Tap a title to start, or use the page number beside a
problem for three hints. The numbers in the hints take you back.
\medskip
\setlength{\parskip}{0pt}
"""

FOOTER = r"""
\vfill
{\small\sffamily
Engineering draft based on v@VERSION@ \quad / \quad January 1, 2027\par
Practice problems with complete solutions. Errors may remain.\par
\copyright{} 2026--2027 Calculus Workbook contributors \quad / \quad
\href{https://creativecommons.org/licenses/by-sa/4.0/}{CC BY-SA 4.0}\par}
\endgroup
"""


def review_tex(source, version):
    groups = book.problem_sections(source)
    entries = list(groups['Problems'].items())
    if len(entries) != 2*len(TOPICS):
        raise ValueError('Update the review contents to match the problem pairs')
    layout = (book.ROOT / 'scripts/book-preamble.tex').read_text().split(r'\begin{document}')[0]
    parts = [layout, COVER]
    for index, (identifier, (title, _)) in enumerate(entries):
        if index % 2 == 0:
            parts.append(r'\medskip{\sffamily\bfseries ' + TOPICS[index//2] + r'\par}\smallskip')
        label = 'problem:' + identifier
        parts.append(r'\hyperref[' + label + ']{' + identifier + r'\quad ' +
                     book.tex_inline(title) + r'}\dotfill\pageref{' + label + r'}\par')
    parts.extend([
        FOOTER, r'\chapter{' + book.CHAPTER_TITLES['E2'] + r'}\markright{}',
        book.worked_chapter_to_tex(source), r'\appendix',
        book.hints_to_tex(groups), r'\end{document}',
    ])
    return '\n'.join(parts).replace('@VERSION@', version) + '\n'


def main():
    source = (book.ROOT / 'ELECTRICAL_ENGINEERING.md').read_text()
    version = json.loads((book.ROOT / 'package.json').read_text())['version']
    out = book.ROOT / 'build' / 'receiver_review.tex'
    out.parent.mkdir(exist_ok=True)
    out.write_text(review_tex(source, version))
    subprocess.run(['latexmk', '-pdf', '-interaction=nonstopmode', '-halt-on-error',
                    '-outdir=build', str(out.relative_to(book.ROOT))], cwd=book.ROOT, check=True)
    pdf = out.with_suffix('.pdf')
    raw = subprocess.check_output(['pdftotext', '-raw', str(pdf), '-'], text=True)
    pages = raw.removesuffix('\f').split('\f')
    check_problems(pages[1:], 2, book.problem_sections(source))
    if '??' in pages[0] or 'Overfull' in out.with_suffix('.log').read_text():
        raise ValueError('Check the review copy for unresolved references or overfull boxes')
    print(f'{pdf.name} has {len(pages)} pages. All solutions and hint pages checked.')


if __name__ == '__main__':
    main()
