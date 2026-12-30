# tải FastWan2.2-TI2V-5B (mở, miễn phí) về /tmp/w, khoảng 21 GB, 5-8 phút; rồi python te.py loi.json nhung.pt; python gen.py viec.json nhung.pt
# máy ảo python: pip install torch(cpu) diffusers transformers accelerate safetensors sentencepiece opencv-python-headless
mkdir -p /tmp/w/{tk,t,te,vae,fw} && cd /tmp/w; B=https://huggingface.co/FastVideo/FastWan2.2-TI2V-5B-FullAttn-Diffusers/resolve/main
g(){ for k in 1 2 3 4 5 6 7 8; do curl -sSfL -C - -o $2 $B/$1 && return; sleep $((k*15)); done; }
for f in tokenizer.json tokenizer_config.json special_tokens_map.json spiece.model; do g tokenizer/$f tk/$f; done
g transformer/config.json t/config.json; g vae/config.json vae/config.json; g text_encoder/config.json te/config.json; g text_encoder/model.safetensors.index.json te/model.safetensors.index.json
for i in 1 2 3; do g text_encoder/model-0000$i-of-00003.safetensors te/model-0000$i-of-00003.safetensors; done
g vae/diffusion_pytorch_model.safetensors vae/diffusion_pytorch_model.safetensors; g transformer/diffusion_pytorch_model.safetensors t/diffusion_pytorch_model.safetensors
curl -sSfL -o taehv.py https://raw.githubusercontent.com/madebyollin/taehv/main/taehv.py; curl -sSfL -o taew2_2.pth https://raw.githubusercontent.com/madebyollin/taehv/main/taew2_2.pth; echo XONG
