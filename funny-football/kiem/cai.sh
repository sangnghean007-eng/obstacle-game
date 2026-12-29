#!/bin/bash
# Once per new container (about 1 minute): the free tools and models kiem.py needs. Nothing here costs credits.
set -e; T=$(cd "$(dirname "$0")" && pwd); M=${KIEM_MODELS:-$HOME/.cache/kiem}; mkdir -p "$M"; cd "$M"
python3 -c 'import cv2,numpy,sherpa_onnx' 2>/dev/null || pip install -q opencv-python-headless numpy sherpa-onnx 2>&1 | grep -v WARNING || true
get() { [ -s "$1" ] || { curl -fsSL --retry 3 -o "$1.part" "$2" && mv "$1.part" "$1"; }; }
get yunet.onnx https://media.githubusercontent.com/media/opencv/opencv_zoo/main/models/face_detection_yunet/face_detection_yunet_2023mar.onnx
P=sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8
if [ ! -s $P/tokens.txt ]; then get p.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/$P.tar.bz2; tar xjf p.tar.bz2; rm p.tar.bz2; fi
python3 -c 'import onnxruntime' 2>/dev/null || pip install -q onnxruntime 2>&1 | grep -v WARNING || true
python3 -c 'import sys; sys.path.insert(0,sys.argv[1]); import dang; dang.tai()' "$T"
echo "kiem ready: $M"
