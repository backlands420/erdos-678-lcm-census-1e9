# independent exact check: Python big integers, math.lcm, no floating point
import math,sys
N=int(sys.argv[1])
INF=None
print("k,count,first_n,last_n")
for k in range(3,31):
    cnt=0; first=last=-1; mn=None
    for n in range(N-k,-1,-1):
        v=math.lcm(*range(n+k+1,n+2*k+2))   # M(m,k+1) with m=n+k
        if mn is None or v<mn: mn=v
        if math.lcm(*range(n+1,n+k+1))>mn:
            cnt+=1; first=n
            if last<0: last=n
    print(f"{k},{cnt},{first},{last}",flush=True)
