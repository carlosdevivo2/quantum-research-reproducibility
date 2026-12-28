"""Prepare a directional token from the input and generator only.
The two-point and centered tests are run on 200 exploratory paths and 1,000 separate checks.
"""
from model import *
from temporal import difference

def run():
    rows=[]
    times=np.array([0.1,1.,5.,15.])
    t=np.r_[0.,np.linspace(-15,15,30),-times,times]
    for j,model in enumerate(MODELS):
        for k in range(240):
            seed=510000+100*j+k if k<40 else 710000+1000*j+k-40
            r,e,V,c=statepath(model,seed,t,True)
            # Everything in the token comes from the initial ket and generator.
            m=(V@c).reshape(16,16)
            dm=(V@(-1j*e*c)).reshape(16,16)
            A=dm@adj(m)+m@adj(dm)
            val,vec=np.linalg.eigh(herm(A))
            nu=val[-1]
            assert abs(val[0]+nu)<1e-10 and abs(val[1:-1]).max()<1e-10
            def token(ix):
                if nu<1e-12:return m@adj(m)
                v=vec[:,ix]
                return np.outer(v,v.conj())
            minus,plus=token(0),token(-1)
            window=difference(r[1:31])
            pairs=r[31:35]-r[35:39]
            for tag,time,D in [('center',np.nan,window)]+[('pair',u,x) for u,x in zip(times,pairs)]:
                def score(Q):return .5+np.trace(D@Q).real/4
                extremal=ev(herm(D))
                rows.append([model,seed,tag,time,nu,score(r[0]),score(minus),score(plus),
                             .5+extremal[-1]/4,.5-extremal[0]/4])
    a=pd.DataFrame(rows,columns='model seed test t speed initial negative positive best_symmetric best_antisymmetric'.split())
    a.insert(0,'sample',np.where(a.seed<710000,'exploration','validation'))
    assert (a.seed.nunique(),len(a))==(1200,6000)
    a.to_csv(OUT/'direction.csv',index=False)
    a=a[a['sample']=='validation']
    print(a.groupby(['test','t'],dropna=False).mean(numeric_only=True).to_string())
    b=a[a.test=='center']
    print(b.groupby('model')[['speed','initial','negative','positive']].mean().to_string())
    rng=np.random.default_rng(29512)
    draws=np.arange(5)[None,:,None]*200+rng.integers(200,size=(10000,5,200))
    z=b.negative.to_numpy()
    gap=z-b.initial.to_numpy()
    out=[]
    for key,x in [('direction',z),('direction_minus_initial',gap)]:
        stats=x[draws].mean(axis=(1,2))
        out.append([key,x.mean(),*np.quantile(stats,[.025,.975])])
    res=pd.DataFrame(out,columns=['metric','mean','lo','hi'])
    print(res)
    res.to_csv(OUT/'direction_intervals.csv',index=False)
    print('center negative counts' ,int((b.negative>.5).sum()),'mean',(b.negative).mean())
if __name__=='__main__':run()
