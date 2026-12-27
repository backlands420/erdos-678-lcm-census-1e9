# Second check for #678 (own code). M(n,k)=lcm(n+1..n+k).
# Part A: top window at N=10^9 for k=23..30: exact recount of n in [N-W, N-k] with a witness m<=N,
#         and confirm the largest such n equals last_n (witness m printed).
# Part B: exact census at N=10^6 for chosen k, compare count/first/last with data/results_N1e6.csv.
import sys,csv
from math import lcm
from functools import reduce
def M(n,k): return reduce(lcm,range(n+1,n+k+1),1)
mode=sys.argv[1]; table={int(r['k']):r for r in csv.DictReader(open(sys.argv[2]))}
if mode=='top':
    N=10**9; W=int(sys.argv[3])
    for k in range(23,31):
        best=None; mn=None; mnarg=None; lastn=None; wit=None
        for n in range(N-k,N-W,-1):
            m=n+k; v=M(m,k+1)
            if mn is None or v<mn: mn=v; mnarg=m
            if M(n,k)>mn and lastn is None: lastn=n; wit=mnarg
        print(k,'largest n with witness',lastn,'witness m',wit,'table',table[k]['last_n'],'OK' if str(lastn)==table[k]['last_n'] else 'MISMATCH',flush=True)
else:
    N=10**6
    for k in [int(x) for x in sys.argv[3:]]:
        cnt=0;first=last=-1;mn=None
        # sliding: M(m,k+1) for m=n+k down to 0
        for n in range(N-k,-1,-1):
            v=M(n+k,k+1)
            if mn is None or v<mn: mn=v
            if M(n,k)>mn:
                cnt+=1; first=n
                if last<0: last=n
        r=table[k]
        print(k,cnt,first,last,'OK' if (str(cnt),str(first),str(last))==(r['count'],r['first_n'],r['last_n']) else 'MISMATCH',flush=True)
