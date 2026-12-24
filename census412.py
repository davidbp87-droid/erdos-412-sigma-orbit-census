import sys,time,json
from sympy import factorint
def sigma(n,cache):
    if n in cache: return cache[n]
    f=factorint(n); s=1
    for p,e in f.items(): s*=(p**(e+1)-1)//(p-1)
    cache[n]=s; return s
def census(N,cutoff):
    cache={}; seen={}; reps=[]
    t0=time.time()
    for start in range(2,N+1):
        n=start; path=[]
        while True:
            if n in seen:
                rep=seen[n]; break
            if n>cutoff:
                rep=start; reps.append(start); break
            path.append(n)
            n=sigma(n,cache)
        for v in path: seen[v]=rep
        if start%200==0:
            print(start,"reps",len(reps),reps,f"{time.time()-t0:.1f}s",flush=True)
            json.dump(reps,open(f'/home/hatch/workspace/erdos-research/batch20-work/reps412_partial.json','w'))
    print(f"N={N} cutoff=10^{len(str(cutoff))-1} reps={len(reps)} time={time.time()-t0:.1f}s")
    print(reps)
    return reps
if __name__=="__main__":
    N=int(sys.argv[1]); exp=int(sys.argv[2])
    reps=census(N,10**exp)
    json.dump(reps,open(f'/home/hatch/workspace/erdos-research/batch20-work/reps412_{N}_{exp}.json','w'))
