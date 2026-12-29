import onnxruntime as o,numpy as np,cv2
so=o.SessionOptions(); so.intra_op_num_threads=4
_e=_d=None
def ses():
    global _e,_d
    if _e is None: _e=o.InferenceSession('/tmp/mod/vision_encoder.onnx',so); _d=o.InferenceSession('/tmp/mod/prompt_encoder_mask_decoder.onnx',so)
    return _e,_d
class Sam:
    def __init__(s,img,box):
        x0,y0,x1,y1=box; s.o=(x0,y0); c=img[y0:y1,x0:x1]; s.c=c; h,w=c.shape[:2]; s.k=1024/max(h,w); r=cv2.resize(c,(round(w*s.k),round(h*s.k)),interpolation=cv2.INTER_AREA if s.k<1 else cv2.INTER_CUBIC)[...,::-1].astype('f4')
        s.rh,s.rw=r.shape[:2]; r=(r-[123.675,116.28,103.53])/[58.395,57.12,57.375]; p=np.zeros((1024,1024,3),'f4'); p[:s.rh,:s.rw]=r; e,_=ses(); s.f=e.run(None,{'pixel_values':p.transpose(2,0,1)[None].astype('f4')}); s.full=img.shape[:2]
    def cat(s,pos,neg=(),refine=6,pick=None):
        P=np.array([[(x-s.o[0])*s.k,(y-s.o[1])*s.k] for x,y in list(pos)+list(neg)],'f4')[None,None]; L=np.array([1]*len(pos)+[0]*len(neg),'i8')[None,None]
        _,d=ses(); iou,m=d.run(None,{'input_points':P,'input_labels':L,'image_embeddings':s.f[0],'image_positional_embeddings':s.f[1]}); i=int(np.argmax(iou[0,0])) if pick is None else pick
        q=cv2.resize(m[0,0,i],(1024,1024),interpolation=cv2.INTER_CUBIC)[:s.rh,:s.rw]; h,w=s.c.shape[:2]; q=cv2.resize(q,(w,h),interpolation=cv2.INTER_CUBIC); b=(q>0).astype('u1')
        if refine:
            k=np.ones((3,3),'u1'); g=np.where(b>0,cv2.GC_PR_FGD,cv2.GC_PR_BGD).astype('u1'); g[cv2.erode(b,k,iterations=refine)>0]=cv2.GC_FGD; g[cv2.dilate(b,k,iterations=refine)==0]=cv2.GC_BGD
            cv2.grabCut(s.c,g,None,np.zeros((1,65)),np.zeros((1,65)),2,cv2.GC_INIT_WITH_MASK); b=((g==1)|(g==3)).astype('u1')
        out=np.zeros(s.full,'u1'); out[s.o[1]:s.o[1]+h,s.o[0]:s.o[0]+w]=b*255; return out,iou[0,0]
