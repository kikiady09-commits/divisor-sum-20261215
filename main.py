import os,sys
from math import gcd,prod,isqrt
from collections import Counter
B=2,3,5,7,11,13,17,19,23,29,31,37
def prime(n):
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in B:
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return 0
 return 1
def rho(n):
 c=1
 while 1:
  x=y=2;g=1
  while g==1:
   x=(x*x+c)%n;y=(y*y+c)%n;y=(y*y+c)%n;g=gcd(x-y,n)
  if g<n:return g
  c+=1
def fac(n):
 r=[]
 for p in B:
  while n%p==0:n//=p;r.append(p)
 if n>1:
  s=isqrt(n)
  if s*s==n:r+=fac(s)*2
  elif prime(n):r.append(n)
  else:d=rho(n);r+=fac(d)+fac(n//d)
 return r
def sigma(n):return prod((p**(e+1)-1)//(p-1)for p,e in Counter(fac(n)).items())
try:
 f=os.listdir('/input')[0];d=open('/input/'+f).read();o=open('/output/'+f[:-3]+'.out','w')
except:d=sys.stdin.read();o=sys.stdout
v=list(map(int,d.split()))
o.write('\n'.join(str(sigma(x))for x in v[1:1+v[0]])+'\n')
