#!/usr/bin/env python3
"""Build a navigable excerpt of the opening set or both engineering sets."""

import argparse
import json
import re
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
ADDITIONAL_TOPICS = (
    'Periodic functions',
    'Moving averages',
    'Coupled equations',
)

COVER = r"""
\hypersetup{pdftitle={Calculus for electrical engineers — @COUNT@ mixed problems}}
\begin{document}
\thispagestyle{empty}
\begingroup\color{Ink}
{\sffamily\bfseries\large ELECTRICAL ENGINEERING\quad / \quad REVIEW COPY\par}
\medskip
{\sffamily\bfseries\fontsize{24}{28}\selectfont
@COUNT@ mixed problems in calculus\par}
\medskip
Tap a title to open a problem. Each problem links to three hints.
The numbers in the hints take you back to the worked solution.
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


def review_groups(source, extra):
    groups = book.problem_sections(source)
    if extra:
        for name, section in book.problem_sections(extra).items():
            groups[name].update(section)
    return groups


def review_tex(source, version, extra=None):
    groups = review_groups(source, extra)
    topics = TOPICS + ADDITIONAL_TOPICS if extra else TOPICS
    entries = list(groups['Problems'].items())
    if len(entries) != 2*len(topics):
        raise ValueError('Update the review contents to match the problem pairs')
    layout = (book.ROOT / 'scripts/book-preamble.tex').read_text().split(r'\begin{document}')[0]
    parts = [layout, COVER.replace('@COUNT@', 'Eighteen' if extra else 'Twelve')]
    for index, (identifier, (title, _)) in enumerate(entries):
        if index % 2 == 0:
            parts.append(r'\medskip{\sffamily\bfseries ' + topics[index//2] + r'\par}\smallskip')
        label = 'problem:' + identifier
        parts.append(r'\hyperref[' + label + ']{' + identifier + r'\quad ' +
                     book.tex_inline(title) + r'}\dotfill\pageref{' + label + r'}\par')
    if extra:
        parts.append(r'\medskip{\small Problems with D or I identifiers appear in the full book.\par}')
    parts.append(FOOTER)
    for code, chapter in [('E2', source), ('E1', extra)]:
        if chapter:
            # Outside the excerpt, keep the printed ID but omit the unavailable link.
            chapter = re.sub(r'\[([DI]\d+-\d{3})\]\([^)]+\)', r'\1', chapter)
            parts.extend([r'\chapter{' + book.CHAPTER_TITLES[code] + r'}\markright{}',
                          book.worked_chapter_to_tex(chapter)])
    parts.extend([r'\appendix', book.hints_to_tex(groups), r'\end{document}'])
    return '\n'.join(parts).replace('@VERSION@', version) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--all', action='store_true', help='include the six E1 problems')
    args = parser.parse_args()
    source = (book.ROOT / 'ELECTRICAL_ENGINEERING.md').read_text()
    extra = (book.ROOT / 'ENGINEERING.md').read_text() if args.all else None
    version = json.loads((book.ROOT / 'package.json').read_text())['version']
    out = book.ROOT / 'build' / ('engineering_review.tex' if extra else 'receiver_review.tex')
    out.parent.mkdir(exist_ok=True)
    out.write_text(review_tex(source, version, extra))
    subprocess.run(['latexmk', '-pdf', '-interaction=nonstopmode', '-halt-on-error',
                    '-outdir=build', str(out.relative_to(book.ROOT))], cwd=book.ROOT, check=True)
    pdf = out.with_suffix('.pdf')
    raw = subprocess.check_output(['pdftotext', '-raw', str(pdf), '-'], text=True)
    pages = raw.removesuffix('\f').split('\f')
    check_problems(pages[1:], 2, review_groups(source, extra))
    if '??' in pages[0] or 'Overfull' in out.with_suffix('.log').read_text():
        raise ValueError('Check the review copy for unresolved references or overfull boxes')
    print(f'{pdf.name} has {len(pages)} pages. All solutions and hint pages checked.')


if __name__ == '__main__':
    main()
