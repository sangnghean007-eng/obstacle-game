"""The owner's standing demands, ticked one by one on the exact film.   python3 bang.py film.mp4 bang.json   writes an empty list to fill in
   python3 bang.py --soi film.mp4   did this file come through xuat.sh?
Every line needs "giay" (seconds in this film where it can be seen or heard) and "bang_chung" (what is there, in your own words, for this film).
An empty line, a line that still says something is missing, a known fault, or a list made for another file stops the export.
MUC mirrors /channel_private/must-have.md in the project memory: when a line is added there, add it here."""
import sys,os,json,re,hashlib,subprocess
MUC={'1':'0,1 giây đầu là ảnh bìa','2':'Lời dẫn dắt người xem: câu đầu là câu hỏi hỏi thẳng họ, có điều treo lại, có bất ngờ, không kể đều đều','3':'Chữ trên màn hình suốt phim, có cả câu hỏi',
'4':'Mỗi nhân vật một giọng có cảm xúc, tiếng lúc to lúc nhỏ, không thì thầm, dồn tới cao trào','5':'Mọi cầu thủ đều cử động, không đơ, không nhòe, không giật; đã xem khung liên tiếp của mọi đoạn chạy',
'6':'Áo quần đủ và đúng theo ảnh của chính trận đó: tên, số, logo, màu, giày, bóng, tóc','7':'Từng người đúng hướng, đúng hành động, đúng chân; không cụt đầu, không hỏng khớp, đủ hai tay đủ ngón, hai chân, hai giày, không tay lạ, không bị cỏ hay mép hình nuốt (đã phóng to và điểm từng người), không vô ý nhìn ống kính',
'8':'Góc máy như trận thật, hợp khung dọc, thấy cả tình huống, đủ lâu để hiểu','9':'Sự kiện đã kiểm từ 2 nguồn, bám sát trận, kể kiểu châm biếm phóng đại','10':'Hơn tập trước ở ít nhất một điểm nêu tên',
'11':'Không cảnh nào kém bản trước mà chủ kênh đã thích','12':'Không gì giãn như cao su; tay nắm thật vào thứ đang kéo','13':'Cuốn: khoảnh khắc lớn đến ngay giây đầu, cảnh nào cũng còn điều chờ trả lời',
'14':'Chuyển động dựng từ video thật (bảng nguon.json đã điền trước khi dựng), mỗi người một kiểu, không lộ chỗ ghép; quần là MỘT chiếc (hai ống cùng kiểu, liền hông), không hở đùi, không răng cưa, hai chân cùng màu da; đã xem tấm soi 12 khung mỗi giây của TỪNG người (soi.json)','15':'Cơ thể cân đối ở MỌI người, cả người nhỏ phía xa: đùi, tay chân bên xa bằng bên gần; đã phóng to từng cảnh',
'16':'Instagram dịch được đa ngôn ngữ: một file dùng chung mọi nơi, không nhạc dưới lời, nhạc chỉ ở chỗ không ai nói; ghi số đo của tieng_ig.py',
'17':'Người xem được đoán nhiều lần và có ít nhất một lần đoán sai; cú xoay chuyển là chuyện có thật trong hồ sơ trận. Ghi giây từng chỗ đoán và người xem mù đã đoán gì',
'18':'Phim cho người lớn mê bóng đá, không giống phim con nít: trận thật dẫn chuyện, trò phóng đại trong CỐT TRUYỆN nhiều nhất một lần và thoáng qua, lời sắc và có ý mỉa. NHƯNG mặt và dáng luôn là biếm họa phóng đại, nhìn nhận ra ai và buồn cười; nghiêm túc như áp phích cũng trượt. Ghi người xem mù nói phim dành cho lứa tuổi nào và có gửi bạn bè không',
'19':'Chất lượng: đã đặt khung hình cạnh phim Messi (ep73) và phim gần nhất, đẹp và cuốn hơn thấy rõ','20':'Đúng trận, đúng sự kiện: không bịa trò hình ảnh; chi tiết không có nguồn đã báo chủ kênh','21':'Người vẫn là biếm họa mức vừa, nhận ra ai, cho người lớn','22':'Không người nào thiếu gì, toàn thân: đầu, tai, đủ tay chân, giày chạm cỏ, tên, số, logo; đã phóng to TỪNG người ở TỪNG cảnh'}
THIEU=re.compile(r'\b(thiếu|chưa|còn lỗi|sẽ (sửa|làm|thêm)|để sau|todo|tbd|missing|not yet|n/a)\b',re.I)
def ma(film):
    """code of the picture and sound alone: the shared folder writes a C2PA mark into every mp4 it stores, which changes the file but not the film"""
    return 'av:'+subprocess.run(['ffmpeg','-v','error','-i',film,'-map','0:v','-map','0:a?','-c','copy','-f','md5','-'],stdout=-1,check=True).stdout.decode().strip().split('=')[1]
def khop(film,c):
    """does this code belong to this film? Codes without "av:" are of the old kind, md5 of the whole file"""
    c=str(c or '')
    if c.startswith('av:'): return c==ma(film)
    h=hashlib.md5()
    with open(film,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return c==h.hexdigest()
def soi(film):
    """did this file come through xuat.sh? -> (yes or no, why)"""
    p=os.path.splitext(film)[0]+'.da-kiem.json'
    if not os.path.exists(p): return False,'không có tờ '+os.path.basename(p)
    k=json.load(open(p)); return (True,f"đã kiểm {k.get('luc')}"+(', đoạn thử' if k.get('doan_thu') else '')) if khop(film,k.get('ma')) else (False,'tờ da-kiem.json là của một bản khác')
def soat(film,path,T):
    """-> list of (seconds, what is wrong)"""
    try: B=json.load(open(path)); D=B.get('muc',{})
    except Exception as e: return [(0,f'không đọc được bảng đánh dấu {path}: {e}')]
    out=[]; seen={}
    if not khop(film,B.get('ma')): out.append((0,'bảng đánh dấu làm cho một file khác: xem lại từng dòng trên đúng bản này (python3 bang.py)'))
    if B.get('loi_da_biet')!=[]: out.append((0,'"loi_da_biet" phải là danh sách rỗng []: sửa hết lỗi đã biết rồi mới xuất'))
    for k,ten in MUC.items():
        q=D.get(k) or {}; g=q.get('giay'); s=str(q.get('bang_chung') or '').strip(); no=lambda w:out.append((0,f'mục {k} ({ten}): {w}'))
        if not s or not g: no('còn trống'); continue
        if not isinstance(g,list) or not all(type(t) in(int,float) and 0<=t<=T for t in g): no('"giay" phải là các mốc giây nằm trong phim'); continue
        if THIEU.search(s): no(f'còn ghi "{THIEU.search(s)[0]}"'); continue
        if len(s)<15: no('bằng chứng quá ngắn, hãy ghi thấy gì ở mốc đó'); continue
        if s.lower() in seen: no(f'chép y nguyên mục {seen[s.lower()]}'); continue
        seen[s.lower()]=k
    return out
if __name__=='__main__':
    if len(sys.argv)==3 and sys.argv[1]=='--soi': ok,w=soi(sys.argv[2]); print('ĐÚNG:' if ok else 'KHÔNG:',w); sys.exit(0 if ok else 1)
    if len(sys.argv)!=3: print(__doc__); sys.exit(2)
    f,o=sys.argv[1:]
    if os.path.exists(o): os.replace(o,o+'.cu'); print('bảng cũ giữ ở',o+'.cu')
    json.dump(dict(phim=os.path.basename(f),ma=ma(f),loi_da_biet=None,muc={k:dict(viec=v,giay=[],bang_chung='') for k,v in MUC.items()}),open(o,'w'),ensure_ascii=False,indent=1); print('đã tạo',o)
