import os
from bisect import*
a='/input/'
f=os.listdir(a)[0]
s=[*map(int,open(a+f).read().split())]
k=1;r=[]
for _ in[0]*s[0]:
 n=s[k];k+=1;b=[]
 for x in s[k:k+n]:
  j=bisect_left(b,x);b[j:j+1]=[x]
 k+=n;r+=[str(len(b))]
open('/output/'+f[:-3]+'.out','w').write('\n'.join(r))
