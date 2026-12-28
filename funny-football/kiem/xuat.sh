#!/bin/bash
# The only door out:  xuat.sh <finished.mp4> <film.json> <where/it/goes.mp4>
# Checks the finished film; copies it to its place only when there is no fault. A picture of the faults and the list are left beside the source file.
set -e; T=$(cd "$(dirname "$0")" && pwd); [ $# = 3 ] || { sed -n 2,3p "$0"; exit 2; }
[ -s "${KIEM_MODELS:-$HOME/.cache/kiem}/yunet.onnx" ] && python3 -c 'import cv2,sherpa_onnx' 2>/dev/null || bash "$T/cai.sh"
python3 - "$2" <<'P' || exit 1
import json,sys
k=json.load(open(sys.argv[1])); m=[q for q in('cover','script','bang') if not k.get(q)]
if m: print('KHÔNG XUẤT: film.json thiếu',', '.join(m)); 'bang' in m and print('  bang: python3 bang.py phim.mp4 bang.json, điền từng dòng, rồi ghi "bang": "bang.json" vào film.json'); sys.exit(1)
P
rm -f "${1%.mp4}.loi.jpg"; if OPENCV_LOG_LEVEL=ERROR python3 "$T/kiem.py" "$1" "$2" --sheet "${1%.mp4}.loi.jpg" --json "${1%.mp4}.kiem.json"; then mkdir -p "$(dirname "$3")"; cp "$1" "$3"; echo "đã xuất: $3"; else echo "chưa xuất. Xem ${1%.mp4}.loi.jpg (mỗi ô: trước | sau), sửa rồi chạy lại."; exit 1; fi
