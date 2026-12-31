# bash tatca.sh thư_mục_ra : cả 12 góc, tâm trạng khán giả đúng từng cảnh
cd "$(dirname "$0")"; mkdir -p $1
(KHAN=/tmp/san/khan-lo.png python3 san.py $1 1a 2b 4b)&
(KHAN=/tmp/san/khan-lo.png python3 san.py $1 2a 4d 6a)&
(BIEN=${B4:-1.75} KHAN=/tmp/san/khan-hut.png python3 san.py $1 4e; KHAN=/tmp/san/khan-hut.png python3 san.py $1 3b 6c)&
(KHAN=/tmp/san/khan-vui.png python3 san.py $1 7a 8a)&
wait
