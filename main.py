import bisect as b,os
f=os.listdir('/input')[0]
d=map(int,open('/input/'+f).read().split())
o=''
for _ in[0]*next(d):
 p=[]
 for x in[next(d)for _ in[0]*next(d)]:i=b.bisect_left(p,x);p[i:i+1]=x,
 o+=f'{len(p)}\n'
open('/output/'+f[:-2]+'out','w').write(o)