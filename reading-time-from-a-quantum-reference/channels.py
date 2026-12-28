"""From the saved reconstruction tree or from legacy partitions to both readouts."""
from model import *
from temporal import pgm,difference
from scipy.sparse.csgraph import connected_components
from scipy.sparse import coo_matrix
import sys
def labels():
    t=pd.read_csv(OUT/'tree.csv',float_precision='round_trip')
    assert len(t)==9999 and np.all(np.diff(t.distance)>=0)
    for i in range(19):
        if i<8:
            eps=.1125+.0125*i
            a=t[t.distance<=eps]
        else:
            k=2**(18-i)
            a=t.iloc[:10000-k]
            eps=a.distance.iloc[-1]
            assert k==1 or t.distance.iloc[len(a)]>eps
        n,v=connected_components(coo_matrix((a.distance.values,(a.u.values,a.v.values)),shape=(10000,10000)),directed=False)
        assert n==10000-len(a)
        yield i,eps,v
def legacy():
    data=np.load(INPUT/'legacy.npz')
    return zip(range(19),data['epsilon'],data['labels'])
def factors(lam):
    d=lam.shape[1]
    i,j=np.triu_indices(d,1)
    a=lam[:,i];b=lam[:,j]
    classical=abs(lam-lam.mean(1,keepdims=True)).sum()/(d*d-1)
    quantum=((1-1/d)*lam.sum()+np.sqrt((a-b)**2/d**2+4*a*b).sum())/(d*d-1)
    x=classical*(d+1)/2
    ceiling=(1+d*np.sqrt(max(0,1-(1-1/d**2)*x*x)))/(d+1)
    assert classical<=quantum+1e-9 and quantum<=ceiling+1e-9 and x<=1+1e-8
    return classical,quantum,ceiling
def audit(rh,source,oracle=False):
    table=[];lookup={};records=[]
    delta=np.stack([difference(rh[g.raw_index]) for _,g in sampling().groupby('trajectory_id',sort=False) if len(g)==30])
    last=None
    for i,eps,v in (labels() if source=='rebuilt' else legacy()):
        n=len(np.unique(v))
        if last is not None:
            assert len(np.unique(np.c_[v,last],axis=0))==len(np.unique(last))
        else:ids=np.unique(v,return_index=True)[1]
        a=np.zeros((n,16,16),complex)
        np.add.at(a,v,rh/len(rh))
        eff=pgm(a)
        assert np.linalg.norm(eff.sum(0)-np.eye(16))<1e-9
        spec=ev(a).clip(0)
        S=entr(spec).sum();H=entr(spec.sum(1)).sum()
        lam=ev(eff).clip(0)
        rc,rk,ceiling=factors(lam)
        frame=eff.reshape(n,-1)
        sv=np.linalg.svd(frame,compute_uv=False)
        # Decoder given the path, optimizing the decision for each outcome.
        m=.5+.25*np.abs((delta.reshape(len(delta),-1)@eff.swapaxes(1,2).reshape(n,-1).T).real).sum(1)
        counts=np.bincount(v[ids])
        row=dict(level=i,epsilon=eps,labels=n,rank=(sv>1e-9).sum(),smin=sv[-1],
                 single_fine=sum(counts==1),gcd=np.gcd.reduce(counts)*16,S=S,H=H,within=S-H,
                 RC=rc,RK=rk,ceiling=ceiling,oracle_M=m.mean())
        if oracle:
            ix=np.argsort(v,kind='stable')
            keys=[tuple(y.tolist()) for y in np.split(ix,np.cumsum(np.bincount(v))[:-1])]
            new=[j for j,key in enumerate(keys) if key not in lookup]
            for start in range(0,len(new),400):
                block=new[start:start+400]
                B=root(eff[block])
                values=np.stack([trdist(B@D@B) for D in delta],axis=1)
                for j,value in zip(block,values):lookup[keys[j]]=value
            q=.5+.5*np.sum([lookup[key] for key in keys],axis=0)
            assert np.all(q+1e-8>=m)
            if i:assert np.all(q>=lastq-1e-8) and np.all(m<=lastm+1e-8)
            lastq,lastm=q,m
            row['oracle_K']=q.mean()
            records.extend([[i,j,x,y] for j,(x,y) in enumerate(zip(m,q))])
        if i:
            prev=table[-1]
            for key in ['H','S','RC']:assert row[key]<=prev[key]+1e-8
            for key in ['within','RK']:assert row[key]>=prev[key]-1e-8
        table.append(row)
        print(source,i,n,row['rank'],S,rc,rk,row.get('oracle_K'),flush=True)
        last=v
    pd.DataFrame(table).to_csv(OUT/(source+'.csv'),index=False)
    if oracle:pd.DataFrame(records,columns=['level','path','oracle_M','oracle_K']).to_csv(OUT/'calibrated.csv',index=False)
if __name__=='__main__':
    rh=states()
    audit(rh,'legacy')
    audit(rh,'rebuilt',oracle='--quick' not in sys.argv)
