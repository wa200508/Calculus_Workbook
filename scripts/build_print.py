#!/usr/bin/env python3
"""Make an ordered set of original book pages and separate, answer-free worksheets."""
from dataclasses import dataclass
import json
from pathlib import Path
import re
import subprocess
from zipfile import ZipFile, ZIP_DEFLATED

from pypdf import PdfReader, PdfWriter

if __package__:
    from .build_content import ROOT, PROBLEM_ID, PROBLEM_SOURCES, collect_problems, markdown_to_tex, tex_inline
else:
    from build_content import ROOT, PROBLEM_ID, PROBLEM_SOURCES, collect_problems, markdown_to_tex, tex_inline

BUILD = ROOT / 'build'
PRINT = ROOT / 'site/public/downloads/print'
GENERATED = ROOT / 'site/generated'
SECTIONS = {
    'opening': 'Cover, contents, notation, methods and quick reference',
    'identities': 'Tricks and identities',
    'hints': 'Hints and literature review',
}


@dataclass(frozen=True)
class Part:
    key: str
    start: int  # zero-based, inclusive
    stop: int   # zero-based, exclusive

    @property
    def filename(self):
        return f'{self.start + 1:04d}-{self.key}.pdf'


def book_parts(bookmarks, count, problems):
    """Cut at problem and appendix bookmarks, never at a shared hints page."""
    starts = [('opening', 0)]
    for title, page in bookmarks:
        if title in ('Tricks and identities', 'Hints'):
            starts.append(('identities' if title == 'Tricks and identities' else 'hints', page))
        elif re.match(rf'^{PROBLEM_ID}\b', title):
            key = title.split()[0]
            if key not in problems or title != f'{key} — {problems[key][0]}':
                raise ValueError(f'Unknown or mistitled bookmark {title}')
            starts.append((key, page))
    keys = [key for key, _ in starts]
    if ([key for key in keys if key in problems] != list(problems)
            or [key for key in keys if key in SECTIONS] != list(SECTIONS)
            or keys[-1] != 'hints'):
        raise ValueError('Missing, duplicate or out-of-order book sections')
    parts = []
    for (key, start), (_, stop) in zip(starts, starts[1:] + [('end', count)]):
        if not 0 <= start < stop <= count:
            raise ValueError(f'Invalid or shared starting page for {key}')
        parts.append(Part(key, start, stop))
    return parts


def outline(reader, items):
    for item in items:
        if isinstance(item, list):
            yield from outline(reader, item)
        else:
            yield item.title, reader.get_destination_page_number(item)


def compile_pdf(source):
    subprocess.run(['latexmk', '-pdf', '-interaction=nonstopmode', '-halt-on-error',
                    '-outdir=build', str(source)], cwd=ROOT, check=True,
                   stdout=subprocess.DEVNULL)
    if 'Overfull' in (BUILD / (source.stem + '.log')).read_text(errors='replace'):
        raise ValueError(f'Overfull box in {source.stem}.log')
    return BUILD / (source.stem + '.pdf')


def write_extract(reader, part, path, title):
    writer = PdfWriter()
    # append() keeps links between included pages and omits destinations outside them.
    writer.append(reader, pages=(part.start, part.stop), import_outline=False)
    writer.add_metadata({'/Title': title, '/Author': 'Calculus Workbook contributors',
                         '/Subject': 'CC BY-SA 4.0 · https://creativecommons.org/licenses/by-sa/4.0/'})
    writer.write(path)
    result = PdfReader(path)
    if len(result.pages) != part.stop - part.start:
        raise ValueError(f'Wrong length for {path}')
    for i, page in enumerate(result.pages, part.start):
        original = reader.pages[i]
        if (page.mediabox != original.mediabox or page.cropbox != original.cropbox
                or page.get_contents().get_data() != original.get_contents().get_data()):
            raise ValueError(f'Page {i + 1} changed in {path}')


def worksheet_tex(problems, index, version):
    preamble = (ROOT / 'scripts/worksheet-preamble.tex').read_text().replace('@VERSION@', version)
    lines = [preamble]
    for key, (title, prompt) in problems.items():
        lines.extend([r'\worksheet{' + key + '}{' + tex_inline(title) + '}{' +
                      tex_inline(index[key]['pages']) + '}',
                      markdown_to_tex('# Statement\n\n' + prompt), r'\workspace'])
    return '\n'.join(lines + [r'\end{document}', ''])


def build():
    version = json.loads((ROOT / 'package.json').read_text())['version']
    problems = collect_problems({f: (ROOT / f).read_text() for f in PROBLEM_SOURCES})['Problems']
    BUILD.mkdir(exist_ok=True)
    PRINT.mkdir(parents=True, exist_ok=True)
    book_path = compile_pdf(Path('calculus_workbook.tex'))
    book = PdfReader(book_path)
    parts = book_parts(outline(book, book.outline), len(book.pages), problems)
    labels = book.page_labels
    index = {}
    supplements = []
    with ZipFile(PRINT / 'workbook-in-order.zip', 'w', compression=ZIP_DEFLATED) as bundle:
        for part in parts:
            key = part.key
            if key in problems:
                first, last = labels[part.start], labels[part.stop - 1]
                pages = f'Book page {first}' if first == last else f'Book pages {first}–{last}'
                index[key] = dict(file=part.filename, pages=pages)
                title = f'{key} — {problems[key][0]}'
            else:
                title = SECTIONS[key]
                supplements.append(f'''- <a :href="withBase('/downloads/print/{part.filename}')" download>{title}</a>''')
            path = PRINT / part.filename
            write_extract(book, part, path, title)
            bundle.write(path, path.name)

    source = Path('build/worksheets.tex')
    (ROOT / source).write_text(worksheet_tex(problems, index, version))
    path = compile_pdf(source)
    sheets = PdfReader(path)
    if len(sheets.pages) != len(problems):
        raise ValueError('Each worksheet must fit one page')
    for i, key in enumerate(problems):
        text = sheets.pages[i].extract_text()
        if key not in text or 'Your work' not in text or 'Worked solution' in text:
            raise ValueError(f'Wrong or incomplete worksheet for {key}')
        write_extract(sheets, Part(key, i, i + 1), PRINT / f'{key}-worksheet.pdf',
                      f'{key} — Practice worksheet')
    (PRINT / 'worksheets.pdf').write_bytes(path.read_bytes())
    (PRINT / 'engineering-workbook.pdf').write_bytes(book_path.read_bytes())
    (GENERATED / 'print-index.json').write_text(json.dumps(index, indent=2) + '\n')
    (GENERATED / 'print-sections.inc').write_text('\n'.join(supplements) + '\n')
    print(f'{len(index)} worksheets and {len(parts)} ordered parts cover {len(book.pages)} book pages.')


if __name__ == '__main__':
    build()
