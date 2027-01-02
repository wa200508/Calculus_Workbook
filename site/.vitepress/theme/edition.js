// The two sites are separate VitePress apps. Switch with a full document load.
export function editionTarget(base, relativePath, target, hash = '') {
  const root = base.replace(/for-engineers\/$/, '')
  const engineers = target === 'for-engineers'
  const prefix = engineers ? root + 'for-engineers/' : root
  if (relativePath === 'index.md') return prefix
  if (!engineers && /^(?:problems\/e\d+-|generated\/(?:receiver|engineering)\.md$|test-stand\.md$)/.test(relativePath)) {
    return prefix + 'practice.html'
  }
  const path = relativePath.replace(/\.md$/, '.html')
  // Only carry anchors that identify the same material in both editions.
  if (path === 'practice.html' && /^#all-\d+-mixed-problems$/.test(hash)) {
    hash = engineers ? '#all-86-mixed-problems' : '#all-68-mixed-problems'
  } else if (!/^(?:problems\/[di]\d+-\d+\.html|reference-exercises\.html)$/.test(path)
             && hash !== '#print-by-problem') {
    hash = ''
  }
  return prefix + path + hash
}
