"""Independent recreation of the archived trajectory membership and sampling times."""
from model import *
from itertools import chain
def recreate():
    base=[42,123,777,555,888,314,999,271]
    first=((model,seed) for model in MODELS for seed in base)
    rest=((MODELS[j%5],10000+j) for j in range(5*520))
    rows=[]
    ts=np.linspace(0.,150.,260)
    for model,seed in chain(first,rest):
        r=statepath(model,seed,ts)
        eig=ev(herm(r))
        ent=entr(np.where(eig>1e-12,eig,0)).sum(1)/np.log(16)
        starts=np.arange(0,260-52,13)
        coverage=[np.ptp(ent[k:k+52]) for k in starts]
        if max(coverage)<.12:continue
        k=starts[np.argmax(coverage)]
        for j,ix in enumerate(np.linspace(k,k+51,30,dtype=int)):
            rows.append([len(rows),model+'::seed='+str(seed),ts[ix],j])
            if len(rows)==10000:break
        if len(rows)==10000:break
    return pd.DataFrame(rows,columns=['raw_index','trajectory_id','generator_time','true_time_rank'])
if __name__=='__main__':
    a=recreate()
    b=sampling()
    for col in a:
        if col=='generator_time':
            print('Maximum time discrepancy',np.max(abs(a[col]-b[col])))
            assert np.allclose(a[col],b[col],atol=1e-11,rtol=0)
        else:assert np.array_equal(a[col],b[col])
    print('Sampling grid and membership agree for all',len(a),'states.')
