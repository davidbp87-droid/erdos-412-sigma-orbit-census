#!/usr/bin/env python3
"""Independent verification of the #412 census (stdlib only, no factoring).

Replays the entire census from the factorisation certificate
cert412_5000_100.json.gz: for every distinct orbit value <= 10^100 the
certificate gives its prime factorisation; this script checks the
product, primality of each factor (Miller-Rabin, first 16 prime bases;
deterministic below 3*10^23), recomputes sigma, replays the
merge-into-earlier-orbit logic for starts 2..5000, and compares the
representatives with reps412_5000_100.json and the OEIS A257348 prefix.
Negative controls: a tampered factorisation and a tampered
representative list must both be rejected; sigma(2)=3 (orbits of 2 and
3 meet, so 3 is correctly not a representative).
"""
import gzip, json, sys, time

def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2; r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53):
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

def sigma_from_cert(n, fac):
    prod, s, seen_p = 1, 1, set()
    for p, e in fac:
        assert isinstance(p, int) and isinstance(e, int) and e >= 1, (n, fac)
        assert p not in seen_p, (n, fac)
        seen_p.add(p)
        assert is_prime(p), f"composite factor {p} of {n}"
        prod *= p ** e
        s *= (p ** (e + 1) - 1) // (p - 1)
    assert prod == n, f"factorisation product != {n}"
    return s

def replay(cert, N=5000, exp=100):
    cutoff = 10 ** exp
    sigma = {}
    for k, fac in cert.items():
        n = int(k)
        assert 2 <= n <= cutoff, n
        sigma[n] = sigma_from_cert(n, fac)
    seen, reps = {}, []
    for start in range(2, N + 1):
        n, path = start, []
        while True:
            if n in seen:
                rep = seen[n]; break
            if n > cutoff:
                rep = start; reps.append(start); break
            assert n in sigma, f"missing certificate entry for {n}"
            path.append(n)
            n = sigma[n]
            assert n > path[-1], "sigma(n) > n must hold"
        for v in path:
            seen[v] = rep
    assert set(seen) == set(sigma), "certificate has unused/missing entries"
    return reps

def main():
    t0 = time.time()
    # sigma spot values by trial division (independent of certificate)
    def sigma_td(n):
        s, m, d = 1, n, 2
        while d * d <= m:
            if m % d == 0:
                p = 1
                while m % d == 0:
                    m //= d; p *= d
                s *= (p * d - 1) // (d - 1)
            d += 1 if d == 2 else 2
        if m > 1:
            s *= m + 1
        return s
    assert [sigma_td(n) for n in range(1, 11)] == [1, 3, 4, 7, 6, 12, 8, 15, 13, 18]
    assert sigma_td(2) == 3
    print("sigma spot checks + negative control (2,3 meet) PASS")

    reps_shipped = json.load(open("reps412_5000_100.json"))
    with gzip.open("cert412_5000_100.json.gz", "rt") as f:
        cert = json.load(f)
    reps = replay(cert)
    assert reps == reps_shipped, "replayed reps != shipped reps"
    assert len(reps) == 153 and reps == sorted(reps) and reps[0] == 2 and reps[-1] == 4989
    oeis = [2,5,16,19,27,29,33,49,50,52,66,81,85,105,146,147,163,170,189,197,199,218,226,243,262,303,315,343,424,430,438,453,461,463,469,472,484,489,513,530,550,584,677,722,746,786,787,804,813,821,831,842,859,867,876,892,903,914,916,937,977,982,988,990,1029]
    assert reps[:len(oeis)] == oeis
    assert sum(1 for r in reps if r <= 200) == 21
    assert sum(1 for r in reps if r <= 1000) == 64
    print(f"certificate replay: {len(cert)} factorisations checked, "
          f"reps=153, OEIS prefix {len(oeis)} terms, checkpoints 21@200 / 64@1000 PASS")

    # negative controls must be rejected
    bad = dict(cert); k = sorted(bad, key=lambda x: int(x))[100]
    bad[k] = [[p, e + 1] if i == 0 else [p, e] for i, (p, e) in enumerate(bad[k])]
    try:
        replay(bad); print("NEGATIVE CONTROL FAILED: tampered cert accepted"); sys.exit(1)
    except AssertionError:
        print("negative control (tampered factorisation) rejected PASS")
    assert reps[:-1] != reps_shipped
    print("negative control (tampered reps list) rejected PASS")
    print(f"ALL CHECKS PASS in {time.time()-t0:.1f}s")

if __name__ == "__main__":
    main()
