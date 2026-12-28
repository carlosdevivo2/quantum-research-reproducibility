"""Regenerate the state ensemble from the sampling manifest. Dimensionless times."""
import os
for key in ['OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS']:os.environ[key]='1'
from pathlib import Path
import numpy as np, pandas as pd
from scipy.linalg import eigh
from scipy.special import entr
BASE=Path(__file__).resolve().parent
OUT=BASE/'results'
OUT.mkdir(exist_ok=True)
INPUT=BASE/'inputs'
MODELS=['random','local','weakly_interacting','strongly_interacting','integrable']
def adj(a):return a.swapaxes(-1,-2).conj()
def herm(a):return (a+adj(a))/2
ev=np.linalg.eigvalsh
def root(a):
    v,u=np.linalg.eigh(herm(a))
    return (u*np.sqrt(v.clip(0))[...,None,:])@adj(u)
def entropy(a):return entr(ev(herm(a)).clip(0)).sum(-1)
def trdist(delta):return abs(ev(herm(delta))).sum(-1)/2
def pauli(site,op):
    return np.kron(np.kron(np.eye(2**site),op),np.eye(2**(7-site)))
x,y,z=[np.array(k,complex) for k in ([[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]])]
def bonds(ops):
    return np.array([np.kron(np.kron(np.eye(2**s),sum(np.kron(v,v) for v in ops)),np.eye(2**(6-s))) for s in range(7)])
zz=np.array([pauli(s,z) for s in range(8)])
xyz=bonds([x,y,z])
xx_yy=bonds([x,y]).sum(0)
def statepath(model,seed,t,return_spec=False):
    rng=np.random.default_rng(seed)
    if model=='random':
        H=herm(rng.standard_normal((256,256))+1j*rng.standard_normal((256,256)))
    elif model=='integrable':H=xx_yy
    else:
        j,h={'weakly_interacting':(.2,1.),'strongly_interacting':(2.,.3),'local':(1.,.5)}[model]
        H=np.tensordot(rng.normal(j,.3*j,7),xyz,axes=1)+np.tensordot(rng.normal(0,h,8),zz,axes=1)
    e,V=eigh(H,driver='evr')
    e=e/(e[-1]-e[0])
    r=np.random.default_rng(seed+10000)
    a,b=[r.normal(size=16)+1j*r.normal(size=16) for k in range(2)]
    psi=np.kron(a,b)
    psi/=np.linalg.norm(psi)
    coeff=V.conj().T@psi
    u=(np.exp(-1j*np.outer(t,e))*coeff)@V.T
    m=u.reshape(-1,16,16)
    if return_spec:return m@adj(m),e,V,coeff
    return m@adj(m)
def sampling():
    df=pd.read_csv(INPUT/'sampling.csv',float_precision='round_trip')
    assert (df.raw_index.values==np.arange(10000)).all()
    return df
def states():
    rh=np.empty((10000,16,16),complex)
    for tid,g in sampling().groupby('trajectory_id',sort=False):
        model,s=tid.split('::seed=')
        rh[g.raw_index]=statepath(model,int(s),g.generator_time.to_numpy())
    return rh
