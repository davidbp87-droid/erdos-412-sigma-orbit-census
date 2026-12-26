#!/usr/bin/env python3
"""Sigma-orbit tree census, starts <= N, cutoff 10^E (stdlib only).

Fast rerun version (2026-12-26): the original SymPy factorint version
took 441 s on the author's machine and did not finish in 20 min on the
reviewer's machine.  This version factors with trial division by
primes <= 10^5 (batched via gcd against chunk products), deterministic
Miller-Rabin bases (first 16 primes; deterministic below 3*10^23,
probabilistic with negligible error above), and Brent's Pollard rho
with a per-integer deterministic seed.  It also writes a factorisation
certificate (cert412_<N>_<E>.json.gz) so verify412.py can replay the
whole census without factoring anything, and checkpoints every 200
starts so an interrupted run can be resumed with --resume.

Usage:
    python3 census412.py 5000 100            # full census + certificate
    python3 census412.py 5000 100 --resume   # resume from checkpoint
Outputs (current directory): reps412_<N>_<E>.json,
cert412_<N>_<E>.json.gz, checkpoint412_<N>_<E>.json (deleted on success
only if --keep-checkpoint is not given; kept by default for audit).
"""
import gzip, json, math, os, random, sys, time

def _primes_upto(n):
    bs = bytearray(b"\x01") * (n + 1); bs[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if bs[i]:
            bs[i*i:n+1:i] = b"\x00" * (((n - i*i) // i) + 1)
    return [i for i in range(n + 1) if bs[i]]

SMALL = _primes_upto(100000)
_CHUNKS = []
for _i in range(0, len(SMALL), 100):
    _prod = 1
    for _q in SMALL[_i:_i+100]:
        _prod *= _q
    _CHUNKS.append((SMALL[_i:_i+100], _prod))
_MR_BASES = SMALL[:16]

def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2; r += 1
    for a in _MR_BASES:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def _pollard(n):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    rng = random.Random(n)  # deterministic per n: reproducible runs
    while True:
        y = rng.randrange(1, n); c = rng.randrange(1, n); m = 128
        g = r = q = 1; x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = math.gcd(q, n); k += m
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = math.gcd(abs(x - ys), n)
        if g != n:
            return g

def _factor_into(n, out):
    if n == 1:
        return
    if is_prime(n):
        out[n] = out.get(n, 0) + 1
        return
    d = _pollard(n)
    _factor_into(d, out); _factor_into(n // d, out)

def factorise(n):
    """Return dict {prime: exponent} for n >= 2."""
    m, fac = n, {}
    for primes, prod in _CHUNKS:
        if m == 1 or primes[0] * primes[0] > m:
            break
        if math.gcd(m, prod) == 1:
            continue
        for p in primes:
            if m % p == 0:
                e = 0
                while m % p == 0:
                    m //= p; e += 1
                fac[p] = e
    if m > 1:
        _factor_into(m, fac)
    return fac

class Sigma:
    def __init__(self):
        self.cache = {}   # n -> sigma(n)
        self.cert = {}    # n -> [[p, e], ...] sorted
    def __call__(self, n):
        v = self.cache.get(n)
        if v is not None:
            return v
        fac = factorise(n)
        s = 1
        for p, e in fac.items():
            s *= (p ** (e + 1) - 1) // (p - 1)
        self.cache[n] = s
        self.cert[n] = [[p, fac[p]] for p in sorted(fac)]
        return s

def census(N, exp, resume=False):
    cutoff = 10 ** exp
    ckpt = f"checkpoint412_{N}_{exp}.json"
    sigma = Sigma(); seen = {}; reps = []; start_from = 2
    if resume and os.path.exists(ckpt):
        with open(ckpt) as f:
            st = json.load(f)
        reps = st["reps"]; start_from = st["next_start"]
        seen = {int(k): v for k, v in st["seen"].items()}
        sigma.cert = {int(k): v for k, v in st["cert"].items()}
        for k, fac in sigma.cert.items():
            s = 1
            for p, e in fac:
                s *= (p ** (e + 1) - 1) // (p - 1)
            sigma.cache[k] = s
        print(f"resumed at start {start_from}, reps {len(reps)}", flush=True)
    t0 = time.time()
    for start in range(start_from, N + 1):
        n, path = start, []
        while True:
            if n in seen:
                rep = seen[n]; break
            if n > cutoff:
                rep = start; reps.append(start); break
            path.append(n)
            n = sigma(n)
        for v in path:
            seen[v] = rep
        if start % 200 == 0:
            print(start, "reps", len(reps), reps, f"{time.time()-t0:.1f}s", flush=True)
            tmp = ckpt + ".tmp"
            with open(tmp, "w") as f:
                json.dump({"next_start": start + 1, "reps": reps,
                           "seen": {str(k): v for k, v in seen.items()},
                           "cert": {str(k): v for k, v in sigma.cert.items()}}, f)
            os.replace(tmp, ckpt)
    print(f"N={N} cutoff=10^{exp} reps={len(reps)} distinct_values={len(seen)} "
          f"time={time.time()-t0:.1f}s")
    print(reps)
    with open(f"reps412_{N}_{exp}.json", "w") as f:
        json.dump(reps, f)
    with gzip.open(f"cert412_{N}_{exp}.json.gz", "wt") as f:
        json.dump({str(k): sigma.cert[k] for k in sorted(sigma.cert)}, f)
    return reps

if __name__ == "__main__":
    N, exp = int(sys.argv[1]), int(sys.argv[2])
    census(N, exp, resume="--resume" in sys.argv)
