"""Regression checks for the printed reading path, using small Poppler text fixtures."""
import unittest

from scripts.check_pdf_layout import check_problems


class PrintTests(unittest.TestCase):
    def setUp(self):
        self.groups = {
            'Problems': {'D4-001': ('A variable power', '')},
            'Complete solutions': {'D4-001': ('', '**Step 1 — SETUP.**\n**Step 2 — CHECK.**')},
        }
        self.pages = [
            'Chapter 3\nD4-001 — A variable power\nHints: page 87.\n'
            'Objects and dependencies. Find the slope.\nWorked solution\nStep 1 — SETUP.\n85\n',
            'Calculus: A Worked Review D4-001 86\nStep 2 — CHECK.\n',
            'Appendix F\nHints\nD4-001 — A variable power\nProblem and worked solution: page 85.\n'
            '1. Domain\n2. Rewrite\n3. Differentiate\n87\n',
        ]

    def test_reciprocal_folios_with_continuation(self):
        check_problems(self.pages, 85, self.groups)

    def test_statement_that_introduces_variables_directly(self):
        groups = {'Problems': {'E2-001': ('A variable power', 'For real $x$, find the slope.')},
                  'Complete solutions': {'E2-001': self.groups['Complete solutions']['D4-001']}}
        pages = [p.replace('D4-001', 'E2-001').replace('Objects and dependencies.', 'For real x,')
                 for p in self.pages]
        check_problems(pages, 85, groups)
        with self.assertRaisesRegex(ValueError, 'statement and solution separated'):
            check_problems([pages[0].replace('For real x,', ''), *pages[1:]], 85, groups)

    def test_rendered_reading_path_regressions(self):
        for index, before, after in [
            (0, 'page 87.', 'page 86.'),
            (2, 'page 85.', 'page 86.'),
            (0, 'page 87.', 'page ??.'),
            (0, 'Worked solution', ''),
            (1, 'D4-001', 'D4-002'),
            (1, 'Step 2', 'Step 3'),
            (2, '3. Differentiate', ''),
            (2, 'A variable power', 'A different title'),
            (2, 'D4-001', 'D4-002'),
        ]:
            with self.subTest(page=index, before=before, after=after):
                pages = self.pages.copy()
                pages[index] = pages[index].replace(before, after)
                with self.assertRaises(ValueError):
                    check_problems(pages, 85, self.groups)
