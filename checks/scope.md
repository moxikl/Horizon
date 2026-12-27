# checks

run verify.py with freecad's python and its lib directory on the python path. it reads the saved model and writes new exports to a temporary directory. run bench.py with python 3 for the simulated drive checks.

- checks.json covers the saved position, then 19 camera poses and tool access to the horn. mesh fields are closed, shell count, self-intersection and stl/cad volume ratio.
- holes.csv probes selected bores 0.05 mm under nominal diameter. the last column is obstructing volume. the 2 strap openings have separate 20 × 2.5 probes.
- access.json lists screw group, driver starting point and obstructions for a 3.4 × 70 straight tool. fit front sensors before the pi, pan before the yoke, mast before the lid. the handle and installation motion are excluded.
- sweep.json checks the moving head against fixed parts at 187 poses. neither cables nor elastic flex are simulated.

to reproduce the geometry, open a fresh copy of cad/base-v0.2.FCStd in freecad. run this in the console with the actual path and save under a separate name.

```python
import runpy
rev = runpy.run_path("/path/to/cad/prepare.py")
rev["build"](App.ActiveDocument)
```
