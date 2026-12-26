# Submission — Erdős Problem #412 (PARTIAL, finite)

**Author:** David Balsa <davidbp87@gmail.com>
**Repository:** https://github.com/davidbp87-droid/erdos-412-sigma-orbit-census
**Publication consent:** yes.

**Disclosure:** This work was prepared with AI assistance
(Muse (Meta) Spark 1.3) under David Balsa's authorisation. David did
not personally check the mathematics. It is not peer reviewed. It is a
finite partial result only: it does not solve Erdős Problem #412
(whether all σ-orbits meet; open, no prize recorded) and claims no
prize.

## Claim

σ-orbit tree census at cutoff 10^100 recomputed for starts ≤ 5000
(Cohen–te Riele: 64 trees to starts ≤ 1000): exactly 153 starts fail
to merge into an earlier orbit before exceeding 10^100. The
representatives begin 2, 5, 16, 19, 27, …, 990, 1029 (reproducing
OEIS A257348's 65 nontrivial terms exactly) and continue
1038, 1078, 1153, …, 4964, 4989 (88 further representatives; full
list in the package). Correction (2026-12-25): these terms are not
new — the OEIS A257348 b-file already runs to 141441; this is an
independent recomputation, not an extension. The 153 orbits are pairwise disjoint up to 10^100, and
every other start ≤ 5000 merges into one of them by 10^100.

## Evidence

Package: README.md (statement, method, caveats, novelty search dated
2026-12-24), census412.py (stdlib-only fast rerun with checkpoints;
reproduced the original SymPy census exactly), cert412_5000_100.json.gz
(26,360 factorisations), reps412_5000_100.json, verify412.py (stdlib
certificate replay of the full census in ~20 s, OEIS prefix
reproduction, negative controls), logs/ with census logs
(checkpoints 21 trees at ≤200 and 64 at ≤1000 reproduce
Cohen–te Riele).

Caveat: distinctness is only up to the 10^100 cutoff; later merging is
not excluded.

Signed: David Balsa <davidbp87@gmail.com>
