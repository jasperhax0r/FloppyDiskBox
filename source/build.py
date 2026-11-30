"""Parametric build of a 20-disk cam-indexed floppy holder (after US 4,609,231).
Box frame: X across the slot (interior 0..W), Y along the box from the knob end (interior 0..LEN),
Z up from the interior floor. Section views look from the knob end (+Y): cam turns CLOCKWISE."""
import math, numpy as np, trimesh
from manifold3d import Manifold, CrossSection, FillRule
from shapely.geometry import Polygon, box, Point
from shapely.ops import unary_union
from shapely import affinity

# ---------------- parameters ----------------
import os
N=int(os.environ.get("FLOPPY_N","20")); SLOT=4.0; RIB=2.0; PITCH=SLOT+RIB
W=91.0; LEN=N*SLOT+(N-1)*RIB            # 118 interior
WALL=3.0; FLOOR=3.0; RIB_DEPTH=3.0
ARM_BOT,ARM_TOP=30.0,35.0               # disks rest on z=35
WALL_TOP=ARM_TOP+94-2                   # rim 2 mm below a resting disk's top edge
HX,HZ=38.0,31.0; PIN_R=1.5              # hinge: 3 mm rod
LEVER_L,LEVER_ZB=10.0,20.0              # lever tab: hinge -> +10 mm, bottom at z=20
CX,CZ,CAM_R=59.0,16.0,13.0              # camshaft axis, tooth reach
AXLE_R=2.5; CORE_R=8.0; TOOTH_W=3.2
ARM_T=3.0; TAB_T=3.0; TOOTH_T=3.6; WEB_T=PITCH-TOOTH_T
STEP=360.0/20; PSI0=55.75                # tooth angle of disc 0 in the assembly view
PEG_R=5.5; PEG_D=2.0; PEG_H=1.8; PEG_HOLE_D=2.4; PEG_HOLE_H=2.2; PEG_OFF=90.0
STOP_X=(78,86); COMB_X=(33,43); COMB_BASE_TOP=17.0; COMB_TOP=35.0
RELIEF=(44.0,72.0,32.5)
GUIDE_L=(12.0,42.0)   # left guide ribs: reach in to x=12, up to z=42 (arm end travels x 0.5..4.3, z 14.6..35)
GUIDE_R=(76.0,64.0)   # right guide ribs: reach in from x=76, up to z=64 (arm end travels x 84.2..90.5, z 30..56.3)
CLR=0.3
FN=96

def cs(poly):
    polys=[poly] if poly.geom_type=="Polygon" else list(poly.geoms)
    contours=[]
    for p in polys:
        contours.append(list(p.exterior.coords)[:-1])
        for h in p.interiors: contours.append(list(h.coords)[:-1])
    return CrossSection(contours, FillRule.EvenOdd)
def slab(poly, y0, y1):
    """extrude an (x,z) profile between y0 and y1 (box frame)"""
    m=Manifold.extrude(cs(poly), y1-y0)          # along +Z
    m=m.rotate([90,0,0])                          # profile y->Z, extrusion -> -Y
    return m.translate([0,y1,0])
def ybar(x0,x1,z0,z1,y0,y1): return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def ycyl(cx,cz,r,y0,y1):
    return Manifold.cylinder(y1-y0,r,r,FN).rotate([-90,0,0]).translate([cx,y0,cz])

# ---------------- 2D profiles ----------------
def arm_profile():
    bar=box(0.5,ARM_BOT,W-0.5,ARM_TOP).difference(box(RELIEF[0],ARM_BOT-1,RELIEF[1],RELIEF[2]))
    return bar.union(Point(HX,HZ).buffer(4,64)).difference(Point(HX,HZ).buffer(PIN_R+0.15,64))
def tab_profile(tipr=1.0):
    t=box(HX,LEVER_ZB+tipr,HX+LEVER_L,ARM_BOT+0.5).union(box(HX,LEVER_ZB,HX+LEVER_L-tipr,ARM_BOT))
    t=t.union(Point(HX+LEVER_L-tipr,LEVER_ZB+tipr).buffer(tipr,32))
    return t.difference(Point(HX,HZ).buffer(PIN_R+0.15,64))
def tooth_profile(psi):
    sp=Polygon([(CX,CZ-TOOTH_W/2),(CX+CAM_R-TOOTH_W/2,CZ-TOOTH_W/2),(CX+CAM_R-TOOTH_W/2,CZ+TOOTH_W/2),(CX,CZ+TOOTH_W/2)])
    sp=sp.union(Point(CX+CAM_R-TOOTH_W/2,CZ).buffer(TOOTH_W/2,32)).union(Point(CX,CZ).buffer(CORE_R,FN))
    return affinity.rotate(sp,psi,origin=(CX,CZ)).difference(Point(CX,CZ).buffer(AXLE_R+0.15,64))
def web_profile(psi):
    a0,a1=psi-10,psi+STEP+10; r=CAM_R-1.5
    pts=[(CX,CZ)]+[(CX+r*math.cos(math.radians(a)),CZ+r*math.sin(math.radians(a))) for a in np.linspace(a0,a1,40)]
    return Polygon(pts).union(Point(CX,CZ).buffer(CORE_R,FN)).difference(Point(CX,CZ).buffer(AXLE_R+0.15,64))
def polar(psi,r): return CX+r*math.cos(math.radians(psi)), CZ+r*math.sin(math.radians(psi))

# ---------------- parts (assembled positions) ----------------
def arm(i, phi=0.0):
    y=PITCH*i
    m=slab(arm_profile(), y+(SLOT-ARM_T)/2, y+(SLOT+ARM_T)/2) + slab(tab_profile(), y+(SLOT-TAB_T)/2, y+(SLOT+TAB_T)/2)
    if phi:  # rotate about hinge axis (Y), CCW in section view = lifts the far end
        m=m.translate([-HX,0,-HZ]).rotate([0,-phi,0]).translate([HX,0,HZ])
    return m
# ---- v0.3 front-loading one-piece camshaft ----
CAM1_CORE_R=9.0               # one-piece cam core (bigger than the disc version's 8 mm)
FILL_R=10.0                    # trailing fill in each tooth layer (makes the stair self-supporting)
PAD_T=3.0                      # extra outside thickness of the front wall around the cam opening
PAD_X=(42.0,76.0)              # pad / cover plate extent (clear of the hinge-rod hole at x=38)
COVER_T=4.0
CAM_HOLE_R=CAM_R+0.6           # front opening: the whole cam slides through
COLLAR_R=CAM_R                 # collar fills the opening, cover plate stops it
JOURNAL_R=6.0                  # knob shaft through the cover plate
HEX_AF=10.0; HEX_DEPTH=12.0    # knob drive
STUB_R=4.0                     # rear journal into the far wall
SCREWS=[(46,1),(72,1),(46,31),(72,31)]
Y_FRONT=-WALL-PAD_T            # outer face of the pad = inner face of the cover plate

def sector(psi_a,psi_b,r):
    pts=[(CX,CZ)]+[polar(a,r) for a in np.linspace(psi_a,psi_b,40)]
    return Polygon(pts)
def hexagon(af,rot=0.0):
    rc=af/math.sqrt(3)
    return Polygon([polar(rot+30+60*k,rc) for k in range(6)])
def cam_one_piece(psi0=PSI0):
    core=Point(CX,CZ).buffer(CAM1_CORE_R,FN)
    m=slab(Point(CX,CZ).buffer(COLLAR_R,FN), Y_FRONT, (SLOT-TOOTH_T)/2+0.01)  # collar in the wall opening
    for i in range(N):
        y=PITCH*i; psi=psi0+STEP*i
        y_t0,y_t1=y+(SLOT-TOOTH_T)/2, y+(SLOT+TOOTH_T)/2
        sp=Polygon([(CX,CZ-TOOTH_W/2),(CX+CAM_R-TOOTH_W/2,CZ-TOOTH_W/2),(CX+CAM_R-TOOTH_W/2,CZ+TOOTH_W/2),(CX,CZ+TOOTH_W/2)])
        sp=affinity.rotate(sp.union(Point(CX+CAM_R-TOOTH_W/2,CZ).buffer(TOOTH_W/2,32)),psi,origin=(CX,CZ))
        tooth=unary_union([sp,core,sector(psi,psi+STEP+10,FILL_R)])   # fill only on the trailing side
        m=m+slab(tooth,y_t0-0.01,y_t1+0.01)
        if i<N-1:
            web=unary_union([core,sector(psi-10,psi+STEP+10,CAM_R-1.5)])
            m=m+slab(web,y_t1,y_t1+WEB_T)
    m=m+slab(Point(CX,CZ).buffer(STUB_R,FN), LEN-0.2-0.01, LEN+WALL-0.3)    # rear journal
    m=m-slab(hexagon(HEX_AF+0.3,psi0), Y_FRONT-0.1, Y_FRONT+HEX_DEPTH)      # hex socket for the knob
    m=m-ycyl(CX,CZ,1.25,Y_FRONT+HEX_DEPTH-0.1,Y_FRONT+HEX_DEPTH+12)         # M3 pilot
    return m
def cover_plate():
    plate=ybar(PAD_X[0],PAD_X[1],-FLOOR,35,Y_FRONT-COVER_T,Y_FRONT)
    plate=plate-ycyl(CX,CZ,JOURNAL_R+0.3,Y_FRONT-COVER_T-1,Y_FRONT+1)
    for sx,sz in SCREWS: plate=plate-ycyl(sx,sz,1.7,Y_FRONT-COVER_T-1,Y_FRONT+1)
    return plate
def knob(psi0=PSI0):
    y_cov=Y_FRONT-COVER_T
    grip_y0,grip_y1=y_cov-0.6-12.0, y_cov-0.6
    m=ycyl(CX,CZ,16.0,grip_y0,grip_y1)
    for k in range(20):                                         # 20 ridges, one per disk position
        a=math.radians(k*STEP)
        m=m+Manifold.cylinder(12.0,1.2,1.2,24).rotate([-90,0,0]).translate([CX+16.0*math.cos(a),grip_y0,CZ+16.0*math.sin(a)])
    m=m+ycyl(CX,CZ,JOURNAL_R,grip_y1-0.01,Y_FRONT-0.2)                         # journal through the cover
    m=m+slab(hexagon(HEX_AF,psi0),Y_FRONT-0.21,Y_FRONT+HEX_DEPTH-0.4)                  # hex drive into the cam
    px,pz=polar(psi0,13.0); m=m-ycyl(px,pz,1.2,grip_y0-0.1,grip_y0+1.0)            # pointer notch
    m=m-ycyl(CX,CZ,1.7,grip_y0-1,Y_FRONT+HEX_DEPTH)                                # M3 clearance
    m=m-ycyl(CX,CZ,3.1,grip_y0-1,grip_y0+3.0)                                      # screw head counterbore
    return m
def box_part():
    outer=ybar(-WALL,W+WALL,-FLOOR,WALL_TOP,-WALL,LEN+WALL)
    m=outer-ybar(0,W,0,WALL_TOP+1,0,LEN)
    m=m+ybar(PAD_X[0],PAD_X[1],-FLOOR,35,Y_FRONT,-WALL+0.01)                # screw pad on the front wall
    for i in range(N-1):
        y0=PITCH*i+SLOT
        m=m+ybar(0,RIB_DEPTH,0,WALL_TOP,y0,y0+RIB)+ybar(W-RIB_DEPTH,W,0,WALL_TOP,y0,y0+RIB)
        # deep guide ribs where the arm ends travel (ends move inward up to ~4 mm when lifted)
        m=m+ybar(0,GUIDE_L[0],0,GUIDE_L[1],y0,y0+RIB)+ybar(GUIDE_R[0],W,0,GUIDE_R[1],y0,y0+RIB)
        m=m+ybar(COMB_X[0],COMB_X[1],COMB_BASE_TOP-0.01,COMB_TOP,y0,y0+RIB)   # hinge comb teeth
    m=m+ybar(COMB_X[0],COMB_X[1],0,COMB_BASE_TOP,0,LEN)                     # comb base
    m=m+ybar(STOP_X[0],STOP_X[1],0,ARM_BOT,0,LEN)                            # arm rest stop
    m=m-ycyl(HX,HZ,PIN_R+0.1,-WALL-1,LEN+WALL+1)                             # hinge rod
    m=m-ycyl(CX,CZ,CAM_HOLE_R,Y_FRONT-1,0.01)                                # front cam opening
    for sx,sz in SCREWS: m=m-ycyl(sx,sz,1.25,Y_FRONT-1,Y_FRONT+6)            # M3 self-tap pilots
    m=m-ycyl(CX,CZ,STUB_R+0.3,LEN-0.01,LEN+WALL+1)                           # rear journal, far wall
    return m

# ---------------- kinematics from the 2D study ----------------
CURVE=np.load("curve.npy")  # columns: psi (descending), arm angle
def arm_angle(psi):
    psi%=360.0; ps,ph=CURVE[:,0],CURVE[:,1]
    return float(np.interp(psi, ps[::-1], ph[::-1]))
