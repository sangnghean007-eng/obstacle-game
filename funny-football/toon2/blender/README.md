# Blender (3D) test, 6 Dec 2026
- Install: `pip install bpy` (Blender 5.3 as a Python module, ~430 MB, Python 3.13). Not in the setup script yet.
- EEVEE does not work here (no GPU/EGL). Use Cycles on CPU: 24 samples + denoise, 540x960 ≈ 2.5 s per frame on 4 cores (5 s clip at 24 fps ≈ 5 min).
- `python3 blender/stadium_test.py /path/out_` renders frames 1, 24, 48 of a blocky stadium with an orbiting camera.
- Use for: 3D establishing shots / transitions (stadium fly-around, bus, trophy). Characters stay 2D canvas.
