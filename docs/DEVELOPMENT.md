# Develop, review, and publish

Use Node.js 22+, Python 3.10+, pnpm 10.11.0 and
[the print tools](#printable-problems). Run `pnpm install --frozen-lockfile`
then `pnpm dev` and open the printed local URL. Theme edits refresh immediately.
After editing a root manuscript file, run `pnpm content` in another terminal;
the server picks up the generated pages.

Run `pnpm check` to exercise the tests, build the production site and verify
internal links, assets, anchors, formula counts, heading placement and practice
controls. Use `pnpm preview` to serve the production output. Inspect changed
equations visually and review the underlying argument. The automated checks
can detect missing formulas but cannot certify mathematical correctness.

The production build allows a 6 GiB Node heap for the expanded single-page book
and its rendered mathematics. This allowance is part of `pnpm build`, so local
checks and GitHub Actions use the same command. It is a heap ceiling rather
than a reservation of that amount of memory.

## One manuscript, two presentations

Root Markdown manuscript files are authoritative. `scripts/build_content.py`
generates reference pages, practice pages with closed hints and solutions, offline
Markdown, and `calculus_workbook.tex`. CHEAT_SHEET.md also generates the online
quick reference and standalone `calculus_quick_reference.tex`; its layout is in
`scripts/quick-reference-preamble.tex`. Both generated `.tex` files remain tracked for
opening in a LaTeX editor. Keep content edits in Markdown and regenerate before
committing. `scripts/book-preamble.tex` controls the typeset layout.

On the electrical engineering branch, `python3 scripts/build_receiver_review.py`
creates and checks `build/receiver_review.pdf` with the twelve E2 problems.
Pass `--all` for `build/engineering_review.pdf` with both E2 and E1.
Each review copy has its own linked contents and page numbers. References
to other chapters retain their IDs as plain text. The excerpts and full
book share the problem, solution and hint generators and the diagrams
in `scripts/receiver-figures.tex`. Check the figure data when editing
a function or a parameter.

The website shell lives in `site/`; styling and navigation are in
`site/.vitepress/`. Generated pages, dependency folders, and build products are
ignored by Git. Avoid committing credentials or local runtime folders.

## Printable problems

GitHub Pages hosts the practice pages and static downloads. Readers need
only a browser. For local development, install the TeX packages used in
`.github/workflows/site.yml`. On Ubuntu with Python in a virtual environment,
run these commands before `pnpm dev` or `pnpm check`.

```sh
sudo apt-get install latexmk lmodern texlive-latex-extra texlive-fonts-recommended poppler-utils
python3 -m pip install -r requirements-print.txt
```

`pnpm content` generates the manuscript and runs `scripts/build_print.py`.
The latter compiles the book and uses its bookmarks to find each statement.
Every problem must begin on its own page. The opening, the intervening
identities appendix and the closing hints and sources are separate files.
Each filename starts with its physical position in the PDF, counting from
the cover. A worksheet points to the printed page numbers instead. The
worksheet compiler receives only the statements and places each on a
single page. Changes to the question, the answer and the layout can all
affect page ranges, so regenerate the set together.

The generator checks the extracted page dimensions and PDF drawing commands
against the book, verifies the worksheet IDs, and creates the ordered ZIP.
The production site check requires the correct two download links on every
problem page. Check the links in a browser as well, including a mobile width.
The numbered set is for print assembly. Links to pages outside an individual
extract require the complete book.

## GitHub connection

The local repository uses `main`, with SSH remote
`git@github.com:wa200508/Calculus_Workbook.git`. Save and push small, tested
checkpoints during development. The initial remote license commit has been
preserved by merging its history. Inspect and reconcile any existing remote history before pushing; do not
force-push over existing work.

Set GitHub **Settings → Pages → Build and deployment → Source: GitHub Actions**.
The `site.yml` workflow builds and deploys through GitHub's Pages artifact/actions,
without a personal access token or hosting secret. The repository name determines
the base path, including account-root Pages repositories. Use `SITE_BASE=/path/`
for another deployment path.

## Two editions on GitHub Pages

The main edition lives at the Pages root. The engineering draft uses
`for-engineers/` beneath that root. Both branches include the same
`site.yml` workflow. A push to `for-engineers` requests a run on `main`
using `workflow_dispatch`. Only `main` publishes to the protected Pages
environment. To refresh both editions manually, run the site workflow on
`main`. Pull requests build both editions for review without deploying.

The workflow builds and checks each branch in a separate job with its own
`SITE_BASE`, search index and PDFs. It publishes the two trees in one Pages
artifact. For a local production preview, set `SITE_BASE` to
`/Calculus_Workbook/` on main and `/Calculus_Workbook/for-engineers/` on
the engineering branch. Serve the two outputs at those paths on one origin.
In single-site development mode, the selector opens the other edition on
GitHub Pages.

The selector retains shared page paths. Engineering-only problems, their
chapter pages and the test stand return to the main practice index. When
adding edition-specific routes, update `site/.vitepress/theme/edition.js`
and run `node --test tests/edition.test.js` on both branches.

The separate `pdf.yml` workflow regenerates the manuscript, installs the TeX
compiler, builds both PDFs, and provides a `calculus-workbook-pdf` artifact
containing the book and four-page companion. Both are attached to
alpha and beta prereleases. The tag must equal `v` followed by the version in
`package.json`. Update that version before regenerating both TeX files and
the site. Verify the title, date, edition labels and release links, then
check both assets after publication. After compiling both PDFs locally, run
`python3 scripts/check_pdf_layout.py`. It uses Poppler to check margins,
reference-sheet length, notation groups, problem and solution order, printed
step numbers, headers and the reciprocal page numbers for all hints. Also
inspect the rendered pages and follow the clickable links in both directions.
See [the reference design](QUICK_REFERENCE_DESIGN.md) for the print criteria.

## Routine work

1. Change the manuscript or website source.
2. Regenerate and review the local site.
3. Run `pnpm check`; inspect the diff, including regenerated LaTeX.
4. Commit a meaningful checkpoint and push it.
5. Review CI and the published site or pull-request artifact.

Keep the lockfile committed and update dependencies deliberately. Track
corrections by problem ID. Include the working folder in an independent backup:
Git saves committed work; the remote saves pushed history.

Codex may require escalation to write `.git` even when manuscript files are
writable. This is a sandbox metadata restriction, not a special Git setup.

Before a milestone release, review mathematics, assumptions, accessibility,
asset licenses, and PDF layout. Continue to label the current book a developing
edition until those reviews are complete.
