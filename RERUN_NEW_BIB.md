# Re-running the figures against the new bibliography

Working notes for the next run of the figures. Written 2 Dec 2026, from the
state of this repo as committed alongside this file. Delete this file once the
re-run is done.

> **`paper/` is not in this repo.** It's local-only (`.gitignore`), because the
> repo is public. Everything in the first half of this file works from a fresh
> clone: the full `.bib` diff is reproduced below. The **paper-side** steps at
> the end (`gen_bib.py`, `references.bib`, the `.tex` sources) need `paper/`
> copied over from the original machine some other way, e.g. a private repo
> or cloud drive.

## Where things stand

- The pipeline was **last run on 23 June 2026** against `reference_list.txt`
  (287 entries). Everything committed under `data/` and `figures/` matches that
  run: `figure_metrics.json` reports `n_sources: 287`, 8 clusters, modularity
  0.6365, and years 1986–2026.
- `paper/references.bib` was **hand-edited on 28 July 2026**, after that run,
  and now has **286** entries. **That edited `.bib` is the "new bib list".**
  None of its changes have flowed back into `reference_list.txt`, so the
  current figures don't reflect it.
- The data only flows one way:

  ```
  reference_list.txt ──parse_references──▶ data/sources.csv ──acquire_text──▶ data/source_text.csv ──build_figures──▶ figures/
                                                   │
                                                   └──paper/gen_bib.py──▶ paper/references.bib + paper/citekeys.json
  ```

  The `.bib` is a **downstream** product. To re-run the figures against the
  new list, bring `reference_list.txt` into line with the `.bib`. The pipeline
  never reads the `.bib`.
- `paper/citekeys.json` is also stale. It dates from 10 June, before the
  23 June renumbering of `reference_list.txt`, so its `number` field no longer
  points at the right lines. Don't use it to look entries up by number.

## The diff: `references.bib` vs `reference_list.txt`

### 8 entries the `.bib` dropped. Remove these from `reference_list.txt`.

Line numbers are as of this commit. Re-check them, because they shift as you
edit.

| bib key | line | entry |
|---|---|---|
| `busom2019` | 30 | Busom et al. (2019) 'Composing privacy-preserving protocols: a systematic review' |
| `desfontaines2026` | 51 | Desfontaines (2026) 'Auditing privacy-preserving analysis systems…' (blog) |
| `jordon2022b` | 127 | Jordon, Yoon & van der Schaar (2022b) 'Synthetic data generation with differential privacy: a survey' |
| `nationalinstituteofstandards2023` | 177 | NIST (2023) *Guidelines for evaluating differential privacy guarantees* (SP 800-226) |
| `raisaro2023` | 214 | Raisaro et al. (2023) 'SYNDAT…' |
| `schneider2020` | 231 | Schneider (2020) 'Secure computation: from theory to practice' |
| `tribuste2024` | 254 | Tribuste (2024) *GPU-acceleration of the Halo2 zero-knowledge proof system* |
| `wang2019` | 265 | Wang, Wu, Hu & Hu (2019) 'Differential privacy preserving data publishing through context-aware data synthesis' |

Before deleting, confirm each one was meant to leave the survey. The paper
builds `main_complete.tex` with `\nocite{*}` over the whole `.bib`, so a
removal from the `.bib` should mean a deliberate drop, but check. Two look
like **swaps rather than drops**:

- `desfontaines2026` → `desfontaines2024`: both are posts on the same blog.
  The 2026 entry points only at the blog root.
- `wang2019` → `wang2023`: both are synthetic-data papers.

### 6 entries the `.bib` added. Add these to `reference_list.txt`.

These are drafted in the existing Cite Them Right Harvard style from the
`.bib` fields. **Check pages and venues before relying on them.** I've left
out pages wherever the `.bib` didn't give them, rather than guess.

```
Desfontaines, D. (2024) 'What's up with all these large privacy budgets?', Ted is writing things (blog), 22 September. Available at: <https://desfontain.es/blog/large-epsilons.html>
Giomi, M., Boenisch, F., Wehmeyer, C. and Tasnádi, B. (2023) 'A unified framework for quantifying privacy risk in synthetic data', Proceedings on Privacy Enhancing Technologies, 2023(2). doi:10.56553/popets-2023-0055
Hastings, M., Hemenway, B., Noble, D. and Zdancewic, S. (2019) 'SoK: general purpose compilers for secure multi-party computation', in Proceedings of the 2019 IEEE Symposium on Security and Privacy (SP 2019). IEEE, pp. 1220-1237. doi:10.1109/SP.2019.00028
Kifer, D. and Machanavajjhala, A. (2011) 'No free lunch in data privacy', in Proceedings of the 2011 ACM SIGMOD International Conference on Management of Data (SIGMOD '11). New York: ACM, pp. 193-204. doi:10.1145/1989323.1989345
Ma, W., Xiong, Q., Shi, X., Ma, X., Jin, H., Kuang, H., Gao, M., Zhang, Y., Shen, H. and Hu, W. (2023) 'GZKP: a GPU accelerated zero-knowledge proof system', in Proceedings of the 28th ACM International Conference on Architectural Support for Programming Languages and Operating Systems, Volume 2 (ASPLOS 2023). New York: ACM. doi:10.1145/3575693.3575711
Wang, H., Sudalairaj, S., Henning, J., Greenewald, K. and Srivastava, A. (2023) 'Post-processing private synthetic data for improving utility on selected measures', in Advances in Neural Information Processing Systems 36 (NeurIPS 2023). Available at: <https://arxiv.org/abs/2305.15538>
```

Keep the `N. ` numbering prefix that every existing line has. Stable ids are
derived from each entry's content, not its position, so where you insert an
entry doesn't affect the ids.

### Not a real change

- `gim2024` ('Confidential prompting…') appears in the `.bib` but not in
  `citekeys.json`. It is **already in `reference_list.txt`** (line 84). It's
  only missing from `citekeys.json` because that file is stale. Nothing to do.

**Expected result:** 287 − 8 + 6 = **285** sources.

## Running it on the other machine

```bash
git clone git@github.com:j0hn-s/survey-source-visualisation.git
cd survey-source-visualisation
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.lock.txt   # exact versions from the original machine (Python 3.13.3)
```

`requirements.lock.txt` is a `pip freeze` of the original machine's `.venv`.
Its packages were installed on 11 May, before the 23 June run, so they're
almost certainly what produced the current figures. `requirements.txt` only
gives minimum versions, and a different networkx or scikit-learn release can
move Louvain clusters or TF-IDF features. Install the lock file if you want
the new figures to differ only because the bibliography changed. NLTK downloads `punkt_tab`, `stopwords`
and `wordnet` itself on first run, which needs network access.

Then:

1. **Edit `reference_list.txt`**: remove the 8 entries and add the 6 above.
2. **`python -m src.parse_references`**: read the merge report. You should
   see `parsed 285`, `added: 6`, `removed: 8`, and curated rows preserved. If
   it exits with status 2, curation was dropped, so stop and check before
   carrying on.
3. **Curate the 6 new rows** in `data/sources.csv`: publication type and PET
   family tags. See `docs/topic_assignment_guide.md` and
   `docs/data_dictionary.md`. The PET-family breakdown figure uses those tags.
4. **`python -m src.acquire_text --write-cache`**: needs network.
   - **This re-fetches all ~285 sources**, not just the 6 new ones. The
     `.json` cache is written but never read back; only human overrides in
     `data/abstracts_cache/{id}.txt` are read, and none exist right now.
   - Landing pages and APIs drift, so existing sources can come back with
     different text, which can shift clusters. Afterwards, run
     `git diff --stat data/source_text.csv`. If rows for unchanged sources
     moved and you want to isolate the effect of the bibliography change,
     restore those rows from git and keep only the 6 new ones.
   - Coverage was about 88%. Check the `by strategy x status` table it
     prints.
5. **`python -m src.build_figures`**: then check `data/figure_metrics.json`.
   Expect `n_sources: 285`. Cluster count and modularity may move a little.
6. **`python -m pytest tests/`**: no test hardcodes the source count, so a
   failure means something real.
7. **Figure 1** (`python -m src.logic_model_figure`) is a standalone script,
   **not** part of `build_figures`. It doesn't depend on the bibliography, so
   you only need to re-run it if you change it.

## On the paper side, after the figures are rebuilt

- **`paper/gen_bib.py` regenerates `paper/references.bib` and
  `paper/citekeys.json` from `data/sources.csv`, which overwrites the
  28 July hand edits.** Only run it after `reference_list.txt` fully reflects
  the `.bib`, and diff the output against the current `.bib` before keeping
  it. It will at least refresh the stale `citekeys.json`.
- Update any numbers the paper quotes from the old run: 287 sources, ≈88%
  coverage, modularity ≈0.64, cluster count, year range. `paper/README.md`
  also states the reference split (259 / 66 / 287), which will change.
- Copy the new `figures/*.png` across to wherever the paper includes them
  from.
