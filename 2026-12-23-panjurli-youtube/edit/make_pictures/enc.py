# text embeddings for every picture prompt (Z-Image)
import torch,time
from shots import P,LOOK
from diffusers import ZImagePipeline
from transformers import AutoTokenizer,AutoModel
import json
t=time.time(); D='/opt/ai/zi'
tok=AutoTokenizer.from_pretrained(D+'/tokenizer'); te=AutoModel.from_pretrained(D+'/text_encoder',torch_dtype=torch.bfloat16)
pipe=ZImagePipeline(scheduler=None,vae=None,text_encoder=te,tokenizer=tok,transformer=None)
E={}
with torch.no_grad():
    for k,(p,_) in P.items(): E[k]=pipe.encode_prompt(p[0].upper()+p[1:]+LOOK+" No text, no watermark.",device='cpu',do_classifier_free_guidance=False)[0]
torch.save(E,'emb.pt'); print(len(E),'encoded',round(time.time()-t),'s')
