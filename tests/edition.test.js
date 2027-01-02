import test from 'node:test'
import assert from 'node:assert/strict'
import { editionTarget } from '../site/.vitepress/theme/edition.js'

const main = '/Calculus_Workbook/'
const engineering = main + 'for-engineers/'
test('shared questions and downloads switch in either direction', () => {
  for (const route of ['practice', 'reference-exercises', 'downloads', 'generated/book',
                       'generated/methods', 'problems/d4-001', 'problems/i2-005']) {
    assert.equal(editionTarget(main, route + '.md', 'for-engineers'), engineering + route + '.html')
    assert.equal(editionTarget(engineering, route + '.md', 'main'), main + route + '.html')
  }
  assert.equal(editionTarget('/', 'index.md', 'for-engineers'), '/for-engineers/')
  assert.equal(editionTarget('/for-engineers/', 'index.md', 'main'), '/')
})
test('engineering-only routes lead to the main problem list', () => {
  for (const path of ['problems/e2-001', 'problems/e1-006', 'test-stand',
                      'generated/receiver', 'generated/engineering']) {
    assert.equal(editionTarget(engineering, path + '.md', 'main', '#hints'), main + 'practice.html')
  }
})
test('preserve common anchors and translate the two collection headings', () => {
  assert.equal(editionTarget(main, 'practice.md', 'for-engineers', '#all-68-mixed-problems'),
    engineering + 'practice.html#all-86-mixed-problems')
  assert.equal(editionTarget(engineering, 'practice.md', 'main', '#all-86-mixed-problems'),
    main + 'practice.html#all-68-mixed-problems')
  assert.equal(editionTarget(engineering, 'downloads.md', 'main', '#print-by-problem'),
    main + 'downloads.html#print-by-problem')
  assert.equal(editionTarget(main, 'problems/i3-007.md', 'for-engineers', '#hints'),
    engineering + 'problems/i3-007.html#hints')
})
