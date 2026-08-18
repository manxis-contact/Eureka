from __future__ import annotations
import math,re
from fractions import Fraction


def first_nonconstant(coeffs:list[float|int])->int|None:
    return next((i for i,x in enumerate(coeffs[1:],1) if abs(float(x))>0),None)


def project_series(branches:list[list[float|int]],mode:str='sum')->dict:
    if not branches:return {'coefficients':[],'order':None}
    n=max(map(len,branches)); padded=[b+[0]*(n-len(b)) for b in branches]
    if mode=='sum': coeff=[sum(float(b[i]) for b in padded) for i in range(n)]
    elif mode=='difference' and len(padded)==2: coeff=[float(padded[0][i])-float(padded[1][i]) for i in range(n)]
    else: raise ValueError('UNSUPPORTED_PROJECTION')
    return {'coefficients':coeff,'order':first_nonconstant(coeff)}


def parse_linear_size(expr:str):
    s=expr.replace(' ','')
    m=re.fullmatch(r'([+-]?\d*)\*?([A-Za-z]\w*)([+-]\d+)?',s)
    if not m:raise ValueError('UNSUPPORTED_LINEAR_SIZE')
    a=m.group(1);a=-1 if a=='-' else (1 if a in {'','+'} else int(a));b=int(m.group(3) or 0)
    return {'slope':a,'offset':b,'parameter':m.group(2)}


def size_increment(expr:str)->int:return parse_linear_size(expr)['slope']


def integer_index_set(rule:str,n:int)->set[int]:
    s=rule.replace(' ','')
    if s=='-N..N':return set(range(-n,n+1))
    if s=='0..N':return set(range(0,n+1))
    if s=='1..N':return set(range(1,n+1))
    m=re.fullmatch(r'(-?\d+)\.\.N',s)
    if m:return set(range(int(m.group(1)),n+1))
    raise ValueError('UNSUPPORTED_INDEX_RULE')


def index_increment(rule:str,n:int=7)->set[int]:return integer_index_set(rule,n+1)-integer_index_set(rule,n)


def action_orbits(items:set[int],action:str)->list[set[int]]:
    left=set(items);out=[]
    while left:
        x=next(iter(left));y=-x if action=='negation' else x if action=='identity' else None
        if y is None:raise ValueError('UNSUPPORTED_ACTION')
        orb={x,y}&left;out.append(orb);left-=orb
    return out


def interval_relation_extent(base_radius:float,new_radius:float,relation:str)->dict:
    if not (0 < base_radius < new_radius):raise ValueError('BAD_NESTED_RADII')
    base=[(-base_radius,base_radius)];shell=[(-new_radius,-base_radius),(base_radius,new_radius)]
    if relation not in {'difference','sum'}:raise ValueError('UNSUPPORTED_RELATION')
    def combine(I,J):return (I[0]-J[1],I[1]-J[0]) if relation=='difference' else (I[0]+J[0],I[1]+J[1])
    def radius(intervals):return max(max(abs(a),abs(b)) for a,b in intervals)
    aa=[combine(x,y) for x in base for y in base]
    ab=[combine(x,y) for x in base for y in shell]+[combine(x,y) for x in shell for y in base]
    bb=[combine(x,y) for x in shell for y in shell]
    return {'base_base':radius(aa),'base_new':radius(ab),'new_new':radius(bb)}


def invert_map(kind:str,value:float)->float:
    if kind=='log':return math.exp(value)
    if kind=='identity':return value
    if kind=='square':
        if value < 0:raise ValueError('NEGATIVE_SQUARE_INVERSE')
        return math.sqrt(value)
    raise ValueError('UNSUPPORTED_MAP')


def polynomial_degree(coefficients:list[int|float])->int|None:
    for i in range(len(coefficients)-1,-1,-1):
        if float(coefficients[i])!=0:return i
    return None


def exact_matrix_rank(rows:list[list[int|float]])->int:
    if not rows:return 0
    n=len(rows[0])
    if any(len(r)!=n for r in rows):raise ValueError('RAGGED_MATRIX')
    a=[[Fraction(x) for x in r] for r in rows];m=len(a);rank=0;col=0
    while rank<m and col<n:
        pivot=next((i for i in range(rank,m) if a[i][col]),None)
        if pivot is None:col+=1;continue
        a[rank],a[pivot]=a[pivot],a[rank];p=a[rank][col]
        a[rank]=[x/p for x in a[rank]]
        for i in range(m):
            if i!=rank and a[i][col]:
                q=a[i][col];a[i]=[x-q*y for x,y in zip(a[i],a[rank])]
        rank+=1;col+=1
    return rank


def bound_width(lower:float|int,upper:float|int)->float:
    lo,hi=float(lower),float(upper)
    if hi<lo:raise ValueError('INVERTED_BOUND')
    return hi-lo
