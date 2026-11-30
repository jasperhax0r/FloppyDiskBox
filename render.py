import sys; sys.path.insert(0,'.')
from build import *
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MPoly
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
def draw(ax,g,**kw):
    gs=[g] if g.geom_type=="Polygon" else list(g.geoms)
    for p in gs:
        ax.add_patch(MPoly(np.array(p.exterior.coords),closed=True,**kw))
        for h in p.interiors: ax.add_patch(MPoly(np.array(h.coords),closed=True,fc="white",ec=kw.get("ec","k"),lw=kw.get("lw",1)))
fig,axs=plt.subplots(1,2,figsize=(13,7.2))
for ax,(psi,title) in zip(axs,[(175,"At rest (tooth approaching lever)"),(146.5,"Peak lift: 24° arm tilt, disk up ~21 mm")]):
    phi=arm_angle(psi)
    shell=box(-WALL,-FLOOR,W+WALL,WALL_TOP).difference(box(0,0,W,WALL_TOP+1))
    draw(ax,shell,fc="#cfcfcf",ec="k",lw=1)
    draw(ax,box(COMB_X[0],0,COMB_X[1],COMB_BASE_TOP),fc="#cfcfcf",ec="k")
    draw(ax,box(COMB_X[0],COMB_BASE_TOP,COMB_X[1],COMB_TOP).difference(Point(HX,HZ).buffer(PIN_R)),fc="#e8e8e8",ec="#888",ls="--")
    draw(ax,box(*[STOP_X[0],0,STOP_X[1],ARM_BOT]),fc="#cfcfcf",ec="k")
    draw(ax,box(0,0,GUIDE_L[0],GUIDE_L[1]),fc="#e8e8e8",ec="#888",ls="--")
    draw(ax,box(GUIDE_R[0],0,W,GUIDE_R[1]),fc="#e8e8e8",ec="#888",ls="--")
    a=affinity.rotate(arm_profile().union(tab_profile()),phi,origin=(HX,HZ))
    draw(ax,a,fc="#4a90d9",ec="k",lw=1)
    sp=Polygon([(CX,CZ-TOOTH_W/2),(CX+CAM_R-TOOTH_W/2,CZ-TOOTH_W/2),(CX+CAM_R-TOOTH_W/2,CZ+TOOTH_W/2),(CX,CZ+TOOTH_W/2)])
    sp=affinity.rotate(sp.union(Point(CX+CAM_R-TOOTH_W/2,CZ).buffer(TOOTH_W/2,32)),psi,origin=(CX,CZ))
    tooth=unary_union([sp,Point(CX,CZ).buffer(CAM1_CORE_R,96),sector(psi,psi+STEP+10,FILL_R)])
    web=unary_union([Point(CX,CZ).buffer(CAM1_CORE_R,96),sector(psi-10,psi+STEP+10,CAM_R-1.5)])
    draw(ax,web.difference(tooth),fc="#f3c29e",ec="#a55",ls=":")
    draw(ax,tooth,fc="#e07b39",ec="k")
    ax.add_patch(plt.Circle((HX,HZ),PIN_R,fc="k"))
    # floppy resting on the arm's highest point
    lift=max(0,a.bounds[3]-ARM_TOP) if phi>0.3 else 0
    draw(ax,box(0.5,ARM_TOP+lift,90.5,ARM_TOP+lift+94),fc="#555555",ec="k",alpha=0.25)
    ax.text(45,ARM_TOP+lift+60,"3.5\" disk",ha="center",color="#333")
    ax.set_xlim(-8,99); ax.set_ylim(-6,160); ax.set_aspect("equal"); ax.set_title(title)
    ax.annotate("hinge (3 mm rod)",(HX,HZ),(4,52),arrowprops=dict(arrowstyle="->"),fontsize=8)
    ax.annotate("cam tooth",(CX,CZ),(66,4) if psi>160 else (66,4),arrowprops=dict(arrowstyle="->"),fontsize=8)
    ax.annotate("rest stop",(82,15),(84,48),arrowprops=dict(arrowstyle="->"),fontsize=8)
    ax.annotate("comb",(38,8),(14,4),arrowprops=dict(arrowstyle="->"),fontsize=8)
    ax.set_xlabel("mm (section seen from the knob end; knob turns clockwise)")
plt.tight_layout(); plt.savefig("floppy-indexer/section.png",dpi=110)

# timing chart
fig,ax=plt.subplots(figsize=(10,3.6))
rot=np.linspace(0,380,1500)
for i in range(N):
    ax.plot(rot,[arm_angle(PSI0+STEP*i-170-r+120) for r in rot],lw=1.2)
ax.set_xlabel("knob rotation (degrees, clockwise)"); ax.set_ylabel("arm tilt (°)")
ax.set_title("Each of the 20 arms rises over ~21° of knob rotation, then drops; 18° apart → one disk up at a time")
ax.set_xlim(0,380); plt.tight_layout(); plt.savefig("floppy-indexer/timing.png",dpi=110)

print("ok")
