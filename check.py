import sys; sys.path.insert(0,'.')
from build import *
def v(a,b): return round((a^b).volume(),3)
bx=box_part(); kn=knob(); cv=cover_plate(); cam=cam_one_piece()
print("cam∩box",v(cam,bx),"cam∩cover",v(cam,cv),"cam∩knob",v(cam,kn),"knob∩cover",v(kn,cv),"knob∩box",v(kn,bx),"cover∩box",v(cv,bx))
worst=0
for rot in np.arange(0,360,2.0):
    c=cam_one_piece(psi0=PSI0-rot)
    for i in range(N):
        a=arm(i,arm_angle(PSI0+STEP*i-rot))
        for name,other in (("cam",c),("box",bx)):
            x=(a^other).volume(); worst=max(worst,x)
            if x>0.05: print("rot",rot,"arm",i,"hits",name,round(x,2))
print("done; worst",round(worst,3))
