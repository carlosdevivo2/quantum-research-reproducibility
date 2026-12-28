"""Geometry, one-shot bounds and reference-assisted readout. Run from any directory."""
from model import *
from scipy.sparse.csgraph import minimum_spanning_tree,shortest_path
from scipy.stats import kendalltau
from scipy.sparse import coo_matrix
def plus(a):
    v,u=np.linalg.eigh(herm(a))
    return (u*v.clip(0))@u.conj().T
def pgm(r):
    v,u=np.linalg.eigh(herm(r.sum(0)))
    f=(u/np.sqrt(v.clip(1e-14)))@u.conj().T
    return f@r@f
def order(r,perm):
    # The path membership is given. Only the permuted matrices enter the tree.
    s=root(r[perm])
    i,j=np.triu_indices(len(s),k=1)
    d=np.sqrt(2-2*np.linalg.svd(s[i]@s[j],compute_uv=False).sum(-1).clip(0,1))
    tree=minimum_spanning_tree(coo_matrix((d.clip(1e-13),(i,j)),shape=(len(s),len(s))))
    D=shortest_path(tree,directed=False)
    a,b=np.unravel_index(np.argmax(D),D.shape)
    coord=(D[a]-D[b]+D[a,b])/2
    return perm[np.lexsort((D[a],coord))]
def guess(r):
    n=len(r)
    D=trdist(np.diff(r,axis=0))
    p_walk=(1+D.sum())/n
    dual=[]
    for seq in (r,r[::-1]):
        Y=seq[0].copy()
        for q in seq[1:]:Y+=plus(q-Y)
        shift=max(0.,-ev(herm(Y-r)).min())+1e-11
        dual.append((Y.trace().real+len(Y)*shift)/n)
    M=pgm(r)
    assert np.linalg.norm(M.sum(0)-np.eye(len(r[0])))<1e-6
    lo=np.einsum('aij,aji->',M,r).real/n
    hi=min(p_walk,min(dual),len(r[0])/n)
    assert lo<=hi+1e-8
    return dict(pgm=lo,path_upper=p_walk,dual_upper=min(dual),upper=hi)
def difference(r):
    return r[:len(r)//2].mean(0)-r[len(r)//2:].mean(0)
def program(r,Q):
    # Equal priors. Always report "early" on symmetric, without fitting a sign.
    delta=difference(r)
    g=np.trace(Q@delta).real
    pur=np.einsum('aij,aji->a',r,r).real
    return dict(contrast=g,swap=.5+.25*g,known_ref=.5+.5*g,purity_swap=.5+.25*difference(pur),
                oracle=.5+.5*trdist(delta),initial_overlap=np.trace(Q@r[0]).real)
def stationary(t,e,V,c,r):
    # Conditional Page-Wootters construction with an explicit failure outcome
    W=np.exp(1j*np.outer(e,t))
    scale=ev(adj(W)@W)[-1]
    conditioned=(adj(W)*c)@V.T
    mats=conditioned.reshape(len(t),16,16)
    err=abs(mats@adj(mats)-r).max()
    assert err<1e-10 and np.max(abs(np.linalg.norm(conditioned,axis=1)-1))<1e-10
    return dict(success=len(t)/scale,error=err)
def score(r,rng):
    seq=order(r,rng.permutation(len(r)))
    return dict(tau=abs(kendalltau(seq,np.arange(len(r))).statistic),
        adjacent=.5+.5*trdist(np.diff(r,axis=0)).mean(),entropy_sign=int(entropy(r[-1])>entropy(r[0])))
def seed_split(D,groups):
    _,index=np.unique(groups,return_inverse=True)
    sums=np.zeros((index.max()+1,*D.shape[1:]),complex)
    np.add.at(sums,index,D)
    w,U=np.linalg.eigh(herm(sums.sum(0)-sums))
    pi=((U*(w>0)[:,None,:])@adj(U))[index]
    return .5+np.einsum('aij,aji->a',pi,D).real/2
def run():
    rec=[];ds=[];groups=[]
    rng=np.random.default_rng(94334)
    for tid,g in sampling().groupby('trajectory_id',sort=False):
        model,seed=tid.split('::seed=')
        t=g.sort_values('true_time_rank').generator_time.values
        rho,e,V,c=statepath(model,int(seed),np.r_[0.,t],True)
        r,Q=rho[1:],rho[0]
        row=dict(model=model,seed=int(seed),m=len(t),start=t[0],**score(r,rng))
        if len(t)==30:
            row.update(**guess(r),**program(r,Q),**stationary(t,e,V,c,r))
            ds.append(difference(r));groups.append(int(seed))
        rec.append(row)
    a=pd.DataFrame(rec)
    a.loc[a.m==30,'shared']=seed_split(np.asarray(ds),groups)
    a.to_csv(OUT/'archive.csv',index=False)
    print(a[a.m==30].mean(numeric_only=True))
    print(a.groupby('model')[['swap','oracle','success']].mean())
    # Fixed independent seeds, no entropy selection. All conditions for a seed are paired.
    rec=[];profiles=[];paired=[];newD=[];ids=[]
    for j,model in enumerate(MODELS):
        for k in range(40):
            seed=510000+100*j+k
            assert seed not in groups
            t=np.linspace(0,30,117);t2=np.linspace(-15,15,30);t3=np.linspace(60,90,30)
            total,e,V,c=statepath(model,seed,np.r_[t,t2,t3],True)
            dense,center,late=total[:117],total[117:147],total[147:]
            Q=total[0];r=dense[::4]
            newD.append(difference(r));ids.append((model,seed))
            x=np.linspace(0,1,30)[:,None,None]
            line=(1-x)*Q+x*r[-1]
            checks=stationary(t[::4],e,V,c,r)
            for tag,a in [('forward',r),('line',line),('center',center),('late',late),('dense',dense)]:
                row=dict(model=model,seed=seed,case=tag,**score(a,rng))
                if tag!='dense':row.update(**program(a,Q))
                if tag=='forward':row.update(**checks,**guess(r))
                if tag=='line':
                    row.update(endpoint=(1+trdist(a[-1]-a[0]))/len(a))
                    assert abs(row['endpoint']-(1+trdist(np.diff(a,axis=0)).sum())/len(a))<1e-9
                rec.append(row)
            p=np.einsum('aij,ji->a',r,Q).real
            profiles.extend([[model,seed,u,float(v)] for u,v in zip(t[::4],p)])
            paired.append(Q)
    controls=pd.DataFrame(rec)
    # Fixed archived training projector, independent test set.
    w,V=np.linalg.eigh(herm(np.mean(ds,0)))
    Pi=(V*(w>0))@adj(V)
    controls.loc[controls.case=='forward','trained']=.5+.5*np.einsum('ij,aji->a',Pi,np.array(newD)).real
    # Within-model cyclic derangement of the reference preparation.
    wrong=np.roll(np.array(paired).reshape(5,40,16,16),1,axis=1).reshape(-1,16,16)
    controls.loc[controls.case=='forward','mismatched']=.5+.25*np.einsum('aij,aji->a',wrong,np.array(newD)).real
    controls.to_csv(OUT/'controls.csv',index=False)
    pd.DataFrame(profiles,columns=['model','seed','t','overlap']).to_csv(OUT/'overlap.csv',index=False)
    print(controls.groupby('case').mean(numeric_only=True).T)
    print(controls[controls.case=='forward'].groupby('model')[['swap','oracle','success','mismatched']].mean())
    print(controls.groupby('case').tau.apply(lambda x:(x>=1-1e-10).sum()))
    # Descriptive, paired, class-stratified resampling.
    rng=np.random.default_rng(12673)
    draws=np.arange(5)[None,:,None]*40+rng.integers(40,size=(10000,5,40))
    val={k:controls[controls.case==k].swap.to_numpy() for k in ['forward','center','late','line']}
    for k in ['oracle','trained','mismatched','purity_swap','success','known_ref','upper','pgm']:
        val[k]=controls[controls.case=='forward'][k].to_numpy()
    for k in ['mismatched','late','line','purity_swap','center']:
        val['forward_minus_'+k]=val['forward']-val[k]
    rows=[]
    for tag,x in val.items():
        est=x[draws].mean((1,2))
        rows.append([tag,x.mean(),*np.quantile(est,[.025,.975]),x.min(),x.max()])
    b=pd.DataFrame(rows,columns=['metric','mean','lo','hi','minimum','maximum'])
    b.to_csv(OUT/'bootstrap.csv',index=False)
    print(b)
if __name__=='__main__':run()
