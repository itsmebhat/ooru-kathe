import torch,sys
from shots import P,LOOK
from diffusers import ZImagePipeline
from transformers import AutoTokenizer,AutoModel
D='/opt/ai/zi'; E=torch.load('emb.pt'); te=AutoModel.from_pretrained(D+'/text_encoder',dtype=torch.bfloat16)
pipe=ZImagePipeline(scheduler=None,vae=None,text_encoder=te,tokenizer=AutoTokenizer.from_pretrained(D+'/tokenizer'),transformer=None)
with torch.no_grad():
    for k in sys.argv[1:]: p=P[k][0]; E[k]=pipe.encode_prompt(p[0].upper()+p[1:]+LOOK+" No text, no watermark.",device='cpu',do_classifier_free_guidance=False)[0]; print(k,flush=True)
torch.save(E,'emb.pt')
