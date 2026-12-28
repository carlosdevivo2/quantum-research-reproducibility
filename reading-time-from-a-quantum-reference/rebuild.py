"""Regenerate the Bures component hierarchy in complex128 without legacy edge weights.
The condensed search is exact up to numerical roundoff for distances <= CAP.
The output is a spanning tree. Use python rebuild.py [workers]."""
from model import *
import sys,multiprocessing as mp,time
from scipy.sparse.csgraph import minimum_spanning_tree,connected_components
from scipy.sparse import coo_matrix
CAP=.90
FIRST=.22
n=10000
def candidates(args):
    start,cut,second=args
    ix=np.arange(start,min(start+50,n))
    mat=coords[ix]@coords.T
    ok=(mat>=(1-.5*cut**2)**2-1e-9)&(ix[:,None]<idx[None,:])
    if second:ok &= lab[ix,None]!=lab[None,:]
    a,b=np.nonzero(ok)
    a=ix[a]
    if second:
        # Components define a much smaller complete graph. Keep the shortest
        # edge between each pair within this batch. Same weights in tied cuts
        # yield the same connected components.
        w=np.maximum(lab[a],lab[b])*n+np.minimum(lab[a],lab[b])
        perm=np.argsort(w)
    else:perm=np.arange(len(a))
    dist=np.empty(len(a))
    for st in range(0,len(a),1500):
        sl=slice(st,st+1500)
        prod=s[a[sl]]@s[b[sl]]
        dist[sl]=np.sqrt(2-2*np.linalg.svd(prod,compute_uv=False).sum(-1).clip(0,1))
    if second and len(a):
        p=np.lexsort((dist,w))
        perm=p[np.r_[True,np.diff(w[p])!=0]]
    p=perm[dist[perm]<=cut]
    return np.column_stack((a[p],b[p],dist[p])),len(a)
def batch(cut,second,workers):
    edges=[];t=time.time();count=0
    with mp.get_context('fork').Pool(workers) as pool:
        for i,(x,k) in enumerate(pool.imap_unordered(candidates,[(i,cut,second) for i in range(0,n,50)])):
            edges.append(x);count+=k
            if i%20==19:print('cut',cut,'blocks',i+1,'SVD count',count,'seconds',round(time.time()-t,2),flush=True)
    return np.vstack(edges)
def mst(ed):
    a,b=ed[:,:2].astype(int).T
    tree=minimum_spanning_tree(coo_matrix((np.maximum(ed[:,2],1e-13),(a,b)),shape=(n,n)).tocsr()).tocoo()
    return np.c_[tree.row,tree.col,tree.data],connected_components(tree,directed=False)
if __name__=='__main__':
    workers=int(sys.argv[1]) if len(sys.argv)>1 else 4
    idx=np.arange(n)
    s=root(states())
    coords=np.c_[s.real.reshape(n,-1),s.imag.reshape(n,-1)]
    coarse,(k,lab)=mst(batch(FIRST,False,workers))
    print('First forest',k,flush=True)
    extra=batch(CAP,True,workers)
    full,(k,_)=mst(np.vstack((coarse,extra)))
    assert k==1
    full=full[np.argsort(full[:,2])]
    pd.DataFrame(full,columns=['u','v','distance']).astype({'u':int,'v':int}).to_csv(OUT/'tree.csv',index=False)
    print(full[-8:])
