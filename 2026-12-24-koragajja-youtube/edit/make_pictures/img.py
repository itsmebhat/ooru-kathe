# python3 img.py [seed] S05 S06 ... : pictures/Sxx.png. Skips the ones that exist unless a seed is given
import torch,time,sys,os
from diffusers import ZImagePipeline,ZImageTransformer2DModel,AutoencoderKL,FlowMatchEulerDiscreteScheduler
D='/opt/ai/zi'; a=sys.argv[1:]; seed=int(a.pop(0)) if a and a[0].isdigit() else None; E=torch.load('emb.pt'); ids=a or list(E); os.makedirs('pictures',exist_ok=True)
W=int(os.environ.get('W',1152)); H=int(os.environ.get('H',480)); t=time.time()
tr=ZImageTransformer2DModel.from_single_file('/opt/ai/zc/split_files/diffusion_models/z_image_turbo_bf16.safetensors',config=D,subfolder='transformer',torch_dtype=torch.bfloat16)
pipe=ZImagePipeline(scheduler=FlowMatchEulerDiscreteScheduler.from_pretrained(D+'/scheduler'),vae=AutoencoderKL.from_pretrained(D+'/vae',torch_dtype=torch.float32),text_encoder=None,tokenizer=None,transformer=tr); pipe.set_progress_bar_config(mininterval=5)
print('loaded',round(time.time()-t),flush=True)
for k in ids:
    f=f'pictures/{k}.png'
    if seed is None and os.path.exists(f): continue
    t=time.time()
    with torch.no_grad(): im=pipe(prompt_embeds=E[k],width=W,height=H,num_inference_steps=8,guidance_scale=0.0,generator=torch.Generator().manual_seed(seed or 7+int(k[1:])),output_type='latent').images; z=(im.float()/pipe.vae.config.scaling_factor)+pipe.vae.config.shift_factor; x=pipe.vae.decode(z,return_dict=False)[0]; pipe.image_processor.postprocess(x)[0].save(f)
    print(k,round(time.time()-t),'s',flush=True)
