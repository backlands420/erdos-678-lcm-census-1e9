import math,sys
N=int(sys.argv[1]);W=int(sys.argv[2])
print("k,count_in_window,first_n_in_window")
for k in range(3,31):
    cnt=0;first=-1;mn=None
    for n in range(N-k,N-W,-1):
        v=math.lcm(*range(n+k+1,n+2*k+2))
        if mn is None or v<mn: mn=v
        if math.lcm(*range(n+1,n+k+1))>mn: cnt+=1; first=n
    print(f"{k},{cnt},{first}",flush=True)
