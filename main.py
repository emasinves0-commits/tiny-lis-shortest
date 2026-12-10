import bisect, glob
p, = glob.glob('/input/*')
d = map(int, open(p).read().split())
f = open(p.replace('in', 'out'),'w')
for _ in range(next(d)):
    t = []
    for _ in range(next(d)):i = bisect.bisect_left(t, x:=next(d));t[i:i + 1] = x,
    print(len(t), file=f)