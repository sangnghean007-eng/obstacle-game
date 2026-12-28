"""The owner's standing demands, ticked one by one on the exact film.   python3 bang.py film.mp4 bang.json   writes an empty list to fill in
Every line needs "giay" (seconds in this film where it can be seen or heard) and "bang_chung" (what is there, in your own words, for this film).
An empty line, a line that still says something is missing, a known fault, or a list made for another file stops the export.
MUC mirrors /channel_private/must-have.md in the project memory: when a line is added there, add it here."""
import sys,os,json,re,hashlib
MUC={'1':'0,1 giây đầu là ảnh bìa','2':'Lời dẫn dắt người xem: câu đầu là câu hỏi hỏi thẳng họ, có điều treo lại, có bất ngờ, không kể đều đều','3':'Chữ trên màn hình suốt phim, có cả câu hỏi',
'4':'Mỗi nhân vật một giọng có cảm xúc, tiếng lúc to lúc nhỏ, không thì thầm, dồn tới cao trào','5':'Mọi cầu thủ đều cử động, không đơ, không nhòe, không giật; đã xem khung liên tiếp của mọi đoạn chạy',
'6':'Áo quần đủ và đúng theo ảnh của chính trận đó: tên, số, logo, màu, giày, bóng, tóc','7':'Từng người đúng hướng, đúng hành động, đúng chân; không cụt đầu, không hỏng khớp, không vô ý nhìn ống kính',
'8':'Góc máy như trận thật, hợp khung dọc, thấy cả tình huống, đủ lâu để hiểu','9':'Sự kiện đã kiểm từ 2 nguồn, bám sát trận, kể kiểu châm biếm phóng đại','10':'Hơn tập trước ở ít nhất một điểm nêu tên',
'11':'Không cảnh nào kém bản trước mà chủ kênh đã thích','12':'Không gì giãn như cao su; tay nắm thật vào thứ đang kéo','13':'Cuốn: khoảnh khắc lớn đến ngay giây đầu, cảnh nào cũng còn điều chờ trả lời',
'14':'Chuyển động dựng từ video thật, mỗi người một kiểu, không lộ chỗ ghép','15':'Cơ thể cân đối ở MỌI người, cả người nhỏ phía xa: đùi, tay chân bên xa bằng bên gần; đã phóng to từng cảnh'}
THIEU=re.compile(r'\b(thiếu|chưa|còn lỗi|sẽ (sửa|làm|thêm)|để sau|todo|tbd|missing|not yet|n/a)\b',re.I)
def ma(film):
    h=hashlib.md5()
    with open(film,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return h.hexdigest()
def soat(film,path,T):
    """-> list of (seconds, what is wrong)"""
    try: B=json.load(open(path)); D=B.get('muc',{})
    except Exception as e: return [(0,f'không đọc được bảng đánh dấu {path}: {e}')]
    out=[]; seen={}
    if B.get('ma')!=ma(film): out.append((0,'bảng đánh dấu làm cho một file khác: xem lại từng dòng trên đúng bản này (python3 bang.py)'))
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
    if len(sys.argv)!=3: print(__doc__); sys.exit(2)
    f,o=sys.argv[1:]
    if os.path.exists(o): os.replace(o,o+'.cu'); print('bảng cũ giữ ở',o+'.cu')
    json.dump(dict(phim=os.path.basename(f),ma=ma(f),loi_da_biet=None,muc={k:dict(viec=v,giay=[],bang_chung='') for k,v in MUC.items()}),open(o,'w'),ensure_ascii=False,indent=1); print('đã tạo',o)
