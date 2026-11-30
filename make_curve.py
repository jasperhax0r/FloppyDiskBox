# Regenerates curve.npy (arm tilt vs cam angle) from the 2D study in sim3.py.
# Only needed if you change hinge/lever/cam numbers; keep sim3.py constants in sync with build.py.
import numpy as np, sim3
c=sim3.phi_curve(10,20,59,16,13,step=0.25)
np.save("curve.npy",np.array([(p,x) for p,x in c]))
