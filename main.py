import os;from bisect import*
for f in os.listdir('/input'):
 a=map(int,open('/input/'+f).read().split());s=''
 for _ in[0]*next(a):
  d=[]
  for _ in[0]*next(a):
   i=bisect_left(d,x:=next(a));d[i:i+1]=x,
  s+=f'{len(d)}\n'
 open('/output/'+f[:-2]+'out','w').write(s)
