"""Exact finite-dimensional formulae. Discretization is used for drawing only."""
from model import *
from scipy.spatial import ConvexHull
from channels import factors
def yvalue(p):
    p=np.asarray(p)
    d=p.shape[-1]
    i,j=np.triu_indices(d,1)
    a,b=p[...,i].clip(0),p[...,j].clip(0)
    return d/(d*d-1)*(1-1/d+np.sqrt((a-b)**2/d**2+4*a*b).sum(-1))
def high(v,d,k):
    return np.r_[np.full(k,1/d+v/k),np.full(d-k,1/d-v/(d-k))]
def low(v,d):
    return np.diff(np.r_[0,np.minimum(1,np.arange(1,d+1)/d+v)])
def boundary(d,sub=70):
    xx=[];yy=[]
    for k in range(1,d):
        v=np.linspace(0,(d-k)/d,sub*(d-k)+1)
        p=np.concatenate([np.repeat((1/d+v[:,None]/k),k,1),
                          np.repeat(1/d-v[:,None]/(d-k),d-k,1)],axis=1)
        xx.extend(v);yy.extend(yvalue(p))
    vv=np.arange(d)/d
    pts=np.c_[np.r_[xx,vv]*d/(d-1),np.r_[yy,yvalue(np.array([low(v,d) for v in vv]))]]
    hull=ConvexHull(pts)
    return pts[hull.vertices],hull
def swap(d):
    return np.eye(d*d).reshape(d,d,d,d).transpose(0,1,3,2).reshape(d*d,d*d)
def test():
    rng=np.random.default_rng(91352)
    residuals=[]
    for d in [2,3,4,8,16]:
        _,hull=boundary(d,40)
        P=rng.dirichlet(np.ones(d)*.35,1000)
        for p in P:
            v=abs(p-1/d).sum()/2
            k=sum(p>=1/d)
            assert yvalue(low(v,d))<=yvalue(p)+2e-11<=yvalue(high(v,d,k))+4e-11
        for k in range(1,d):
            p=high(.61*(d-k)/d,d,k)
            effects=np.array([np.roll(p,i) for i in range(d)])
            rc,rk,_=factors(effects)
            assert abs(rk-yvalue(p))<1e-11 and abs(rc-abs(p-1/d).sum()*d/(d*d-1))<1e-11
        # Explicit d^2 x d^2 blocks, independent of the two-by-two reduction.
        I=np.eye(d);F=swap(d);kernel=F-np.eye(d*d)/d
        for case in range(5):
            B=rng.normal(size=(5,d,d))+1j*rng.normal(size=(5,d,d))
            E=B@adj(B); A=np.linalg.inv(root(E.sum(0)))
            E=A@E@A
            rc,rk,_=factors(ev(E).clip(0))
            full=0.;classical=0.
            for e in E:
                X=np.kron(root(e),I)
                x=X@kernel@X
                full+=abs(ev(herm(x))).sum()
                classical+=abs(ev(herm(np.trace(x.reshape(d,d,d,d),axis1=0,axis2=2)))).sum()
            residuals.append([d,case,abs(rc-classical/(d*d-1)),abs(rk-full/(d*d-1))])
    test=pd.DataFrame(residuals,columns=['dimension','rep','error_M','error_K'])
    assert test[['error_M','error_K']].to_numpy().max()<1e-10
    test.to_csv(OUT/'checks.csv',index=False)
    print('Largest explicit trace norm error',test[['error_M','error_K']].to_numpy().max())
    rebuilt=pd.read_csv(OUT/'rebuilt.csv')
    xy=np.c_[rebuilt.RC*17/2,rebuilt.RK]
    assert (hull.equations[:,:2]@xy.T+hull.equations[:,2,None]).max()<1e-8
    data=pd.read_csv(OUT/'overlap.csv')
    f=data.groupby('t').overlap.mean()
    p=pd.read_csv(OUT/'controls.csv')
    g=p.loc[p.case=='forward','contrast'].mean()
    print('Mean contrast',g,'min/max mean overlap',f.min(),f.max(),f.idxmin(),f.idxmax())
    a=rebuilt[['level','labels','RC','RK']].copy()
    for name in ['C','K']:
        v=a['R'+name]
        a['p_half_'+name]=.5+g*v/4
        a['p_index_'+name]=(1+(f.max()-f.min())*v/2)/30
    a.to_csv(OUT/'transfer.csv',index=False)
    print(a.iloc[[0,10,11,18]].to_string(index=False))
if __name__=='__main__':test()
