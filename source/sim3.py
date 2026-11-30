import itertools, numpy as np
from shapely.geometry import Polygon, box, Point
from shapely.ops import unary_union
from shapely import affinity
# Section view: x across slot (interior 0..91), z up from interior floor. Cam turns CW in this view.
HX,HZ=38,31; ARM_BOT,ARM_TOP=30,35; RELIEF=(44,72,32.5)
def arm(L,zb,tipr=1.0):
    bar=box(0.5,ARM_BOT,90.5,ARM_TOP).difference(box(RELIEF[0],ARM_BOT-1,RELIEF[1],RELIEF[2]))
    hub=Point(HX,HZ).buffer(4,64)
    tab=box(HX,zb+tipr,HX+L,ARM_BOT+0.5).union(box(HX,zb,HX+L-tipr,ARM_BOT)).union(Point(HX+L-tipr,zb+tipr).buffer(tipr,32))
    return unary_union([bar,hub,tab]).difference(Point(HX,HZ).buffer(1.65,32))
def tooth(Cx,Cz,R,w=3.2,core=8):
    sp=Polygon([(Cx,Cz-w/2),(Cx+R-w/2,Cz-w/2),(Cx+R-w/2,Cz+w/2),(Cx,Cz+w/2)]).union(Point(Cx+R-w/2,Cz).buffer(w/2,32))
    return sp.union(Point(Cx,Cz).buffer(core,64))
def phi_curve(L,zb,Cx,Cz,R,step=0.5):
    a=arm(L,zb); t0=tooth(Cx,Cz,R); out=[]
    for psi in np.arange(360,0,-step):
        t=affinity.rotate(t0,psi,origin=(Cx,Cz))
        if not affinity.rotate(a,0,origin=(HX,HZ)).intersects(t): out.append((psi,0.0)); continue
        if affinity.rotate(a,45,origin=(HX,HZ)).intersects(t): out.append((psi,None)); continue
        lo,hi=0.0,45.0
        for _ in range(28):
            m=(lo+hi)/2
            if affinity.rotate(a,m,origin=(HX,HZ)).intersects(t): lo=m
            else: hi=m
        out.append((psi,hi))
    return out
def score(c):
    if any(p is None for _,p in c): return None
    ph=np.array([p for _,p in c]); act=ph>0.3
    # count active degrees and check it's one contiguous run
    runs=np.diff(np.r_[0,act.astype(int),0]); nruns=(runs==1).sum()
    return act.sum()*0.5, ph.max(), nruns
if __name__=="__main__":
    res=[]
    for L,zb,Cx,Cz,R in itertools.product([7,8,9,10],[18,19,20,21,22],range(50,62,1),[14,15,16,17],[11,12,13]):
        if Cz+R>RELIEF[2]-1.2 or Cz-R<2.5 or Cx-R<43.5 or Cx+R>76: continue
        s=score(phi_curve(L,zb,Cx,Cz,R,step=1.0))
        if s and 23<=s[1]<=28 and s[2]==1: res.append((s[0],round(s[1],1),(L,zb,Cx,Cz,R)))
    res.sort(); [print(r) for r in res[:10]]
