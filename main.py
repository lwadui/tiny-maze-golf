import os
h,=os.listdir('/input')
a=iter(open('/input/'+h).read().split()[1:])
w=open('/output/'+h[:-2]+'out','w')
for r in a:
 C=int(next(a));g='#'.join(map(next,[a]*int(r)));v={g.find('S'):0};f=[*v]
 for x in f:
  for y in x-1,x+1,x+~C,x-~C:
   if y not in v and 0<=y<len(g)and g[y]>'#':v[y]=v[x]+1;f+=y,
 print(v.get(g.find('E'),-1),file=w)
