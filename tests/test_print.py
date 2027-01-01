"""Book assembly and worksheet regressions."""
import unittest
from scripts.build_print import book_parts, worksheet_tex
from scripts.check_site import Page


class PrintDownloads(unittest.TestCase):
    prompts = {'D4-001': ('First', 'Calculate $x$.'),
               'I1-001': ('Second', 'Integrate $y$.')}
    outline = [('Methods', 1), ('D4-001 — First', 2), ('Application references', 4),
               ('Tricks and identities', 5), ('I1-001 — Second', 7), ('Hints', 8),
               ('Literature review and notation decisions', 9)]

    def test_complete_order_with_intervening_appendix(self):
        parts = book_parts(self.outline, 10, self.prompts)
        self.assertEqual([p.filename for p in parts], [
            '0001-opening.pdf', '0003-D4-001.pdf', '0006-identities.pdf',
            '0008-I1-001.pdf', '0009-hints.pdf'])
        self.assertEqual([n for p in parts for n in range(p.start, p.stop)], list(range(10)))

    def test_engineering_bookmarks_start_their_own_extracts(self):
        prompts = {'E2-001': ('Receiver', 'Match.'), 'E1-001': ('Stand', 'Measure.'),
                   **self.prompts}
        outline = [('E2-001 — Receiver', 1), ('E1-001 — Stand', 2)]
        outline.extend((title, page + 1) for title, page in self.outline[1:])
        parts = book_parts(outline, 11, prompts)
        self.assertEqual([part.filename for part in parts[:4]], [
            '0001-opening.pdf', '0002-E2-001.pdf', '0003-E1-001.pdf', '0004-D4-001.pdf'])

    def test_split_rejects_missing_duplicate_mistitled_and_shared_pages(self):
        for n, new in [(1, []), (1, [self.outline[1]] * 2), (3, []),
                       (4, [('I1-001 — Wrong', 7)]), (4, [('I1-001 — Second', 5)])]:
            with self.subTest(index=n, replacement=new), self.assertRaises(ValueError):
                book_parts(self.outline[:n] + new + self.outline[n+1:], 10, self.prompts)

    def test_statements_only(self):
        index = {key: {'pages': 'Book pages 5–6'} for key in self.prompts}
        source = worksheet_tex(self.prompts, index, '1.2.3')
        self.assertIn('Engineering draft', source)
        self.assertIn('Based on v1.2.3', source)
        self.assertEqual(source.count(r'\worksheet{'), 2)
        self.assertIn(r'Calculate \(x\).', source)
        self.assertIn(r'Integrate \(y\).', source)
        self.assertNotIn('Worked solution', source)

    def test_problem_requires_both_correct_downloads(self):
        page = Page()
        page.feed('<a href="/base/downloads/print/D4-001-worksheet.pdf" download>Worksheet</a>'
                  '<a href="/base/downloads/print/0030-D4-001.pdf" download="">Book</a>')
        page.check_print_links('D4-001', '/base/', '0030-D4-001.pdf')
        self.assertFalse(page.errors)
        page.check_print_links('D4-002', '/base/', '0032-D4-002.pdf')
        self.assertTrue(page.errors)
