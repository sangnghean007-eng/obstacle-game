#!/bin/bash
# The only door out:  xuat.sh <finished.mp4> <film.json> <where/it/goes.mp4>          a trial scene:  xuat.sh --thu <scene.mp4> <film.json> <where/it/goes.mp4>
# Checks the film; copies it to its place only when there is no fault. A picture of the faults and the list are left beside the source file.
# The first run makes <film>.soi-N.jpg (every man enlarged, 12 a second) and <film>.soi.json: look at every man, write what you saw, run again.
# A trial needs only "nguon" in film.json (no cover, script or ticked list), but is watched the same way. Beside the exported file: <name>.da-kiem.json. python3 bang.py --soi <file.mp4> says whether they belong together. If not, it did not come through here, do not send it.
set -e; T=$(cd "$(dirname "$0")" && pwd); THU=; [ "$1" = --thu ] && { THU=--thu; shift; }; [ $# = 3 ] || { sed -n 2,5p "$0"; exit 2; }
[ -s "${KIEM_MODELS:-$HOME/.cache/kiem}/yunet.onnx" ] && ls "${KIEM_MODELS:-$HOME/.cache/kiem}"/nguoi/rtmpose* >/dev/null 2>&1 && python3 -c 'import cv2,sherpa_onnx,onnxruntime' 2>/dev/null || bash "$T/cai.sh"
python3 - "$2" $THU <<'P' || exit 1
import json,sys
k=json.load(open(sys.argv[1])); m=[q for q in(('nguon',) if len(sys.argv)>2 else('cover','script','bang','nguon')) if not k.get(q)]
if m:
    print('KHÔNG XUẤT: film.json thiếu',', '.join(m))
    for q,w in(('bang','các yêu cầu của chủ kênh'),('nguon','chuyển động của từng người lấy từ đâu')):
        if q in m: print(f'  {q} ({w}): python3 {q}.py phim.mp4 {q}.json, điền từng dòng, rồi ghi "{q}": "{q}.json" vào film.json')
    sys.exit(1)
P
rm -f "${1%.mp4}.loi.jpg"; if OPENCV_LOG_LEVEL=ERROR python3 "$T/kiem.py" "$1" "$2" --sheet "${1%.mp4}.loi.jpg" --json "${1%.mp4}.kiem.json" $THU; then mkdir -p "$(dirname "$3")"; cp "$1" "$3"
python3 - "$3" "${1%.mp4}.kiem.json" "$T" "$THU" <<'P'
import sys,json,time; sys.path.insert(0,sys.argv[3]); from bang import ma
f,k=sys.argv[1:3]; k=json.load(open(k)); json.dump(dict(phim=f.split('/')[-1],ma=ma(f),luc=time.strftime('%Y-%m-%d %H:%M UTC',time.gmtime()),doan_thu=bool(sys.argv[4]),can_nhin_lai=[q for q in k['faults'] if q['level']!='LOI']),open(f[:-4]+'.da-kiem.json','w'),ensure_ascii=False,indent=1)
P
echo "đã xuất: $3 (kèm ${3%.mp4}.da-kiem.json)"; else echo "chưa xuất. Xem ${1%.mp4}.loi.jpg (mỗi ô: trước | sau), sửa rồi chạy lại. Tấm soi từng người: ${1%.mp4}.soi-*.jpg, ghi vào ${1%.mp4}.soi.json"; exit 1; fi
