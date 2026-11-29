import json,os,math
from statistics import median as m
def C(t,v):
 a=[(x,math.log(y))for x,y in zip(t,v)if y>=.1*m(v)]
 A,B=a[0][0],a[-1][0];s=B-A
 if len(a)<15 or s<14:return'insufficient_data',None
 F=lambda f,h:(lambda w:w[3*len(w)//4]if w[-1]-m(w)>.59 else m(w))(sorted(y for x,y in a if f<=x<=h))
 b,c=F(A,A+.25*s),F(B-.25*s,B)
 k=[x for x,y in a if y>=b+.4]
 if k[2:]and c-b<.4:return'spike_recovery',k[0]
 if c-b<=.14:return'no_change',None
 h=b+min(.25,(c-b)/2)
 o=next((u for u,y in a if y>h and m([v for x,v in a if u<=x<=u+7])>h),None)
 if o is None:return'no_change',None
 return('sustained_rise','step_stable')[m([y for x,y in a if o<=x<=o+7])>c-.3],o
i,o=map(os.getenv,('MAKEFUN_INPUT_DIR','MAKEFUN_OUTPUT_DIR'))
d=json.load(open(i+'/'+(f:=os.listdir(i)[0])))
l,n=C(*d.values())
open(o+'/'+f[:-2]+'out','w').write(json.dumps({'label':l,'onset_time':n}))
