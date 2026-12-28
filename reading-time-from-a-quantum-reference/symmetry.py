"""Paired, conjugated histories and decomposition of the two swap tests."""
from model import *
from temporal import difference, program

def run():
    rows=[]
    for j,model in enumerate(MODELS):
        for k in range(40):
            seed=510000+100*j+k
            ts=np.r_[np.linspace(0,30,30),np.linspace(-15,15,30)]
            rho,e,V,c=statepath(model,seed,ts,True)
            fw,ce=rho[:30],rho[30:]
            ref=fw[0]
            # H* has eigenvectors V* and unchanged energies. Evolve its own initial state.
            a=((np.exp(-1j*np.outer(ts[30:],e))*c.conj())@V.conj().T).reshape(-1,16,16)
            partner=a@adj(a)
            reversal=np.max(np.abs(ce[::-1].conj()-partner))
            p=program(ce,ref)['swap']
            q=program(partner,ref.conj())['swap']
            # Make both members of each pair real using the same basis on S and M.
            _,basis=np.linalg.eigh(herm(ce))
            _,vec=np.linalg.eigh(herm(ref))
            z=adj(basis)@vec[:,-1]
            basis=basis*np.exp(1j*np.angle(z))[:,None,:]
            joint_real=max(abs((adj(basis)@ce@basis).imag).max(),
                           abs((adj(basis)@ref@basis).imag).max())
            hs=np.sum(abs(fw-ref)**2,axis=(1,2))
            lin=1-np.sum(abs(fw)**2,axis=(1,2))
            info=program(fw,ref)
            delta_displacement=-difference(hs)
            delta_mixing=-difference(lin)
            advantage=info['swap']-info['purity_swap']
            assert max(reversal,joint_real,abs(p+q-1))<1e-10
            assert abs((delta_displacement-delta_mixing)/8-advantage)<1e-11
            rows.append([model,seed,p,q,reversal,joint_real,delta_displacement,delta_mixing,advantage])
    s=pd.DataFrame(rows,columns='model seed centered conjugate reversal_error real_error delta_displacement delta_mixing gap'.split())
    s.to_csv(OUT/'symmetry.csv',index=False)
    print(s.groupby('model')[['delta_displacement','delta_mixing','gap']].mean().to_string())
    print('Largest errors',s.reversal_error.max(),s.real_error.max(),abs(s.centered+s.conjugate-1).max())
if __name__=='__main__':run()
