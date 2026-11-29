# Packing Median

**Sharp Linear-Potential Bounds and Free-Center Distance Sums for Separated Planar Points**

Research draft dated November 29, 2026. English translation of the Chinese short note, with the same mathematical results and full analytic proofs.

Read the **[English paper (PDF)](paper/packing-median-en.pdf)** or the **[Chinese paper (PDF)](paper/packing-median-zh.pdf)**.

## The problem

Choose both $m$ planar demand points and $s$ centers freely, subject to pairwise separation of the demand points by at least one. Minimize the sum of distances from each demand point to its nearest center:

$$
F(m,s)=\inf_{A,B}\sum_{i=1}^m\min_{1\le j\le s}\lVert A_i-B_j\rVert,
\qquad \lVert A_i-A_j\rVert\ge1\quad(i\ne j).
$$

The demand points are variables, so this differs from the usual problem with a given set of demand points.

## Results proved in the note

- **Five-point disk lemma:** five separated points in a closed unit disk have total distance at least four from its center. The center together with the vertices of a square inscribed in the unit circle attains equality.
- **Sharp linear-potential bound:** for every separated finite set and every planar point $P$,

  $$\sum_i(1-\lVert A_i-P\rVert)_+\le3-\sqrt3.$$

- **Exact free-center costs:** $F(m,s)=0$ for $m\le s$. In the remaining range $m\le4s$,

  $$F(m,s)=\sqrt3\left\lfloor\frac{m-s}{2}\right\rfloor+((m-s)\bmod2),\qquad s\le m\le3s,$$

  $$F(m,s)=m-3s+s\sqrt3,\qquad3s\le m\le4s.$$

  The first formula also holds at $m=3s+1$.
- **Optimal cluster sizes and stability:** the paper classifies all optimal cluster-size patterns and quantifies the cost of empty clusters and clusters outside the optimal size range.

The proof also establishes $f(5)>2+\sqrt3$ for $f(k)=F(k,1)$. It does **not** determine the exact value of $f(5)$ or the full regime $m>4s$.

## Literature and priority status

Distance-sum packing problems and Blichfeldt's radial-gauge method have established antecedents. This repository does not claim to introduce those subjects. In particular, Ruda's earlier work defines a free-reference-point distance sum, while Temesvari's 1974 paper concerns sums of all pairwise distance powers.

The targeted literature search has not identified a direct prior source for the specific five-point disk lemma, the sharp constant above, or the stated free-center formulas. **First-discovery status has not been confirmed.** The search is not exhaustive. Important remaining gaps include the complete 1993 Blichfeldt paper, Horvath's 1969 paper, and full MathSciNet/zbMATH coverage.

See the [English priority notes](docs/priority-notes-en.txt), [Chinese audit](docs/priority-audit-zh.pdf), and [search evidence](docs/priority-evidence.json). The evidence record describes the search before this repository was published; its statement that no publication had occurred refers to that earlier search stage.

## Files

| Location | Contents |
| --- | --- |
| `paper/packing-median-en.pdf` | English research note |
| `paper/packing-median-en.tex` | English LaTeX source |
| `paper/packing-median-zh.pdf` | Chinese short note |
| `paper/packing-median-zh.tex` | Chinese LaTeX source |
| `docs/` | Literature comparison and bounded priority audit |
| `verification/verify_results.py` | Exact finite arithmetic checks and symbolic identities |
| `verification/verification-results.json` | Recorded verification output |

## Build and verify

The English PDF can be built with [Tectonic](https://tectonic-typesetting.github.io/):

```sh
tectonic paper/packing-median-en.tex
```

Alternatively, use a current LaTeX distribution and run `pdflatex` twice on the English source. The Chinese source targets XeLaTeX with `ctex`; its checked-in PDF was rendered separately and need not have identical pagination to a fresh TeX build.

For the finite checks, use Python 3 and install SymPy:

```sh
python -m pip install -r verification/requirements.txt
python verification/verify_results.py
```

The script checks 3,320 finite dynamic-programming cases in exact arithmetic in $\mathbb Z[\sqrt3]$, 4,133 lower-range cluster-count patterns, 1,088 upper-range patterns, and three symbolic identities. These checks support the analytic argument; they are not a replacement for the geometric proofs, independent peer review, or formal proof verification.

The English PDF was compiled with Tectonic 0.17.0 and visually inspected. The finite checks were run with SymPy 1.11.1. The analytic proof and priority status remain open to independent scholarly review.

SHA-256 checksums of the published files are recorded in [the publication manifest](publication-manifest.json).
