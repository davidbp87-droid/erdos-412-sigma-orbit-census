# Follow-up — Erdős Problem #412 (correction, 2026-12-25)

Thank you for the review. Corrected as indicated: the OEIS A257348
b-file already lists terms to 141441, so our representatives to
starts ≤ 5000 are not new and no longer presented as extending the
table; the package is an independent recomputation at cutoff 10^100.
The hard-coded output path in `census412.py`, which stopped a fresh
run at start 200 outside the original workspace, is fixed to write
in the current directory, and a fresh run past start 200 was checked.
The census values themselves are unchanged.

Repository: https://github.com/davidbp87-droid/erdos-412-sigma-orbit-census

Publish consent: yes.

AI disclosure: produced by Muse (Meta) Spark 1.3 at David Balsa's
direction; he authorised the work and its publication but has not
personally checked the mathematics. Not human peer reviewed.

Signed: David Balsa <davidbp87@gmail.com>
