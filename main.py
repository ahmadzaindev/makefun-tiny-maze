import os
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output');f=os.listdir(I)[0]
a=open(I+'/'+f).read().split();i=1;r=[]
while i<len(a):
 R=int(a[i]);C=int(a[i+1]);i+=2;W=C+2;g='#'*W+'#'+'##'.join(a[i:i+R])+'#'+'#'*W;i+=R
 s=g.find('S');e=g.find('E');d={s:0};q=[s]
 for x in q:
  if x==e:break
  for y in(x-1,x+1,x-W,x+W):
   if g[y]!='#'and y not in d:d[y]=d[x]+1;q+=y,
 r+=d.get(e,-1),
open(O+'/'+f[:-2]+'out','w').write('\n'.join(map(str,r)))
