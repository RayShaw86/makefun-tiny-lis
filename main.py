# Tiny LIS: longest strictly increasing subsequence length per case.
# Patience sorting: tails[k] = smallest tail of an inc. subseq of len k+1;
# bisect_left keeps it strictly increasing. O(n log n).
# Reads /input/<id>.in -> /output/<id>.out, stdin/stdout fallback.
import sys,glob,os
from bisect import bisect_left
def solve(t):
 d=list(map(int,t.split()));o=[];i=1
 for _ in range(d[0] if d else 0):
  n=d[i];i+=1;a=d[i:i+n];i+=n;tails=[]
  for x in a:
   j=bisect_left(tails,x)
   if j==len(tails):tails.append(x)
   else:tails[j]=x
  o.append(str(len(tails)))
 return'\n'.join(o)
fs=glob.glob('/input/*.in')
if fs:
 os.makedirs('/output',exist_ok=True)
 for f in fs:open('/output/'+os.path.basename(f)[:-3]+'.out','w').write(solve(open(f).read()))
else:print(solve(sys.stdin.read()))
