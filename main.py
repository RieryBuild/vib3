import json,os,math
from statistics import median as M
def C(t,v):
 y=[math.log10(x) for x in v];m=M(y)
 a=[(p,q) for p,q in zip(t,y) if q>m-.5]
 T=[p for p,q in a];Y=[q for p,q in a];n=len(T)
 if n<15 or T[-1]-T[0]<14:return'insufficient_data',None
 B=M(Y[:12]);R=list(range(6,n-6))
 S=[M(Y[k:k+7])-M(Y[max(0,k-10):k]) for k in R]
 k=R[S.index(max(S))]
 if S[k-6]<.06:return'no_change',None
 th=B+.55*S[k-6];j=k
 for i in range(max(6,k-30),k+1):
  if M(Y[i:i+7])>th:j=i;break
 if n-j<=5 and T[-1]-T[j]<7:return'insufficient_data',None
 E=M(Y[-7:]);D=M(Y[j+7:j+14] or Y[j:])
 P=max(M(Y[i:i+7]) for i in range(j,n-6)) if n-j>6 else E
 if abs(E-B)<.18 and P-E>.1:return'spike_recovery',T[j]
 if E-D>.15:return'sustained_rise',T[j]
 return'step_stable',T[j]
I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
f=[x for x in os.listdir(I) if x.endswith('.in')][0]
d=json.load(open(os.path.join(I,f)))
l,o=C(d['timestamps'],d['values'])
json.dump({'label':l,'onset_time':o},open(os.path.join(O,f[:-3]+'.out'),'w'))
