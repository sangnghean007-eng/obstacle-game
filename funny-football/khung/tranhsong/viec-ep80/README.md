# Chạy chuyển động cho phim MU 2-0 Sunderland, chia bốn máy
Mã cũng có trên nhánh claude/project-thread-hb7f59, funny-football/khung/tranhsong/. Mọi thứ cần chạy đã nằm ngay ở đây, KHÔNG cần tải bộ đọc chữ (11 GB): câu lệnh đã đổi sẵn thành nhung.pt.
1. `df -h /tmp; free -g` cần khoảng 14 GB đĩa, 9 GB bộ nhớ.
2. `python3 -m venv /tmp/fx/v; /tmp/fx/v/bin/pip install torch diffusers transformers accelerate safetensors opencv-python-headless numpy ftfy`
3. `bash tai.sh` (mô hình 10 GB và bộ mã hóa 2,8 GB vào /tmp/w, vài phút).
4. `mkdir -p /tmp/w/fw/ra; cp gen.py i8.py nhung.pt viec-N.json /tmp/w/fw/; cd /tmp/w/fw; nohup /tmp/fx/v/bin/python gen.py viec-N.json nhung.pt > g.log 2>&1 &`
   Khoảng 6 phút một cảnh 33 khung, 9 phút một cảnh 49 khung (4 nhân). Không chạy việc nặng khác cùng lúc.
5. Xong cảnh nào chép NGAY cả /tmp/w/fw/ra/<tên>.mp4 và <tên>.pt sang ../clip-phu/ (luồng chính cần .pt để giải nén lại cho nét).
Phần việc: viec-1.json luồng chính (d1a d1b d1d d2a d2c d2d); viec-2.json cảnh 7-12 (d3a d3b d3c d3d d4b d5a); viec-3.json cảnh 13-18 (d4d d5d d4a d5c d6b d2b); viec-4.json cảnh 19-23 (d4c d5b d6a d1c d6c).
Nếu làm xong phần mình mà còn giờ: chạy lại từng cảnh với "hat":2 và "ten" thêm đuôi _2 để có bản chọn.
Không cần sửa, soi hay báo từng cảnh; luồng chính tự lấy clip. Xong hết thì nhắn luồng chính một câu.
