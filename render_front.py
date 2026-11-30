import sys; sys.path.insert(0,'.')
from build import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MP
parts=[("box",box_part(),"#cfcfcf"),("cover plate",cover_plate(),"#7fb069"),("knob",knob(),"#4a90d9"),("camshaft",cam_one_piece(),"#e07b39")]
fig,ax=plt.subplots(figsize=(10,4.6))
for name,m,c in parts:
    # cut on the plane x = CX: rotate so +X becomes +Z, then slice at height CX
    r=m.rotate([0,-90,0])            # x->z? verify via bbox below
    sec=r.slice(CX)
    for poly in sec.to_polygons():
        p=np.array(poly)
        ax.add_patch(MP(np.c_[p[:,1],-p[:,0]],closed=True,fc=c,ec="k",lw=0.6,label=name))
        name="_"
ax.set_xlim(-26,30); ax.set_ylim(-4,34); ax.set_aspect("equal")
ax.legend(loc="upper right",fontsize=8)
ax.set_xlabel("along the box (mm, 0 = inside face of front wall)"); ax.set_ylabel("height (mm)")
ax.set_title("Front end, cut through the camshaft axis: cam slides in through the wall, cover plate holds the collar, hex knob drives it")
plt.tight_layout(); plt.savefig("floppy-indexer/front_end_section.png",dpi=110); print("ok")
