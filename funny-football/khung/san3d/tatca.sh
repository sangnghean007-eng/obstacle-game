# bash tatca.sh thư_mục_ra : mọi góc máy trong phim (GAP=2 vẽ gấp đôi)
cd "$(dirname "$0")"; python3 -c "from san import CANH;print(*CANH,sep='\n')" | xargs -P3 -n6 python3 san.py $1
