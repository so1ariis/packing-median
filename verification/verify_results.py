"""Exact finite checks, not a geometric proof. Requires Python 3 and sympy.

Run this file from any directory. The JSON result is saved beside this script.
"""
from pathlib import Path
import json
import sympy as sp

# Represent a+b*sqrt(3) by the integer pair (a,b).
def sign(x):
    a,b=x
    if a==0: return (b>0)-(b<0)
    if b==0: return (a>0)-(a<0)
    if a*b>0: return (a>0)-(a<0)
    if a>0: return (a*a>3*b*b)-(a*a<3*b*b)
    return (3*b*b>a*a)-(3*b*b<a*a)
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def sub(x,y): return (x[0]-y[0],x[1]-y[1])
def less(x,y): return sign(sub(x,y))<0

def low(m,s): return ((m-s)%2,(m-s)//2)
def high(m,s): return (m-3*s,s)
def value(m,s):
    if m<=s: return (0,0)
    return low(m,s) if m<=3*s else high(m,s)

N=160
lower=[(0,0),(0,0),(1,0),(0,1),(1,1)]+[(k-3,1) for k in range(5,N+1)]
dp=[None]*(N+1)
dp[0]=(0,0)
dp_cases=0
for s in range(1,41):
    new=[]
    for m in range(N+1):
        candidates=[add(dp[m-k],lower[k]) for k in range(m+1) if dp[m-k] is not None]
        best=candidates[0]
        for cand in candidates[1:]:
            if less(cand,best): best=cand
        new.append(best)
    dp=new
    for m in range(0,4*s+1):
        assert dp[m]==value(m,s),(m,s,dp[m],value(m,s))
        if m==3*s+1: assert dp[m]==low(m,s)
        dp_cases+=1

low_patterns=high_patterns=0
for s in range(1,17):
    for n1 in range(s+1):
        for n2 in range(s-n1+1):
            for n3 in range(s-n1-n2+1):
                n4=s-n1-n2-n3
                m=n1+2*n2+3*n3+4*n4
                cost=(n2+n4,n3+n4)
                if s<=m<=3*s+1:
                    actual=cost==low(m,s)
                    claimed=n2+n4==(m-s)%2
                    assert actual==claimed,(s,m,n1,n2,n3,n4)
                    low_patterns+=1
                if 3*s<=m<=4*s:
                    actual=cost==high(m,s)
                    claimed=n1==n2==0 and n3==4*s-m and n4==m-3*s
                    assert actual==claimed,(s,m,n1,n2,n3,n4)
                    high_patterns+=1

# Algebra underlying the quadrilateral and five-point disk lemmas.
a,b,c,d,z=sp.symbols('a b c d z',real=True)
AB=a*a+b*b-2*a*b*z
BC=c*c+b*b+2*c*b*z
CD=c*c+d*d-2*c*d*z
DA=a*a+d*d+2*a*d*z
quadrilateral=sp.expand(c*d*AB+a*d*BC+a*b*CD+b*c*DA-(a+c)*(b+d)*(a*c+b*d))
assert quadrilateral==0
r,t,u=sp.symbols('r t u',real=True)
edge_gap=sp.factor(1+(r+t-1)**2-2*(r+t-1)*u-(r*r+t*t-2*r*t*u))
assert sp.expand(edge_gap-2*(1-r)*(1-t)*(1+u))==0
x,y=sp.symbols('x y',real=True)
triangle=sp.expand((x+2*y)**2-3*(x*x+x*y+y*y)-(y-x)*(y+2*x))
assert triangle==0

result={
  'exact_arithmetic':'Z[sqrt(3)], comparisons by integer squares',
  'dp_cases_including_m_le_s':dp_cases,
  'maximum_s_dp':40,
  'maximum_m_dp':160,
  'low_regime_count_patterns':low_patterns,
  'high_regime_count_patterns':high_patterns,
  'maximum_s_patterns':16,
  'symbolic_identities':{
    'quadrilateral_weighted_distance_identity':True,
    'triangle_radius_identity':True,
    'five_point_edge_gap':'2*(1-r)*(1-t)*(1+cos(theta))'
  },
  'all_checks_passed':True,
  'limitations':'Checks finite consequences and algebra only; not independent peer review, a global numerical optimization certificate, or Lean formalization.'
}
Path(__file__).resolve().with_name('verification-results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False,indent=2))
