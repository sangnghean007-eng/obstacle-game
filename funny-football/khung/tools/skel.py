#!/usr/bin/env python3
"""Finds the joints of every drawing in m/ and writes skel.js (used by core/puppet.js). In the episode folder: python3 ../tools/skel.py [skip-prefix ...]
Needs: pip install mediapipe, apt libegl1 libgles2, and the free model pose_landmarker_heavy.task in $POSE (default /tmp/w/pose.task):
https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_heavy/float16/latest/pose_landmarker_heavy.task
Corrections by hand go into skel_fix.json: {"A_1": {"KL": [x, y]}}. Letters: S shoulder, L elbow, W wrist, H hip, K knee, F ankle, T toe, E ear, N nose; second letter L or R."""
import cv2, numpy as np, json, glob, os, sys, mediapipe as mp
from mediapipe.tasks import python as P
from mediapipe.tasks.python import vision as V
D = V.PoseLandmarker.create_from_options(V.PoseLandmarkerOptions(base_options=P.BaseOptions(model_asset_path=os.environ.get('POSE', '/tmp/w/pose.task')), min_pose_detection_confidence=.1, min_pose_presence_confidence=.1))
IX = dict(N=0, EL=7, ER=8, SL=11, SR=12, LL=13, LR=14, WL=15, WR=16, HL=23, HR=24, KL=25, KR=26, FL=27, FR=28, TL=31, TR=32); out = {}
FIX = json.load(open('skel_fix.json')) if os.path.exists('skel_fix.json') else {}
for f in sorted(glob.glob('m/*.png')):
    n = os.path.basename(f)[:-4]
    if any(n.startswith(s) for s in sys.argv[1:]): continue
    q = cv2.imread(f, -1); a = q[..., 3:] / 255.; bg = (150, 170, 160); b = (q[..., :3] * a + np.array(bg) * (1 - a)).astype(np.uint8); h, w = b.shape[:2]; p = 200
    b = cv2.copyMakeBorder(b, p, p, p, p, cv2.BORDER_CONSTANT, value=bg); r = D.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(b, cv2.COLOR_BGR2RGB)))
    if not r.pose_landmarks: print('no man found in', n); continue
    L = r.pose_landmarks[0]; out[n] = {k: [round(L[i].x * (w + 2 * p) - p), round(L[i].y * (h + 2 * p) - p)] for k, i in IX.items()}; out[n].update(FIX.get(n, {})); out[n]['size'] = [w, h]
open('skel.js', 'w').write('// joints found by tools/skel.py\nconst SKEL = {\n' + ''.join(f'  {k}: {json.dumps(v)},\n' for k, v in out.items()) + '};\n'); print(len(out), 'drawings')
