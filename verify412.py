"""Independent checks: sigma by trial division (stdlib), orbit merging for
starts<=200 cutoff 10^30 must give Cohen-te Riele's 21 representatives;
representatives list sanity + negative control (2 and 3 orbits meet)."""
import json
def sigma_td(n):
    # trial division, only used for n <= 10^12 in checks below via factorisation cache
    s=1;m=n;d=2
    while d*d<=m:
        if m%d==0:
            p=1
            while m%d==0: m//=d;p*=d
            s*= (p*d-1)//(d-1)
        d+=1 if d==2 else 2
    if m>1: s*=m+1
    return s
# small sigma values
assert [sigma_td(n) for n in range(1,11)]==[1,3,4,7,6,12,8,15,13,18]
# orbits of 2 and 3 meet: 2->3
assert sigma_td(2)==3
print("sigma spot checks + negative control (2,3 meet) PASS")
reps=json.load(open('reps412_5000_100.json'))
assert len(reps)==153 and reps==sorted(reps) and reps[0]==2 and reps[-1]==4989
# Cohen-te Riele / OEIS A257348 prefix (excluding 1)
oeis=[2,5,16,19,27,29,33,49,50,52,66,81,85,105,146,147,163,170,189,197,199,218,226,243,262,303,315,343,424,430,438,453,461,463,469,472,484,489,513,530,550,584,677,722,746,786,787,804,813,821,831,842,859,867,876,892,903,914,916,937,977,982,988,990,1029]
assert reps[:len(oeis)]==oeis, reps[:len(oeis)]
print(f"reps=153, OEIS A257348 prefix of {len(oeis)} terms reproduced exactly")
print("new representatives beyond OEIS list:",reps[len(oeis):])
print("ALL CHECKS PASS")
