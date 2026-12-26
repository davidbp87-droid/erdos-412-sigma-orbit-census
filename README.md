# Erdős Problem #412 — σ-orbit tree census to starts ≤ 5000, cutoff 10^100

**Update (2026-12-26, reviewer rerun):** the full rerun did not finish
in 20 minutes on the reviewer's machine with the original SymPy
version.  `census412.py` is now stdlib-only and much faster (batched
trial division, Miller-Rabin, Brent Pollard rho; checkpoints every
200 starts, `--resume` to continue), and ships a factorisation
certificate `cert412_5000_100.json.gz` (26,360 factorisations) so
`verify412.py` replays the entire census without factoring anything
(18.5 s here).  The fast census reproduced the original SymPy census
representatives exactly (153; checkpoints 21 at starts <=200, 28 at
<=400, 64 at <=1000); full fast rerun 384 s wall-clock on a heavily
shared machine.  Census values unchanged.

**Correction (2026-12-25):** the OEIS A257348 b-file already lists
terms to 141441, so the representatives to 5000 below are **not new
terms** and do not extend OEIS. This package is an independent
recomputation / exposition of the census at cutoff 10^100. The
hard-coded output path in `census412.py` (which stopped a fresh run
at start 200 outside the original workspace) has been fixed to write
in the current directory.

**Outcome class:** finite partial result. The problem remains open.
**Prize:** none recorded (checked 2026-12-24).

## Statement

Let σ(n) be the sum-of-divisors function. Is it true that for every
m, n ≥ 2 there exist i, j with σ^i(m) = σ^j(n) — i.e. do all σ-orbits
eventually meet? (erdosproblems.com/412, open; van Wijngaarden's
conjecture via Erdős.) Cohen and te Riele (1996) found 21 distinct
orbit trees for starts ≤ 200, distinct through first terms exceeding
10^200, and 64 trees for starts ≤ 1000 with cutoff 10^100. OEIS
A257348 lists conjectural family minima through 1029 on its list page
(66 terms including 1), and its b-file already runs to 141441
(correction, 2026-12-25), well beyond the starts ≤ 5000 recomputed
here. The July 2026 Erdős Problem a Day working report
extended the 2-versus-5 orbit separation to 10^342 but not the
broader tree census.

## Result

**Theorem (exact finite census).** Iterate σ from each start
2 ≤ s ≤ 5000 until the value exceeds 10^100 or meets a value already
seen from a smaller start. Exactly **153** starts fail to merge before
the cutoff; they are listed in `reps412_5000_100.json` and in
`logs/run412_5000.log`. The first 65 reproduce OEIS A257348 exactly
(2, 5, 16, …, 990, 1029); the remaining 88 representatives,
1038, 1078, 1153, …, 4964, 4989, are likewise already in the OEIS
A257348 b-file (which runs to 141441) and are **not** new terms: this
is an independent recomputation, not an extension of the table. Checkpoints:
starts ≤ 200 → 21 trees (Cohen–te Riele), ≤ 1000 → 64 trees
(Cohen–te Riele cutoff count), ≤ 2000 → 91, ≤ 5000 → 153.

Equivalently: the σ-orbits of these 153 starts are pairwise disjoint
up to values ≤ 10^100 (any common value ≤ 10^100 would have been
seen), and every other start ≤ 5000 merges into one of them at a
value ≤ 10^100.

## Method

`census412.py` (stdlib only): for each start in increasing order,
iterate σ until exceeding 10^100 or hitting a previously seen value;
record the representative for every value on the path.  Factorisation
by batched trial division (primes ≤ 10^5 via gcd against chunk
products), Miller-Rabin (first 16 prime bases; deterministic below
3·10^23) and Brent's Pollard rho with per-integer deterministic seed;
σ memoised; checkpoint every 200 starts (`--resume`).  The original
SymPy `factorint` version took 441 s here and >20 min on the
reviewer's machine; the stdlib version reproduced its representatives
exactly in 384 s wall-clock under heavy shared load, and writes the
factorisation certificate below.  σ(n) > n for n ≥ 2, so orbits are
strictly increasing and the seen-value test is exact for common
values ≤ cutoff.

## Verification

`verify412.py` (stdlib, 18.5 s here): replays the whole census from
`cert412_5000_100.json.gz` — checks every one of the 26,360
factorisations (product and primality of each factor), recomputes σ,
replays the merge logic for starts 2..5000, and compares with
`reps412_5000_100.json`; σ spot values by trial division; negative
controls σ(2)=3 (orbits of 2 and 3 do meet), tampered factorisation
and tampered representative list (both rejected); exact reproduction
of the 65-term OEIS A257348 prefix and both Cohen–te Riele counts
(21 at ≤200, 64 at ≤1000).  Two independent implementations (original
SymPy census and stdlib census + certificate replay) agree on all
153 representatives.

## Caveats

- Finite cutoff statement only: trees distinct up to 10^100 may merge
  later; nothing here proves or disproves that all orbits meet.
- Primality of certificate factors above 3·10^23 rests on
  Miller-Rabin with 16 prime bases (error negligible; deterministic
  below that bound); σ values are exact given the factorisations,
  whose products are checked exactly.
- No novelty is claimed for the terms: the OEIS A257348 b-file
  already runs to 141441 (correction, 2026-12-25); the original
  search checked only the list page, which ends at 1029.

## Novelty search (2026-12-24)

Searched Erdős Problem a Day (July 2026 working report; December 2026
submissions concern density-one prime collisions, not tree census),
erdosproblems.com/412, OEIS A257348 (list page, 66 terms to 1029),
and Zenodo/DataCite by problem number. That search missed the OEIS
b-file: A257348 already lists terms to 141441, so the census to
starts ≤ 5000 is not new (correction, 2026-12-25).

## Reproduce

    python3 verify412.py             # stdlib only; certificate replay, ~20 s
    python3 census412.py 5000 100    # stdlib only; full rerun + certificate
    python3 census412.py 5000 100 --resume   # resume from checkpoint

Prepared with AI assistance (Muse (Meta) Spark 1.3) under David
Balsa's authorisation; David did not personally check the mathematics.
Not peer reviewed.
