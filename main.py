import bisect, glob
p, = glob.glob('/input/*')
d = map(int, open(p).read().split())
f = open(p.replace('in', 'out'),'w')
for _ in range(next(d)):
    t = []
    for _ in range(next(d)):i = bisect.bisect(t, x:=next(d) - 1);t[i:i + 1] = x + 1,
    print(len(t), file = f)