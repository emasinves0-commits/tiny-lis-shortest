import bisect,glob
d=map(int,open(p:=glob.glob('/input/*')[0]).read().split());n=next
w=open(p.replace('in','out'),'w').write
for _ in[0]*n(d):
 t=[]
 for _ in[0]*n(d):i=bisect.bisect_left(t,x:=n(d));t[i:i+1]=x,
 w(f'{len(t)}\n')
