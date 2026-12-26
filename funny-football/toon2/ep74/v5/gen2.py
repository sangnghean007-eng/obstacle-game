import sys,json,time
from stable_diffusion_cpp import StableDiffusion
job=json.load(open(sys.argv[1]))
sd=StableDiffusion(diffusion_model_path='dl/z.gguf',llm_path='dl/q.gguf',vae_path='dl/ae.st',diffusion_flash_attn=True,verbose=True,n_threads=4)
for j in job:
    t=time.time()
    im=sd.generate_image(prompt=j['p'],width=j['w'],height=j['h'],cfg_scale=1.0,sample_steps=j.get('n',8),seed=j.get('s',7),vae_tiling=True,vae_tile_size='48x48',vae_tile_overlap=.4)
    im[0].save(j['o']);print(j['o'],time.time()-t,flush=True)
