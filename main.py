import json,os,glob as g
from statistics import median as m
U='insufficient_data'
def C(t,v):
 M=m(v);f=lambda h:[(a,b)for a,b in zip(t,v)if b>h]
 A=f(max(.15,.35*M))
 if len(A)<15:A=f(.15)
 a=[x[0]for x in A];b=[x[1]for x in A];n=len(A)
 if n<15 or a[-1]-a[0]<14:return U,None
 s=[m(b[max(0,i-1):i+2])for i in range(n)];K=n//6
 e=m(s[:K]);l=m(s[-K:])
 G=lambda k:6<=k<=n-7 and a[k-1]-a[0]>=10 and a[-1]-a[k]>=14
 H=max(s);j=s.index(H)
 while j>0 and s[j-1]>1.3*e:j-=1
 if G(j):
  p=m(s[j-5:j]);k=j
  while k<n and s[k]>1.3*p:k+=1
  if k<n-1:
   q=m(s[k:k+5])
   if H>=1.6*p and q<=1.35*p and H>=1.3*q and k-j>=2 and a[k-1]-a[j]<=12 and s[k-1]/s[j]>=.8:return'spike_recovery',(a[j-1]+a[j])/2
 y=e+max(.05*(l-e),.1*e)
 d=next((i for i in range(n-1)if s[i]>y and s[i+1]>y and sum(x>y for x in s[i:i+10])>=8),None)
 if l>=1.15*e and d is not None:
  p=s[:d]
  if l>1.08*m(sorted(p)[-K:]or[e]):
   c=[i for i in range(d,n)if s[i]>e+.2*(l-e)][0]
   q=s[c:]
   E=m(q[len(q)//2:])/m(q[:len(q)//2])
   lab='step_stable' if E<=1.12 or sum(e+.2*(l-e)<s[i]<e+.8*(l-e) for i in range(d,n))<=4 else'sustained_rise'
   if G(d):return lab,(a[d-1]+a[d])/2
   return U,None
 j=n-1
 while j>=0 and b[j]>1.25*e:j-=1
 if 2<=n-1-j<=5 and m(s[j+1:])>1.25*e and a[-1]-a[j+1]<7:return U,None
 return'no_change',None
V=os.getenv;I=V('MAKEFUN_INPUT_DIR','/input');O=V('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(O,exist_ok=True)
for f in g.glob(I+'/*.in'):
 d=json.load(open(f));l,on=C(*d.values())
 json.dump({'label':l,'onset_time':on},open(O+f[len(I):-3]+'.out','w'))
