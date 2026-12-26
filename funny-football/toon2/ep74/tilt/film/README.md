# Opening scene of "the tilting pitch"
- `./stills.sh out.jpg 0 20 40` quick look; `./build.sh <workdir> <out.mp4>` full render, 240 frames, about 8 minutes on 4 cores.
- `python3 vo.py <kokoro.onnx> <voices.bin> <dir>` narrator (bm_george used, kept in `vo/`); `python3 sound.py vo out.wav` everything else.
- `kit.js`: `pitch({phi, pv, edge})` rolls the ground alone and breaks its edge. `scene.js`: figures stand in slab coordinates (`fig`, `slab`), so they tilt with it.
- `prep/`: cut.py, parts.py, clean.py cut `../sheet1.png` (needs SAM and LaMa ONNX); night.py recolours cast/r70/bg/wide.jpg to Brazil; ball.py makes the ball. They use /tmp/w paths.
