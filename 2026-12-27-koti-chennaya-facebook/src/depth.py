import torch,glob,os,numpy as np
from PIL import Image
from transformers import AutoImageProcessor,AutoModelForDepthEstimation
I='depth-anything/Depth-Anything-V2-Small-hf';p=AutoImageProcessor.from_pretrained(I);m=AutoModelForDepthEstimation.from_pretrained(I);torch.set_num_threads(2)
for f in sorted(glob.glob('up/*.jpg')):
    o=f.replace('.jpg','.npy')
    if os.path.exists(o):continue
    im=Image.open(f).convert('RGB');im.thumbnail((1500,1100))
    with torch.inference_mode():d=m(**p(images=im,return_tensors='pt')).predicted_depth[0].numpy()
    np.save(o,((d-d.min())/(d.max()-d.min())).astype(np.float32));print(f,d.shape,flush=True)
