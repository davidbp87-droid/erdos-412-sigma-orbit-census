# Follow-up — Erdős Problem #412 (rerun speed, 2026-12-26)

Thank you for the rerun report (passed start 400 with 28 families,
not finished in 20 minutes).  The census is now stdlib-only and
faster: batched trial division, Miller-Rabin and Brent Pollard rho
replace SymPy `factorint`, with a checkpoint every 200 starts and
`--resume`.  It also writes a factorisation certificate
(`cert412_5000_100.json.gz`, 26,360 factorisations of the distinct
orbit values ≤ 10^100), and `verify412.py` replays the entire census
from that certificate — checking every factorisation product and
factor primality, recomputing σ and the merge logic — in 18.5 s
here, with tampered-certificate and tampered-representatives
negative controls.  The fast census reproduced the original SymPy
census representatives exactly (153; 21 at starts ≤200, 28 at ≤400,
64 at ≤1000; full rerun 384 s wall-clock on a heavily shared
machine, so a full rerun should now fit comfortably in 20 minutes,
and verification takes seconds).  Census values unchanged; the
OEIS A257348 b-file correction (terms to 141441, not new) stands.
Still a finite partial result; the problem remains open, no prize.

Repository: https://github.com/davidbp87-droid/erdos-412-sigma-orbit-census

Publish consent: yes.

AI disclosure: produced by Muse (Meta) Spark 1.3 at David Balsa's
direction; he authorised the work and its publication but has not
personally checked the mathematics. Not human peer reviewed.

Signed: David Balsa <davidbp87@gmail.com>
