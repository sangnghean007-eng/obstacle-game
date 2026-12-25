# paint2d: finished paintings brought to life by code (0 credits)
One painting per moment (figure drawn whole) → layers → bones → camera with real depth.
1. `prep/` (run in one work folder; models from huggingface.co: Xenova/sam-vit-base, Carve/LaMa-ONNX, onnx-community/depth-anything-v2-small): `enc.py` + `seg.py`/`parts.py` cut figures from a few clicked points; `lay.py` paints the background behind them; `exp.py`/`prep2.py` write layers + light maps + `l.json` to `cast/<set>/paint/`.
2. `engine.js` (WebGL): bones bend skin only near a joint (weight 0 at the cut edge, so no seam), parallax, light on the figures, crowd, true motion blur, glow.
3. `shots.js` poses and cameras; `render.js <out> <shot> <first> <last+1> [step] [scale] [fast]` (about 2 s a full frame, 0.1 s a preview); `comp.py <frames> <out.mp4>` adds score, captions and `mix.py` sound.
Paintings needed: whole figure, limbs clear of the body, same place and light in every painting of a play; two paintings (wind-up, strike) for a big move, joined in the fastest frames.
