import os
from bisect import *
f=os.listdir('/input')[0]
m=map(int,open('/input/'+f).read().split());s=''
for _ in[0]*next(m):
 d=[]
 for _ in[0]*next(m):
  j=bisect_left(d,x:=next(m));d[j:j+1]=x,
 s+=f'{len(d)}\n'
open('/output/'+f[:-2]+'out','w').write(s)
