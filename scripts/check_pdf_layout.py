#!/usr/bin/env python3
"""Check printed folios, worked problems, hint sets, margins and reference pages."""
from pathlib import Path
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

if __name__ == '__main__' and not __package__:
    from build_content import PROBLEM_ID, PROBLEM_SOURCES, ROOT, collect_problems
else:
    from scripts.build_content import PROBLEM_ID, PROBLEM_SOURCES, ROOT, collect_problems

NS = '{http://www.w3.org/1999/xhtml}'


def pages(path):
    xml = subprocess.check_output(['pdftotext', '-bbox', str(path), '-'], text=True)
    # Some TeX font glyphs extract as XML-forbidden control characters.
    xml = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', '', xml)
    return list(ET.fromstring(xml).iter(NS + 'page'))


def check_problems(text_pages, first_folio, groups):
    """Read the printed problem sequence after the reference sheet, including continuations."""
    statements, hints, steps = {}, {}, {}
    active = None
    heading = re.compile(rf'^({PROBLEM_ID}) — (.+)\n(Hints|Problem and worked solution): page (\d+)\.', re.M)
    for folio, page in enumerate(text_pages, first_folio):
        page = re.sub(r'[ \t]+', ' ', page)
        if '??' in page:
            raise ValueError(f'Page {folio}: unresolved page reference')
        # Chapter openings carry the folio at the foot and have no running head.
        opening = page.startswith(('Chapter ', 'Appendix '))
        if opening:
            active = None
            if not page.rstrip().endswith(f'\n{folio}'):
                raise ValueError(f'Page {folio}: incorrect chapter folio')
        entries = list(heading.finditer(page))
        for i, entry in enumerate(entries):
            identifier, title, label, destination = entry.groups()
            source = groups['Problems'].get(identifier)
            if not source or title != source[0]:
                raise ValueError(f'Page {folio}: unknown or mistitled {identifier}')
            if label == 'Hints':
                if len(entries) != 1 or identifier in statements:
                    raise ValueError(f'Page {folio}: duplicate or shared statement for {identifier}')
                active = identifier
                statements[identifier] = (folio, int(destination))
                steps[identifier] = []
                # The engineering sets introduce their variables in the first sentence.
                opening_words = 'Objects and dependencies.'
                if identifier.startswith('E') and opening_words not in source[1]:
                    opening_words = source[1].partition('$')[0].strip()
                pattern = re.escape(opening_words) + r'.+?\nWorked solution\nStep 1 — SETUP'
                if not opening_words or not re.search(pattern, page[entry.end():], re.S):
                    raise ValueError(f'Page {folio}: statement and solution separated for {identifier}')
            else:
                stop = entries[i+1].start() if i+1 < len(entries) else len(page)
                numbers = re.findall(r'^(\d+)\. \S', page[entry.end():stop], re.M)
                if identifier in hints or numbers != ['1', '2', '3']:
                    raise ValueError(f'Page {folio}: duplicate, split or incomplete hints for {identifier}')
                hints[identifier] = (int(destination), folio)
        mark = f' {active}' if active else ''
        if not opening and page.partition('\n')[0] != f'Calculus: A Worked Review{mark} {folio}':
            raise ValueError(f'Page {folio}: incorrect running header{mark}')
        if active:
            steps[active].extend(re.findall(r'^Step (\d+) — ', page, re.M))

    expected = list(groups['Problems'])
    if list(statements) != expected or list(hints) != expected:
        raise ValueError('Printed statements or hints are missing or out of manuscript order')
    for identifier in expected:
        if statements[identifier] != hints[identifier]:
            raise ValueError(f'{identifier}: printed problem/hint pages disagree: '
                             f'{statements[identifier]} versus {hints[identifier]}')
        source = groups['Complete solutions'][identifier][1]
        if steps[identifier] != re.findall(r'^\*\*Step (\d+) — ', source, re.M):
            raise ValueError(f'{identifier}: printed solution steps differ from the manuscript')


def check(book, sheet):
    book_pages, sheet_pages = pages(book), pages(sheet)
    if len(sheet_pages) != 4:
        raise ValueError(f'Quick reference has {len(sheet_pages)} pages; expected four')
    # Source order avoids interleaving raised fractions with nearby step headings.
    raw = subprocess.check_output(['pdftotext', '-raw', str(book), '-'], text=True)
    text_pages = raw.removesuffix('\f').split('\f')
    embedded = [i for i, p in enumerate(text_pages) if re.match(r'Calculus quick reference\s+\d+', p.strip())]
    if len(embedded) != 4 or embedded != list(range(embedded[0], embedded[0]+4)):
        raise ValueError('The main book must contain four consecutive quick-reference pages')
    groups = collect_problems({name: (ROOT / name).read_text() for name in PROBLEM_SOURCES})
    folios = [int(text_pages[i].splitlines()[0].split()[-1]) for i in embedded]
    if folios != list(range(folios[0], folios[0]+4)):
        raise ValueError('The embedded quick-reference folios must be consecutive')
    check_problems(text_pages[embedded[-1]+1:], folios[-1]+1, groups)
    for path, pdf_pages, margin in [(book, book_pages, 66), (sheet, sheet_pages, 29)]:
        for number, page in enumerate(pdf_pages, 1):
            width, height = float(page.attrib['width']), float(page.attrib['height'])
            for word in page.iter(NS + 'word'):
                x1, y1, x2, y2 = (float(word.attrib[k]) for k in ('xMin', 'yMin', 'xMax', 'yMax'))
                page_margin = 29 if path == book and number-1 in embedded else margin
                if x1 < page_margin or x2 > width-page_margin or y1 < 15 or y2 > height-15:
                    raise ValueError(f'{path}, page {number}: text outside printable margins: {word.text!r}')
    # These pairs span the concepts most vulnerable to table/formula separation.
    for first, last in [
        ('Delimiters\n', 'Object type is'),
        ('Object typography\n', 'separate from the bracketed'),
        ('One independent scalar variable', 'constant value'),
        ('Several independent scalar variables', 'appropriate hypotheses'),
        ('Vector and matrix outputs', 'denotes transpose'),
        ('Matrix and tensor inputs', 'variation of the basis'),
        ('5. Change-of-variable notation\n', 'derivative is nonzero'),
        ('7. Labels and color conventions\n', 'stages of the calculation'),
    ]:
        matching = [p for p in text_pages if re.search(r'^' + re.escape(first.strip()) + r'\s*$', p, flags=re.M)]
        if len(matching) != 1 or last not in re.sub(r'\s+', ' ', matching[0]):
            raise ValueError(f'Notation concept split or missing: {first.strip()}')
    print(f"PDF layout: {len(book_pages)} book pages, {len(groups['Problems'])} worked problems with "
          "matching headers, steps and reciprocal hint pages, four standalone and four embedded "
          "reference pages. Margins and notation groups pass.")


if __name__ == '__main__':
    check(*(Path(p) for p in (sys.argv[1:] or ['build/calculus_workbook.pdf', 'build/calculus_quick_reference.pdf'])))
