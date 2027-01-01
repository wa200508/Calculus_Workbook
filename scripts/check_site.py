#!/usr/bin/env python3
"""Check internal links, rendered mathematics, and practice disclosures offline."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import json
import os
import re
import sys

if __name__ == '__main__' and not __package__:
    from build_content import SOURCES, collect_problems
else:
    from scripts.build_content import SOURCES, collect_problems

ROOT = Path(__file__).resolve().parents[1]
STEP_CLASSES = {'algebra-step', 'domain-step', 'choice-step', 'trick-step'}


def formula_count(markdown):
    """One MathJax container per inline formula or multiline display."""
    return len(re.findall(r'^\$\$\n.*?^\$\$$|\$[^\n$]+\$', markdown, re.M | re.S))


def expected_math():
    # Compare against the manuscript, before either the generator or Markdown
    # tables can swallow an expression containing an absolute-value bar.
    texts = {name: (ROOT / name).read_text() for name in SOURCES}
    counts = {f'generated/{slug}.html': formula_count(texts[name])
              for name, slug in SOURCES.items()}
    counts['generated/book.html'] = sum(counts.values())
    groups = collect_problems(texts)
    for identifier, (title, prompt) in groups['Problems'].items():
        hints = groups['Hint ladders'][identifier][1]
        solution = groups['Complete solutions'][identifier][1]
        counts[f'problems/{identifier.lower()}.html'] = sum(
            formula_count(part) for part in (title, prompt, hints, solution))
    return counts


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.ids, self.math_count, self.errors = [], set(), 0, []
        self._step_stack = []
        self.panels = []
        self.downloads = set()
        self._panel = None
        self._in_summary = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        if tag == 'a' and attrs.get('href'):
            self.links.append(attrs['href'])
            if 'download' in attrs:
                self.downloads.add(attrs['href'])
        if tag in ('script', 'img') and attrs.get('src'):
            self.links.append(attrs['src'])
        if tag == 'link' and attrs.get('rel') in ('stylesheet', 'modulepreload'):
            self.links.append(attrs['href'])
        if tag == 'mjx-container':
            self.math_count += 1
            if self._panel is not None and not self._in_summary:
                self._panel['populated'] = True
        if attrs.get('data-mml-node') == 'merror' or tag == 'mjx-merror':
            self.errors.append('MathJax reported an invalid equation')
        if tag == 'div':
            self._step_stack.append(bool(STEP_CLASSES.intersection(attrs.get('class', '').split())))
        elif tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6') and any(self._step_stack):
            self.errors.append(f'Heading {attrs.get("id", tag)} inside a styled calculation step')
        elif tag == 'details':
            if self._panel is not None:
                self.errors.append('Nested practice disclosures')
            self._panel = dict(label='', opened='open' in attrs, populated=False,
                               solution='solution' in attrs.get('class', '').split())
        elif tag == 'summary':
            self._in_summary = True

    def handle_data(self, data):
        if self._panel is not None and data.strip():
            if self._in_summary:
                self._panel['label'] += data.strip()
            else:
                self._panel['populated'] = True

    def handle_endtag(self, tag):
        if tag == 'div' and self._step_stack:
            self._step_stack.pop()
        elif tag == 'summary':
            self._in_summary = False
        elif tag == 'details' and self._panel is not None:
            self.panels.append(self._panel)
            self._panel = None

    def check_print_links(self, identifier, base, filename):
        for asset in (identifier + '-worksheet.pdf', filename):
            if f'{base}downloads/print/{asset}' not in self.downloads:
                self.errors.append(f'Missing download for {identifier}: {asset}')

    def check_content(self, expected, practice=False):
        if self.math_count != expected:
            self.errors.append(f'Expected {expected} rendered formulas, found {self.math_count}')
        if practice:
            labels = [panel['label'] for panel in self.panels]
            solutions = [panel['solution'] for panel in self.panels]
            if (solutions != [False, False, False, True]
                    or labels[:3] != ['Hint 1', 'Hint 2', 'Hint 3']
                    or 'solution' not in labels[3].lower()):
                self.errors.append(f'Expected three hints and a solution, found {labels}')
            for panel in self.panels:
                if panel['opened'] or not panel['populated']:
                    self.errors.append(f'{panel["label"]} must be closed and have content')


def check(dist, base='/'):
    pages = {}
    for path in dist.rglob('*.html'):
        page = Page()
        page.feed(path.read_text())
        page.close()
        pages[path.resolve()] = page
    if not pages:
        raise ValueError('No built HTML pages found')
    errors = []
    index = json.loads((ROOT / 'site/generated/print-index.json').read_text())
    for name, expected in expected_math().items():
        page = pages.get((dist / name).resolve())
        if page is None:
            errors.append(f'{name}: missing manuscript page')
        else:
            practice = name.startswith('problems/')
            page.check_content(expected, practice=practice)
            if practice:
                key = Path(name).stem.upper()
                page.check_print_links(key, base, index[key]['file'])
    for path, page in pages.items():
        errors.extend(f'{path.relative_to(dist.resolve())}: {error}' for error in page.errors)
        for link in page.links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            target = unquote(url.path)
            if target.startswith('/'):
                if not target.startswith(base):
                    errors.append(f'{path.name}: link ignores deployment base: {link}')
                    continue
                destination = dist / target[len(base):]
            else:
                destination = path.parent / target if target else path
            if destination.is_dir():
                destination /= 'index.html'
            if not destination.exists() and not destination.suffix:
                destination = destination.with_suffix('.html')
            destination = destination.resolve()
            if not destination.exists():
                errors.append(f'{path.name}: missing internal target {link}')
            elif url.fragment and destination in pages and unquote(url.fragment) not in pages[destination].ids:
                errors.append(f'{path.name}: missing anchor {link}')
    if errors:
        raise ValueError('\n'.join(sorted(set(errors))))
    return len(pages), sum(page.math_count for page in pages.values())


if __name__ == '__main__':
    base = os.environ.get('SITE_BASE', '/')
    try:
        count, equations = check(ROOT / 'site/.vitepress/dist', base)
    except ValueError as error:
        print(error, file=sys.stderr); sys.exit(1)
    print(f'Checked {count} HTML pages, internal links/assets, and {equations} rendered math expressions.')
