"""Regression checks for silent Markdown and disclosure rendering failures."""
import unittest

from scripts.check_site import Page, expected_math, formula_count


def parse(html):
    page = Page()
    page.feed(html)
    page.close()
    return page


class SiteTests(unittest.TestCase):
    def test_missing_table_math_without_a_mathjax_error(self):
        # In the unescaped version of the methods table, Markdown treated
        # each absolute-value bar as a cell boundary before MathJax ran.
        for primitive in (r'\int (1/x)\,dx=\ln|x|+C',
                          r'\int\tan(x)\,dx=-\ln|\cos(x)|+C'):
            with self.subTest(primitive=primitive):
                expected = formula_count(f'| $q(x)$ | ${primitive}$ | $x$ |')
                self.assertEqual(expected, 3)
                formula = '<td><mjx-container></mjx-container></td>'
                correct = parse('<tr>' + formula * 3 + '</tr>')
                correct.check_content(expected)
                self.assertFalse(correct.errors)
                broken = parse('<tr>' + formula + r'<td>$\int...</td><td>x</td></tr>')
                broken.check_content(expected)
                self.assertIn('Expected 3 rendered formulas, found 1', broken.errors)

    def test_source_counts_include_full_book_and_individual_practice(self):
        self.assertEqual(formula_count('$x$ and $y$\n\n$$\nx+y\n=2\n$$\n'), 3)
        counts = expected_math()
        book = counts.pop('generated/book.html')
        chapters = [n for name, n in counts.items() if name.startswith('generated/')]
        self.assertEqual(len(chapters), 16)
        self.assertEqual(sum(chapters), book)
        exercises = [n for name, n in counts.items() if name.startswith('problems/')]
        self.assertEqual(len(exercises), 110)
        self.assertTrue(all(exercises))

    def test_next_heading_must_be_outside_the_styled_step(self):
        block = '<div class="algebra-step"><div>Calculation</div>'
        heading = '<h3 id="d4-013-1">D4-013</h3>'
        self.assertFalse(parse(block + '</div>' + heading).errors)
        self.assertTrue(parse(block + heading + '</div>').errors)

    def test_each_disclosure_is_labeled_populated_and_initially_closed(self):
        html = ''.join(f'<details><summary>Hint {n}</summary><p>Text</p></details>'
                       for n in range(1, 4))
        html += '<details class="solution"><summary>Worked solution</summary>Text</details>'
        page = parse(html)
        page.check_content(0, practice=True)
        self.assertFalse(page.errors)
        for broken in (html.replace('Hint 2', 'Hint 1'), html.replace('Text', '', 1),
                       html.replace('<details>', '<details open="false">', 1),
                       html.replace('class="solution"', ''), html[:html.rfind('<details')]):
            with self.subTest(html=broken):
                page = parse(broken)
                page.check_content(0, practice=True)
                self.assertTrue(page.errors)
