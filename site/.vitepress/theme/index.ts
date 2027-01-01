import DefaultTheme from 'vitepress/theme'
import { h } from 'vue'
import EditionNotice from './EditionNotice.vue'
import ProblemDownloads from './ProblemDownloads.vue'
import './custom.css'
export default {
  extends: DefaultTheme,
  enhanceApp({ app }) {
    app.component('ProblemDownloads', ProblemDownloads)
  },
  Layout: () => h(DefaultTheme.Layout, null, {
    'doc-before': () => h(EditionNotice),
    'home-hero-info-before': () => h(EditionNotice)
  })
}
