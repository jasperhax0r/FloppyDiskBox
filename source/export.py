import sys, os; sys.path.insert(0,'.')
from build import *
from manifold3d import OpType
OUT=os.environ.get("OUT","floppy-indexer/stl"); os.makedirs(OUT,exist_ok=True)
def tm(m):
    mesh=m.to_mesh(); return trimesh.Trimesh(mesh.vert_properties[:,:3], mesh.tri_verts, process=False)
def to_bed(m):
    b=m.bounding_box(); return m.translate([-(b[0]+b[3])/2, -(b[1]+b[4])/2, -b[2]])
pre=os.environ.get("PREFIX","")
parts={
 f"{pre}box_x1.stl": to_bed(box_part()),
 f"{pre}camshaft_x1.stl": to_bed(cam_one_piece(psi0=0).rotate([90,0,0])),     # front collar on the bed
 f"{pre}cover_plate_x1.stl": to_bed(cover_plate().rotate([90,0,0])),
 f"{pre}knob_x1.stl": to_bed(knob(psi0=0).rotate([90,0,0])),                 # grip face on the bed
}
if not pre: parts["arm_x20.stl"]=to_bed(arm(0).rotate([-90,0,0]))
for n,m in parts.items():
    t=tm(m); t.export(f"{OUT}/{n}")
    print(n, "watertight",t.is_watertight, "size mm", np.round(t.extents,1))
if not pre:
    psis=[PSI0+STEP*i for i in range(N)]
    asm=[box_part(),cover_plate(),knob(),cam_one_piece()]+[arm(i,arm_angle(psis[i])) for i in range(N)]
    tm(Manifold.batch_boolean(asm,OpType.Add)).export(f"{OUT}/assembly_preview_not_for_print.stl")
