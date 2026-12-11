import os
from bisect import*
f=os.listdir('/input')[0]
d=map(int,open('/input/'+f).read().split())
o=[]
for _ in[0]*next(d):
 a=[]
 for _ in[0]*next(d):
  j=bisect_left(a,x:=next(d));a[j:j+1]=[x]
 o+=str(len(a)),
open('/output/'+f[:-2]+'out','w').write('\n'.join(o))
