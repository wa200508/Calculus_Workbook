#!/usr/bin/env python3
"""Generate the reading site and standalone LaTeX from the root manuscript."""
from pathlib import Path
import re
import shutil
import json

ROOT = Path(__file__).resolve().parents[1]
INTRO_SOURCES = (("NOTATION_STANDARD.md", "notation", "Notational conventions"),
                 ("METHODS_REFERENCE.md", "methods", "Calculus methods reference"))
MAIN_SETS = (("ELECTRICAL_ENGINEERING.md", "receiver", "E2", "Zeros, bounds and oscillatory integrals"),
             ("ENGINEERING.md", "engineering", "E1", "Averages and coupled equations"),
             ("DIFFERENTIATION_MIXED.md", "nonlinear-scalars", "D4", "Nonlinear scalar and parameter problems"),
             ("DIFFERENTIATION_FIELDS.md", "fields-and-geometry", "D3", "Fields and geometric constraints"),
             ("INTEGRATION_MIXED.md", "parameter-integrals", "I4", "Parameter integrals and geometric accumulation"),
             ("INTEGRATION_DOMAINS.md", "oscillation-and-domains", "I3", "Oscillatory and singular integrals"))
REFERENCE_SETS = (("DIFFERENTIATION_SCALARS.md", "scalar-derivatives", "D1", "Scalar reference exercises"),
                  ("DIFFERENTIATION_RULES.md", "derivative-rules", "D2", "Composition reference exercises"),
                  ("INTEGRATION_SCALARS.md", "scalar-integrals", "I1", "Antiderivative reference exercises"),
                  ("INTEGRATION_SUBSTITUTION.md", "substitution", "I2", "Coordinate reference exercises"))
SOURCES = {"INTRODUCTION.md": "introduction"}
SOURCES.update({name: slug for name, slug, _ in INTRO_SOURCES})
SOURCES["CHEAT_SHEET.md"] = "quick-reference"
SOURCES.update({name: slug for name, slug, _, _ in MAIN_SETS})
SOURCES["TRICKS_APPENDIX.md"] = "tricks"
SOURCES.update({name: slug for name, slug, _, _ in REFERENCE_SETS})
SOURCES["NOTATION_REVIEW.md"] = "references"
PROBLEM_SOURCES = tuple(item[0] for item in MAIN_SETS + REFERENCE_SETS)
CHAPTER_TITLES = {code: title for _, _, code, title in MAIN_SETS + REFERENCE_SETS}
CHAPTER_SLUGS = {code: slug for _, slug, code, _ in MAIN_SETS + REFERENCE_SETS}
REFERENCE_CODES = {item[2] for item in REFERENCE_SETS}
EXPERIMENTS = {
    'E1-001': 'heating', 'E1-002': 'heating',
    'E1-003': 'measurement', 'E1-004': 'measurement',
    'E1-005': 'motion', 'E1-006': 'motion',
}
PROBLEM_ID = r"[DEI]\d+-\d{3}"
PROBLEM_LINK = re.compile(rf"[A-Z_]+\.md#({PROBLEM_ID})--[\w-]+", re.I)


def problem_sections(text):
    """Require matching unique prompt, hint, and solution IDs; fail on lost content."""
    sections = re.split(r"^## (Problems|Hint ladders|Complete solutions)\s*$", text, flags=re.M)
    if len(sections) != 7:
        raise ValueError("Expected exactly Problems, Hint ladders, and Complete solutions sections")
    result = {}
    for index in (1, 3, 5):
        name, body = sections[index:index + 2]
        chunks = re.split(rf"^### ({PROBLEM_ID})([^\n]*)\n", body, flags=re.M)
        items = {}
        for j in range(1, len(chunks), 3):
            identifier, title, content = chunks[j:j + 3]
            if identifier in items:
                raise ValueError(f"Duplicate {identifier} in {name}")
            # Do not attach the tutor entry point and editorial notes to the last solution.
            content = re.split(r"^## ", content, maxsplit=1, flags=re.M)[0].strip()
            items[identifier] = (title.strip(" —"), content)
        result[name] = items
    ids = set(result["Problems"])
    if not ids or any(set(items) != ids for items in result.values()):
        raise ValueError("Every problem needs a matching hint ladder and complete solution")
    return result


def step_style(text):
    label = re.match(r"\*\*Step \d+ — ([^:*]+)", text)
    if not label:
        return None
    words = label[1]
    if words.startswith('TRICK'):
        return 'trick-step'
    if words.startswith(('ALGEBRA', 'IDENTITY', 'APPROXIMATION')):
        return 'algebra-step'
    if 'DOMAIN' in words:
        return 'domain-step'
    if words.startswith('CHOICE'):
        return 'choice-step'
    return None


def style_algebra(text):
    chunks = re.split(r"(?=^(?:#{2,6} |\*\*(?:Step \d+|Result\.|Recognition cue\.|Discussion\.|When it helps\.)))", text, flags=re.M)
    styled = []
    for chunk in chunks:
        css_class = step_style(chunk)
        if css_class:
            chunk = f'<div class="{css_class}">\n\n' + chunk.strip() + '\n\n</div>\n'
        styled.append(chunk)
    return "\n".join(styled)


def style_quick_reference(text):
    marker = '### Supporting identities and coordinates'
    before, after = text.split(marker, 1)
    return before + '<div class="tricks-appendix">\n\n' + marker + after + '\n\n</div>\n'


def site_links(text):
    # A GitHub link to a statement opens its practice page with answers hidden.
    text = PROBLEM_LINK.sub(lambda m: "/problems/" + m[1].lower(), text)
    for filename, slug in SOURCES.items():
        text = text.replace(f"]({filename})", f"](/generated/{slug})")
        text = text.replace(f"]({filename}#", f"](/generated/{slug}#")
    return text


def collect_problems(content):
    combined = {name: {} for name in ("Problems", "Hint ladders", "Complete solutions")}
    for filename in PROBLEM_SOURCES:
        groups = problem_sections(content[filename])
        for name, items in groups.items():
            duplicates = combined[name].keys() & items.keys()
            if duplicates:
                raise ValueError(f"Problem IDs occur in multiple manuscripts: {sorted(duplicates)}")
            combined[name].update(items)
    return combined


def tex_escape(text):
    return re.sub(r"[&%$#_{}~^]", lambda m: {
        "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"
    }.get(m.group(), "\\" + m.group()), text).replace("©", r"\copyright{}").replace("“", "``").replace("”", "\'\'").replace("’", "\'").replace("‘", "`")


def tex_inline(text):
    chunks = re.split(r"(\$[^$\n]+\$|\[[^\]]+\]\([^)]+\))", text)
    result = []
    for chunk in chunks:
        if chunk.startswith("$") and chunk.endswith("$"):
            result.append(r"\(" + chunk[1:-1] + r"\)")
            continue
        link = re.fullmatch(r"\[([^\]]+)\]\(([^)]+)\)", chunk)
        if link:
            label, target = link.groups()
            tool = re.search(r'#(t-\d{3})-', target)
            destination = {
                "NOTATION_REVIEW.md": "notation:sources",
                "TRICKS_APPENDIX.md": "tools:start",
                "CHEAT_SHEET.md": "quick-reference:start",
            }.get(target)
            if tool:
                destination = "tool:" + tool[1].upper()
            if problem := PROBLEM_LINK.fullmatch(target):
                destination = "problem:" + problem[1].upper()
            if destination:
                result.append(r"\hyperref[" + destination + "]{" + tex_escape(label) + "}")
            elif target.startswith("https://"):
                result.append(r"\href{" + target + "}{" + tex_escape(label) + "}")
            else:
                result.append(tex_escape(label))
            continue
        chunk = tex_escape(chunk)
        chunk = re.sub(r"\*\*(.*?)\*\*", r"\\textbf{\1}", chunk)
        chunk = re.sub(r"`(.*?)`", r"\\texttt{\1}", chunk)
        result.append(chunk.replace("–", "--").replace("—", "---"))
    return "".join(result)


def markdown_to_tex(text, algebra_color='AlgebraBlue', fixed_tables=False, closing_step=None):
    lines = text.splitlines()[1:]
    output, index, in_math, list_kind, colored = [], 0, False, None, False
    box = None

    def end_list():
        nonlocal list_kind
        if list_kind:
            output.append(r"\end{" + list_kind + "}")
            list_kind = None

    def end_color():
        nonlocal colored, box
        if box:
            output.append(r"\end{" + box + "}")
            box = None
        if colored:
            output.append(r"\endgroup")
            colored = False

    while index < len(lines):
        line = lines[index]
        index += 1
        if line.strip() == "$$":
            end_list()
            # Keep a display in the paragraph that introduces it. An empty
            # paragraph would defeat TeX's no-break penalty before the math.
            if not in_math and len(output) >= 2 and not output[-1]:
                previous = output[-2]
                if previous and not previous.startswith((r"\end", r"\]", r"\section", r"\subsection")):
                    output.pop()
            output.append(r"\]" if in_math else r"\[")
            in_math = not in_math
            continue
        if in_math:
            output.append(line)
            continue
        if line.startswith("|"):
            end_list()
            rows = [line]
            while index < len(lines) and lines[index].startswith("|"):
                rows.append(lines[index]); index += 1
            cells = []
            for row in rows:
                row = re.sub(r"\$[^$]+\$", lambda m: m.group().replace("|", "PIPEPLACEHOLDER"), row)
                cell = [x.strip().replace("PIPEPLACEHOLDER", "|") for x in row.strip("|").split("|")]
                if not all(re.fullmatch(r"[-: ]+", x) for x in cell):
                    cells.append(cell)
            count = len(cells[0])
            if any(len(row) != count for row in cells):
                raise ValueError("Malformed Markdown table")
            # Column widths account for every intercolumn gap and start flush left.
            weights = [1 / count] * count
            if cells[0][0] == 'Object':
                weights = [.22, .29, .49]
            elif cells[0][0] == 'Label':
                weights = [.23, .39, .38]
            elif cells[0][0] == 'Scalar expression':
                weights = [.13, .27, .34, .26]
            widths = [r"\dimexpr " + f"{w:.4f}" + r"\linewidth-" +
                      f"{2 * (count - 1) * w:.4f}" + r"\tabcolsep\relax" for w in weights]
            columns = ''.join(r">{\raggedright\arraybackslash}p{" + w + "}" for w in widths)
            environment = 'tabular' if fixed_tables else 'longtable'
            output.append(r"\begingroup\small\setlength{\tabcolsep}{5pt}\renewcommand{\arraystretch}{1.15}")
            output.append(r"\begin{" + environment + r"}{@{}" + columns + r"@{}}")
            for n, row in enumerate(cells):
                if n == 0:
                    rendered = [r'\textbf{' + tex_inline(cell) + '}' for cell in row]
                else:
                    rendered = [tex_inline(cell) for cell in row]
                output.append(" & ".join(rendered) + r" \\[5pt]")
                if n == 0:
                    output.append(r"\hline" + ('' if fixed_tables else r"\endhead"))
            output.append(r"\end{" + environment + r"}\endgroup")
            continue
        heading = re.match(r"^(#{2,4}) (.*)", line)
        if heading:
            end_list(); end_color()
            level, title = heading.groups()
            if title == "Delimiter and symbol policy":
                output.append(r"\par\Needspace{19\baselineskip}")
            if title.startswith(("Worked use", "T-")) or re.match(r"R\d+ ", title):
                output.append(r"\par\Needspace{10\baselineskip}")
            if title == "Complete solutions":
                output.append(r"\clearpage")
            output.append("\\" + {2: "section", 3: "subsection", 4: "subsubsection"}[len(level)] + "{" + tex_inline(title) + "}")
            if tool := re.match(r'^(T-\d{3}) ', title):
                output.append(r'\label{tool:' + tool[1] + '}')
            continue
        if re.match(r"\*\*(?:Step \d+|Result\.|Recognition cue\.|Discussion\.|When it helps\.)", line):
            end_list(); end_color()
            # Leave room for the step label and its first calculation.
            if closing_step and line.startswith(f"**Step {closing_step} —"):
                output.append(r"\par\Needspace{21\baselineskip}")
            else:
                output.append(r"\par\Needspace{4\baselineskip}")
            kind = re.match(r"\*\*Step \d+ — (ALGEBRA|IDENTITY|APPROXIMATION|TRICK)", line)
            if kind:
                color = 'TrickPurple' if kind[1] == 'TRICK' else algebra_color
                output.append(r"\begingroup\color{" + color + "}")
                colored = True
            elif algebra_color != 'TrickPurple':
                style = step_style(line)
                if style in ('domain-step', 'choice-step'):
                    box = 'DomainStep' if style == 'domain-step' else 'ChoiceStep'
                    output.append(r"\begin{" + box + "}")
        if list_kind and line.startswith('  ') and line.strip():
            # Wrapped Markdown list paragraphs are one item, not separate paragraphs.
            output[-1] += ' ' + tex_inline(line.strip())
            continue
        item = re.match(r"^(- |\d+\. )(.*)", line)
        if item:
            kind = "itemize" if item[1] == "- " else "enumerate"
            if list_kind != kind:
                end_list(); output.append(r"\begin{" + kind + "}"); list_kind = kind
            output.append(r"\item " + tex_inline(item[2]))
            continue
        if line.strip():
            end_list()
        output.append(tex_inline(line))
    end_list(); end_color()
    if in_math:
        raise ValueError("Unclosed display math")
    return "\n".join(output)


# Page boundaries fall between complete concepts, never inside notation tables.
NOTATION_PAGE_STARTS = (
    '## 2. Delimiters and object typography',
    '### Object typography',
    '## 3. Derivatives',
    '### Several independent scalar variables',
    '### Vector and matrix outputs',
    '### Matrix and tensor inputs',
    '## 4. Integrals',
    '## 5. Change-of-variable notation',
    '## 6. Related symbols and distinctions',
    '## 7. Labels and color conventions',
)


def notation_to_tex(text):
    pages = []
    for heading in reversed(NOTATION_PAGE_STARTS):
        text, tail = text.split('\n' + heading + '\n', 1)
        pages.insert(0, '# Notation page\n\n' + heading + '\n' + tail)
    pages.insert(0, text)
    return ('\n' + r'\clearpage' + '\n').join(markdown_to_tex(page, fixed_tables=True) for page in pages)


def methods_to_tex(text):
    """Keep an operative formula and its hypotheses in a single print block."""
    sections = re.split(r'(?=^## )', text, flags=re.M)
    output = [markdown_to_tex(sections[0])]
    for section in sections[1:]:
        entries = re.split(r'(?=^### )', section, flags=re.M)
        heading = markdown_to_tex('# Section\n' + entries[0])
        if len(entries) == 1:
            output.append(r'\Needspace{8\baselineskip}' + heading)
        for i, entry in enumerate(entries[1:]):
            blocks = entry.split('Inverse-function derivatives often', 1)
            if len(blocks) == 2:
                blocks[1] = 'Inverse-function derivatives often' + blocks[1]
            for j, block in enumerate(blocks):
                output.append(r'\par\addvspace{6pt}\noindent\begin{minipage}{\linewidth}')
                if i == 0 and j == 0:
                    output.append(heading)
                output.append(markdown_to_tex('# Entry\n' + block, fixed_tables=True))
                output.append(r'\end{minipage}\par')
    return '\n'.join(output)


def quick_reference_to_tex(text, version):
    """Four deliberately paginated spreads, each with two unbroken columns."""
    chunks = re.split(r'^## (.*)\n', text, flags=re.M)
    if len(chunks) != 9:
        raise ValueError('The quick reference requires exactly four pages')
    preamble = (ROOT / 'scripts/quick-reference-preamble.tex').read_text()
    pages = []
    for i in range(1, len(chunks), 2):
        title, body = chunks[i:i + 2]
        columns = body.split('<!-- column -->')
        if len(columns) != 2:
            raise ValueError('Each quick-reference page requires exactly two columns')
        page = [r'{\sffamily\large\bfseries ' + tex_inline(title) + r'\par}\vspace{5pt}']
        for j, column in enumerate(columns):
            rendered = markdown_to_tex('# Column\n' + column.strip())
            rendered = re.sub(r'\\subsection\{([^}]+)\}', r'\\QuickHeading{\1}', rendered)
            # Each column has a fixed top edge; formulas never cross a page or gutter.
            page.append(r'\begin{minipage}[t]{0.485\textwidth}\vspace{0pt}')
            if i == 1 and j == 0:
                page.append(tex_inline(chunks[0].split('\n', 1)[1].strip()) + '\n')
            if i == 7 and j == 1:
                rendered = rendered.replace(r'\QuickHeading{Supporting identities and coordinates}',
                                            r'\begingroup\colorlet{QuickHeadingColor}{TrickPurple}\color{TrickPurple}\QuickHeading{Supporting identities and coordinates}')
                rendered += r'\endgroup'
            page.append(rendered + '\n' + r'\end{minipage}' + ('%' if j == 0 else ''))
            if j == 0:
                page.append(r'\hfill%')
        pages.append('\n'.join(page))
    return preamble.replace('@VERSION@', version).replace('% QUICK_REFERENCE_PAGES',
        ('\n' + r'\newpage' + '\n').join(pages))


def quick_reference_for_book(sheet):
    """Reuse the exact four-page companion body with the book's running folios."""
    heading = next(line for line in sheet.splitlines() if line.startswith(r'\newcommand{\QuickHeading}'))
    body = sheet.split(r'\begin{document}', 1)[1].split(r'\end{document}', 1)[0]
    return '\n'.join([
        r'\clearpage',
        r'\newgeometry{left=0.45in,right=0.45in,top=0.55in,bottom=0.5in,headheight=14pt,headsep=8pt,footskip=14pt}',
        r'\begingroup', r'\setlength{\parskip}{3pt}\setlength{\parindent}{0pt}\setlength{\emergencystretch}{1em}',
        r'\colorlet{QuickHeadingColor}{AlgebraBlue}', heading,
        r'\pagestyle{BookQuickReference}', r'\markright{}',
        r'\phantomsection', r'\addcontentsline{toc}{chapter}{Calculus quick reference}',
        r'\label{quick-reference:start}', body,
        r'\label{quick-reference:end}', r'\clearpage', r'\endgroup',
        r'\restoregeometry', r'\pagestyle{fancy}',
    ])


# These steps introduce related calculations that otherwise leave a short
# check or isolated discussion on a fresh page. Reserve space, allowing a
# natural break if the preceding material later becomes shorter.
CLOSING_STEPS = {
    'E2-001': 4, 'E2-002': 4, 'E2-003': 4, 'E2-004': 4,
    'E2-005': 5, 'E2-006': 4, 'E2-007': 5, 'E2-008': 4,
    'E2-009': 4, 'E2-010': 4, 'E2-011': 4, 'E2-012': 5,
    'E1-001': 4, 'E1-002': 4, 'E1-003': 4, 'E1-004': 4,
    'E1-005': 4, 'E1-006': 4,
    'D4-004': 5, 'D4-006': 5, 'D4-007': 5, 'D4-014': 6,
    'D3-001': 5, 'D3-002': 4, 'D3-003': 5, 'D3-004': 4,
    'D3-007': 5, 'D3-011': 5, 'D3-014': 6, 'D3-017': 8,
    'I4-001': 4, 'I4-002': 5, 'I4-003': 5, 'I4-012': 7, 'I4-016': 8,
    'I3-006': 5, 'I3-007': 5, 'D1-004': 5, 'D2-003': 5,
}


def receiver_figures():
    """Embed the drawings in the standalone source, grouped by problem ID."""
    source = (ROOT / 'scripts/receiver-figures.tex').read_text()
    parts = re.split(rf'^% ({PROBLEM_ID}) \| (.+)\n', source, flags=re.M)
    drawings = {}
    for i in range(1, len(parts), 3):
        identifier, title, picture = parts[i:i+3]
        drawings[identifier] = '\n'.join([
            r'\par\bigskip\noindent\begin{minipage}{\linewidth}',
            r'\centering\sffamily\color{Ink}',
            r'{\bfseries ' + tex_inline(title) + r'\par}\medskip\small',
            picture.strip(), r'\end{minipage}\par',
        ])
    return drawings


def worked_chapter_to_tex(text):
    """Keep each statement and its solution together in the printed edition."""
    groups = problem_sections(text)
    figures = receiver_figures() if 'E2-001' in groups['Problems'] else {}
    output = [r'\begingroup\setlength{\abovedisplayskip}{7pt}\setlength{\belowdisplayskip}{7pt}']
    for number, (identifier, (title, prompt)) in enumerate(groups['Problems'].items()):
        if number:
            output.append(r'\clearpage')
        output.extend([
            r'\section{' + tex_inline(identifier + ' — ' + title) + '}',
            r'\label{problem:' + identifier + '}',
            r'\markright{' + identifier + '}',
            r'{\small Hints: page~\pageref{hints:' + identifier + r'}.}\par\medskip',
            markdown_to_tex('# Statement\n\n' + prompt),
            r'\par\Needspace{6\baselineskip}\medskip{\large\bfseries Worked solution\par}',
            markdown_to_tex('# Solution\n\n' + groups['Complete solutions'][identifier][1],
                            closing_step=CLOSING_STEPS.get(identifier)),
        ])
        if identifier in figures:
            output.append(figures[identifier])
    output.append(r'\endgroup')
    # Chapter bibliographies belong after the calculations, not inside the last solution.
    references = re.search(r'^## Application references\s*\n(.*)', text, flags=re.M | re.S)
    if references:
        output.append(markdown_to_tex('# References\n\n## Application references\n\n' + references[1]))
    return '\n'.join(output)


def hints_to_tex(problems):
    output = [r'\chapter{Hints}', r'\markright{}',
              'Try the first hint before reading the next. Each page number takes you back to the problem and its worked solution.']
    for identifier, (title, _) in problems['Problems'].items():
        output.extend([
            r'\par\addvspace{12pt}\noindent\begin{minipage}{\linewidth}',
            r'\phantomsection',
            r'{\large\bfseries ' + tex_inline(identifier + ' — ' + title) + r'\par}',
            r'\label{hints:' + identifier + '}',
            r'Problem and worked solution: page~\pageref{problem:' + identifier + '}.',
            markdown_to_tex('# Hints\n\n' + problems['Hint ladders'][identifier][1]),
            r'\end{minipage}\par',
        ])
    return '\n'.join(output)


def build():
    version = json.loads((ROOT / 'package.json').read_text())['version']
    release = f'https://github.com/wa200508/Calculus_Workbook/releases'
    assets = f'{release}/download/v{version}'
    content = {name: (ROOT / name).read_text() for name in SOURCES}
    problems = collect_problems(content)
    for directory in ("site/generated", "site/problems", "site/public/downloads", "site/public/licenses"):
        (ROOT / directory).mkdir(parents=True, exist_ok=True)
    for obsolete in ('site/generated/curriculum.md', 'site/generated/examples.md',
                     'site/public/downloads/CURRICULUM.md', 'site/public/downloads/PILOT_EXAMPLES.md'):
        (ROOT / obsolete).unlink(missing_ok=True)
    (ROOT / 'site/generated/release.inc').write_text(
        f'- [Workbook PDF]({assets}/calculus_workbook.pdf)\n'
        f'- [Four-page quick reference PDF]({assets}/calculus_quick_reference.pdf)\n'
        f'- [Release notes and source files for v{version}]({release}/tag/v{version})\n')
    for name, slug in SOURCES.items():
        text = site_links(content[name])
        first, rest = text.split("\n", 1)
        styled = style_algebra(style_quick_reference(rest) if slug == 'quick-reference' else rest)
        if slug == 'quick-reference':
            styled = f'[Download the four-page PDF (v{version})]({assets}/calculus_quick_reference.pdf)\n\n' + styled
        if slug == 'tricks':
            styled = '<div class="tricks-appendix">\n\n' + styled + '\n\n</div>\n'
        (ROOT / "site/generated" / f"{slug}.md").write_text(first + "\n\n" + styled)
        shutil.copyfile(ROOT / name, ROOT / "site/public/downloads" / name)
    index = []
    for identifier, (title, prompt) in problems["Problems"].items():
        hints = problems["Hint ladders"][identifier][1]
        hint_list = re.findall(r"^\d+\. (.*)$", hints, flags=re.M)
        if not hint_list:
            raise ValueError(f"No hints for {identifier}")
        solution = problems["Complete solutions"][identifier][1]
        chapter = identifier.split('-')[0]
        index.append({'id': identifier, 'title': title, 'chapter': chapter,
                      'chapterTitle': CHAPTER_TITLES[chapter], 'chapterLink': '/generated/' + CHAPTER_SLUGS[chapter], 'reference': chapter in REFERENCE_CODES, 'link': f'/problems/{identifier.lower()}'})
        page = f'# {identifier} — {title}\n\n<ProblemDownloads id="{identifier}" />\n\n{prompt}\n\n## Hints\n\n'
        for number, hint in enumerate(hint_list, 1):
            page += f'::: details Hint {number}\n\n{hint}\n\n:::\n\n'
        page += '## Complete solution\n\n<details class="solution"><summary>Open the complete worked solution</summary>\n\n' + style_algebra(solution) + '\n\n</details>\n\n'
        collection = '/reference-exercises' if chapter in REFERENCE_CODES else '/practice'
        if identifier in EXPERIMENTS:
            page += f'[Optional application on the interactive test stand](/test-stand#{EXPERIMENTS[identifier]})\n\n'
        page += f'[Quick reference](/generated/quick-reference) · [Methods](/generated/methods) · [Choose another problem]({collection})\n'
        (ROOT / "site/problems" / f"{identifier.lower()}.md").write_text(site_links(page))
    (ROOT / 'site/generated/problem-index.json').write_text(json.dumps(index, indent=2) + '\n')
    for reference, target in ((False, 'practice-table.inc'), (True, 'reference-table.inc')):
        table = ''
        current = None
        for item in index:
            if item['reference'] == reference:
                if current != item['chapter']:
                    current = item['chapter']
                    table += f"\n### {current} · {item['chapterTitle']}\n\n"
                table += f"- [{item['id']} — {item['title']}]({item['link']})\n"
        (ROOT / 'site/generated' / target).write_text(table)
    for source, target in (("LICENSE", "MIT.txt"), ("LICENSES/CC-BY-SA-4.0.txt", "CC-BY-SA-4.0.txt")):
        shutil.copyfile(ROOT / source, ROOT / "site/public/licenses" / target)
    sheet = quick_reference_to_tex(content['CHEAT_SHEET.md'], version)
    (ROOT / 'calculus_quick_reference.tex').write_text(sheet)
    shutil.copyfile(ROOT / 'calculus_quick_reference.tex', ROOT / 'site/public/downloads/calculus_quick_reference.tex')
    preamble = (ROOT / "scripts/book-preamble.tex").read_text()
    preamble = preamble.replace('@VERSION@', version)
    manuscript = preamble.replace("% WORKBOOK_INTRODUCTION", markdown_to_tex(content["INTRODUCTION.md"]))
    for filename, _, title in INTRO_SOURCES:
        manuscript += "\n\\chapter{" + title + "}\n" + (notation_to_tex(content[filename]) if filename == 'NOTATION_STANDARD.md' else methods_to_tex(content[filename])) + "\n"
    manuscript += '\n' + quick_reference_for_book(sheet) + '\n'
    for filename, _, _, title in MAIN_SETS:
        manuscript += "\n\\chapter{" + title + "}\n\\markright{}\n" + worked_chapter_to_tex(content[filename]) + "\n"
    manuscript += "\n\\appendix\n\\chapter{Tricks and identities}\\label{tools:start}\n\\markright{}\n\\begingroup\\color{TrickPurple}\n"
    manuscript += markdown_to_tex(content["TRICKS_APPENDIX.md"], algebra_color='TrickPurple') + '\n\\endgroup\n'
    for filename, _, code, title in REFERENCE_SETS:
        manuscript += "\n\\chapter{" + code + ": " + title + "}\n\\markright{}\n" + worked_chapter_to_tex(content[filename]) + "\n"
    manuscript += "\n" + hints_to_tex(problems) + "\n"
    manuscript += "\n\\chapter{Literature review and notation decisions}\\label{notation:sources}\n\\markright{}\n" + markdown_to_tex(content["NOTATION_REVIEW.md"]) + "\n\\end{document}\n"
    (ROOT / "calculus_workbook.tex").write_text(manuscript)
    shutil.copyfile(ROOT / "calculus_workbook.tex", ROOT / "site/public/downloads/calculus_workbook.tex")
    combined = f'# Calculus for electrical engineers\n\nEngineering draft based on v{version} · CC BY-SA 4.0 · Errors may remain.\n\n'
    combined += "\n\n---\n\n".join(content.values())
    (ROOT / "site/public/downloads/calculus-workbook.md").write_text(combined)
    book = '---\noutline: 2\n---\n\n# Calculus for electrical engineers\n\n'
    book += '[Start the mixed problems](/problems/e2-001) · [Download the engineering draft sources](/downloads)\n\n'
    for filename, slug in SOURCES.items():
        source = style_quick_reference(content[filename]) if slug == 'quick-reference' else content[filename]
        chapter = re.sub(r'^(#{1,5}) ', r'\1# ', source, flags=re.M)
        chapter = style_algebra(site_links(chapter))
        if slug == 'tricks':
            chapter = '<div class="tricks-appendix">\n\n' + chapter + '\n\n</div>\n'
        book += '\n\n' + chapter
    (ROOT / 'site/generated/book.md').write_text(book)
    print(f"Generated {len(SOURCES)} reading pages, {len(index)} practice pages, downloads, and LaTeX.")


if __name__ == "__main__":
    build()
