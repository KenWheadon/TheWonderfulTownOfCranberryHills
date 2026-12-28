"""keeps only what the inker needs of the two renders"""
import numpy as np,os
from exr import load
def pack(D,p):
    b=load(D+p+'_b.exr'); g=load(D+p+'_g.exr'); G=lambda c,k:c[k] if k in c else c['View Layer.'+k]
    np.savez(D+p+'.npz',mi=g['Material Index.X'].astype(np.uint16),oi=g['Object Index.X'].astype(np.uint16),n=np.stack([g['Normal.'+k] for k in'XYZ'],2).astype(np.float16),z=np.minimum(g['Depth.Z'],1e4).astype(np.float32),alb=g['Diffuse Color'].astype(np.float16),lit=np.clip(b['Diffuse Direct']+b['Diffuse Indirect'],0,1e3).astype(np.float16),emi=np.clip(b['Emission'],0,1e3).astype(np.float16),glo=np.clip(b['Glossy Direct'],0,1e3).astype(np.float16))
    os.remove(D+p+'_b.exr'); os.remove(D+p+'_g.exr')
