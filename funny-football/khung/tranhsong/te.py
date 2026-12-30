import torch,json,sys,time
from transformers import AutoTokenizer,UMT5EncoderModel
torch.set_num_threads(4)
tk=AutoTokenizer.from_pretrained('/tmp/w/tk'); P=json.load(open(sys.argv[1])); t=time.time()
m=UMT5EncoderModel.from_pretrained('/tmp/w/te',dtype=torch.bfloat16,low_cpu_mem_usage=True).eval(); print('nap',time.time()-t,flush=True)
O={}
with torch.no_grad():
    for k,p in P.items():
        i=tk(p,return_tensors='pt',truncation=True,max_length=512); e=m(input_ids=i.input_ids,attention_mask=i.attention_mask).last_hidden_state[0].float()
        z=torch.zeros(512,4096); z[:len(e)]=e; O[k]=z; print(k,len(e),time.time()-t,flush=True)
torch.save(O,sys.argv[2])
