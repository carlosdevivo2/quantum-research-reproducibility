"""Check the distributed files and recompute key summaries using only Python."""
from pathlib import Path
from statistics import fmean
from csv import DictReader
from hashlib import sha256
import argparse

base = Path(__file__).resolve().parent

def require(test, text):
    if not test:
        raise ValueError(text)

def data(name):
    with (base / 'results' / (name + '.csv')).open(newline='') as stream:
        return list(DictReader(stream))

def mean(rows, key):
    return fmean(float(row[key]) for row in rows)

def check(title, value, expected, tol=5e-7):
    require(abs(value-expected) < tol, f'{title} = {value}, expected {expected}')
    print(f'{title:<50} {value:.8f}')

def run():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--results-only', action='store_true', help='skip release byte checks after rerunning the simulations')
    args = cli.parse_args()
    if not args.results_only:
        files = (base / 'SHA256.txt').read_text().splitlines()
        for line in files:
            digest, name = line.split('  ',1)
            require(sha256((base/name).read_bytes()).hexdigest() == digest, 'File differs from release: '+name)
        print(f'Verified SHA-256 for {len(files)} files.')
    paths = data('archive')
    full = [r for r in paths if int(r['m'])==30]
    require(len(paths)==334 and len(full)==333 and sum(int(r['m']) for r in paths)==10000,'archive sizes')
    require(min(float(r['tau']) for r in paths)>1-1e-10,'archived order')
    require(all(float(r['pgm'])<=float(r['upper'])+1e-9 for r in full),'bounds')
    check('Archive mean lower bound',mean(full,'pgm'),.093889)
    check('Archive mean upper bound',mean(full,'upper'),.124602)
    cases=data('controls')
    f=[r for r in cases if r['case']=='forward']
    require(len(f)==200 and len(cases)==1000,'fresh sizes')
    require(len({r['seed'] for r in f})==200,'test seeds')
    check('Forward comparison',mean(f,'swap'),.5785811171)
    check('Purity comparison',mean(f,'purity_swap'),.5757774660)
    check('Mismatched comparison',mean(f,'mismatched'),.4993981332)
    check('Conclusive probability',mean(f,'success'),.0126967463)
    for k,u in [('center',.5000589804),('line',.6187260090),('late',.4990620362)]:
        check(k+' comparison',mean([r for r in cases if r['case']==k],'swap'),u)
    b={r['metric']:r for r in data('bootstrap')}
    require(float(b['forward_minus_purity_swap']['lo'])<0<float(b['forward_minus_purity_swap']['hi']),'paired interval')
    s=data('symmetry')
    require(len(s)==200 and max(abs(float(r['centered'])+float(r['conjugate'])-1) for r in s)<1e-10,'reflection scores')
    require(max(float(r[k]) for r in s for k in ['reversal_error','real_error'])<1e-10,'reflection matrices')
    require(max(abs(float(r['gap'])-(float(r['delta_displacement'])-float(r['delta_mixing']))/8) for r in s)<1e-10,'purity relation')
    dr=data('direction')
    val=[r for r in dr if r['sample']=='validation']
    centered=[r for r in val if r['test']=='center']
    ids={r['seed'] for r in centered}
    require(len(val)==5000 and len(centered)==len(ids)==1000 and not ids.intersection(r['seed'] for r in f+paths),'validation seeds')
    require(all(float(r['negative'])>.5 for r in centered),'centered signs')
    for key,x in [('initial',.49990029),('negative',.57563420),('positive',.42426494),('best_symmetric',.60346621)]:
        check('Centered validation, '+key,mean(centered,key),x)
    for t,x in [(.1,.50605398),(1.,.55901475),(5.,.65969867),(15.,.49976445)]:
        check(f'Validation pair at +/-{t}',mean([r for r in val if r['test']=='pair' and float(r['t'])==t],'negative'),x)
    ci=data('direction_intervals')[0]
    check('Centered lower percentile',float(ci['lo']),.57465462)
    check('Centered upper percentile',float(ci['hi']),.57659763)
    new,old=data('rebuilt'),data('legacy')
    require(len(data('tree'))==9999 and len(new)==len(old)==19,'level counts')
    require([int(new[i]['labels']) for i in [0,3,7,10,11,17,18]]==[7329,4823,1856,256,128,2,1],'partitions')
    require([int(old[i]['labels']) for i in [0,3,7]]==[7301,4725,1830],'legacy partitions')
    require(all(int(r['rank'])==256 for r in new[:11]) and int(new[11]['rank'])==128,'ranks')
    require(int(new[17]['single_fine'])==1 and int(new[17]['gcd'])==16,'factor obstruction')
    for key,sign in [('RC',-1),('RK',1),('S',-1),('within',1)]:
        require(all(sign*(float(y[key])-float(x[key]))>=-1e-8 for x,y in zip(new,new[1:])),'monotonicity '+key)
    cal=data('calibrated')
    require(len(cal)==333*19,'calibrated table')
    for row in new:
        group=[q for q in cal if q['level']==row['level']]
        for key in ['oracle_M','oracle_K']:
            require(len(group)==333 and abs(mean(group,key)-float(row[key]))<1e-9,'calibrated aggregation')
    direct=data('checks')
    err=max(float(r[k]) for r in direct for k in ['error_M','error_K'])
    require(len(direct)==25 and err<1e-10,'spectral checks')
    print('Maximum spectral residual',err)
    transfer=data('transfer')
    check('One pair, full-access exact index',float(transfer[-1]['p_index_K']),.04869,5e-5)
    for i in [0,11]:
        for key in ['RC','RK']:
            print('Centered directional prediction, level',i,key,.5+(mean(centered,'negative')-.5)*float(new[i][key]))
    print('All summary checks passed.')

if __name__=='__main__':
    run()
