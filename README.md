# phd-research

Research material from my PhD work, gathered in one repository. Each top-level directory is a
separate project that used to live in its own repository and was brought in with `git subtree`
as one squashed commit, so its earlier history is in the original repository, not here.

| Directory | What it is | Built with |
|---|---|---|
| [`biblatex2qmd/`](biblatex2qmd/) | A Python package that reads a BibLaTeX file and writes one Markdown file per entry plus a combined corpus file. Published on PyPI as `biblatex2qmd`. | Python, hatchling |
| [`lss_greenbelt/`](lss_greenbelt/) | The report for the Lean Six Sigma Green Belt practice assignment, one chapter per DMAIC phase plus cost, study load, dataset and analyses. | Quarto |
| [`yr2_website/`](yr2_website/) | The second-year website, "BPM4RC": the systematic literature review (`slr/`), the pilot case (`pilot/`), the literature searches (`searches/`) and the abstracts corpus (`abstracts/`). Each part is its own Quarto project. | Quarto, Python |

Each project has its own README with more detail.

## Working with it

`biblatex2qmd`:

```bash
cd biblatex2qmd
pip install -e '.[dev]'
pytest
```

The Quarto projects render from their own directory, for example:

```bash
cd lss_greenbelt
quarto render
```

`yr2_website` and each of its parts (`slr/`, `pilot/`, `searches/`, `abstracts/`) have their own
`_quarto.yml`, so render them one at a time.

## Repository

- There are no CI workflows and no tests run on pull requests. GitHub code scanning (CodeQL,
  default setup) analyses the Python and JavaScript, and Dependabot checks the Python dependencies of `biblatex2qmd` weekly
  ([`.github/dependabot.yml`](.github/dependabot.yml)).
- Licences differ per project: `biblatex2qmd` and `yr2_website/slr` are MIT; `yr2_website` and
  `yr2_website/abstracts` are CC BY 4.0. See the `LICENSE` file in each directory.
- Security problems: see [SECURITY.md](SECURITY.md). Do not open a public issue for them.
