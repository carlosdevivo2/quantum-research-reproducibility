"""Draw all vector figures from the CSV tables. Matplotlib 3.10 or later."""
from model import *
from region import boundary
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from matplotlib.lines import Line2D
C='#007566';O='#B74B25';N='#172F49';G='#526678';B='#4066A1';gold='#A86A13'
colors=[B,C,O,N,gold]
names=['Dense random','Local','Weak coupling','Strong coupling','Integrable']
mpl.rcParams.update({'font.size':8.5,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,'pdf.fonttype':42,'text.color':N,'axes.labelcolor':N,'axes.titlecolor':N,'xtick.color':G,'ytick.color':G,'axes.axisbelow':True,'xtick.major.size':0,'ytick.major.size':0,'lines.linewidth':1.8})
out=BASE/'figures'
out.mkdir(exist_ok=True)
def style(ax,label,yl=None):
    ax.set_title(label,loc='left',fontweight='bold',fontsize=9.3,pad=9)
    ax.grid(axis='y',color='#dae2e7',lw=.68)
    if yl:ax.set_ylabel(yl)
def save(f,key):
    f.savefig(out/(key+'.pdf'),bbox_inches='tight',pad_inches=.04,metadata={'CreationDate':None})
    plt.close(f)
R=pd.read_csv(OUT/'rebuilt.csv')
T=pd.read_csv(OUT/'transfer.csv')
f,aa=plt.subplots(1,2,figsize=(6.85,2.82))
f.subplots_adjust(wspace=.34)
for ax,d in zip(aa,[2,16]):
    poly,_=boundary(d)
    closed=np.vstack([poly,poly[:1]])
    ax.fill(*poly.T,color='#DCEDE9',edgecolor='none')
    ax.plot(*closed.T,color=C,lw=1.4)
    ax.plot([0,1],[1,2/(d+1)],ls=':',lw=1.1,color=G)
    ax.scatter([0,1],[1,2/(d+1)],s=24,c=N,zorder=6,edgecolor='white',lw=.55)
    ax.set(xlim=(-.025,1.025),xticks=[0,.25,.50,.75,1],xlabel='Normalized label retention   $x$')
    if d==16:
        ax.set(ylim=(.08,1.04),yticks=[.2,.4,.6,.8,1])
        X=R.RC*17/2;Y=R.RK
        ax.plot(X,Y,c=O,lw=1.0,marker='o',ms=3.9,mec='white',mew=.4,zorder=5)
        for l,dx,dy in [(0,-49,-28),(18,0,-56)]:
            ax.annotate('Level '+str(l),arrowprops=dict(arrowstyle='-',lw=.6,color=O),xy=(X[l],Y[l]),xytext=(dx,dy),textcoords='offset points',fontsize=7.3,color=O,weight='bold')
        ax.text(.96,.90,'Bures levels',ha='right',color=O,fontsize=8,weight='bold')
    else:
        ax.set(ylim=(.65,1.02),yticks=[2/3,.75,.85,.95,1],yticklabels=['2/3','0.75','0.85','0.95','1'])
        pass
    style(ax,('a    Two dimensions' if d==2 else 'b    Sixteen dimensions'),'Joint retention   $R_{\\mathrm{K}}$' if d==2 else None)
save(f,'region')
f,aa=plt.subplots(1,2,figsize=(6.85,2.78),gridspec_kw={'width_ratios':[1.06,1]})
f.subplots_adjust(wspace=.62)
a=aa[0]
signal=pd.read_csv(OUT/'overlap.csv')
for j,model in enumerate(MODELS):
    p=signal[signal.model==model].groupby('t').overlap.mean()
    a.plot(p.index,p.values,c=colors[j],label=names[j],lw=1.6,ls=['-','-','--','--',':'][j])
a.set(xlabel='Generator parameter',xticks=[0,10,20,30],xlim=(0,30),ylim=(0,1.04),yticks=[0,.25,.5,.75,1])
a.axvline(15,ls=':',color=G,lw=.85)
style(a,'a    Mean reference overlap')
a.legend(loc='upper right',frameon=False,borderpad=.12,fontsize=7.1,labelspacing=.24,handlelength=1.4,handletextpad=.5)
b=aa[1]
bs=pd.read_csv(OUT/'bootstrap.csv').set_index('metric')
for i,(key,label) in enumerate(zip(['line','forward','purity_swap','mismatched','center','late'],['Linear','Matched','Two current','Wrong ref.','Centered','Late'])):
    u=bs.loc[key]
    col=[B,C,N,G,G,G][i]
    b.errorbar(u['mean'],5-i,xerr=[[u['mean']-u.lo],[u.hi-u['mean']]],color=col,capsize=3.1,fmt='o',ms=3.6,lw=1.15)
    b.text(.638,5-i,format(100*u['mean'],'.2f'),va='center',ha='right',fontsize=7.7,color=col)
b.set(yticks=range(5,-1,-1),yticklabels=['Linear','Matched','Two current','Wrong ref.','Centered','Late'],ylim=(-.55,5.55),xticks=[.5,.55,.60],xlim=(.49,.653),xlabel='Half identified correctly')
b.xaxis.set_major_formatter(PercentFormatter(1,0))
b.axvline(.5,ls=':',color=G,lw=.95)
style(b,'b    One comparison')
# Shift labels to the right of markers with adequate space.
for t in b.texts:t.set_x(.652)
save(f,'signal')
f,aa=plt.subplots(1,2,figsize=(6.85,2.55))
f.subplots_adjust(wspace=.21)
for i,a in enumerate(aa):
    for name,c,m in [('K',C,'o'),('C',O,'s')]:
        y=R['oracle_'+('M' if name=='C' else 'K')] if i==0 else T['p_half_'+name]
        a.plot(R.level,y,color=c,marker=m,ms=3.7,mec='white',mew=.45,label=('Block and label' if name=='K' else 'Label'))
        if i==1 or name=='K':a.text(17.95,y.iloc[-1]+(.013 if name=='K' else .008),f'{y.iloc[-1]*100:.2f}%',ha='right',va='bottom',color=c,fontsize=7.4)
    a.set(xlabel='Level, fine to coarse',xticks=np.arange(0,19,3),xlim=(-.35,18.4))
    a.axvspan(10,11,color='#dee7ec',alpha=.7,zorder=-2)
    a.yaxis.set_major_formatter(PercentFormatter(1,0))
    a.set(ylim=(.488,.871) if i==0 else (.497,.602),yticks=[.5,.6,.7,.8] if i==0 else [.5,.525,.55,.575,.60])
    if i==1:
        a.set_yticks([.5,.525,.55,.575,.60],['50%','52.5%','55%','57.5%','60%'])
    style(a,['a    Calibrated path','b    Unknown frame and reference'][i])
    if not i:a.legend(loc='center left',bbox_to_anchor=(.09,.39),frameon=False,fontsize=7.35,borderpad=0.35)
save(f,'channels')
