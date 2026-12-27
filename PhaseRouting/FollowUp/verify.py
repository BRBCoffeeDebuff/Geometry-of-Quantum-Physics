"""Audit stored tables and relative links. Run with assertions enabled."""
import csv,gzip,re,subprocess
from fractions import Fraction as F
from pathlib import Path
from itertools import groupby
import numpy as np
assert __debug__
def table(path):
    with open(path) as fp: return list(csv.DictReader(fp))
root=Path('../..')
subprocess.run(['sha256sum','-c','PhaseRouting/FollowUp/regression.sha256'],cwd=root,check=True)
for path in [root/'README.md', root/'RESEARCH_PLAN.md', *Path('.').glob('*.md')]:
    for link in re.findall(r'\]\(([^)]+)\)',path.read_text()):
        if not link.startswith(('http','#')):
            assert (path.parent / link.split('#')[0]).exists(),(path,link)
old=table('../sweeps.csv')
canon=table('../canonical.csv')
assert len(canon)==36
assert max(float(r['force_error']) for r in canon)<9e-13
assert len(table('../ties.csv'))==20
assert abs(float(old[-1]['frac_at_least_99'])-.95733642578)<1e-10
s=table('summary.csv')
assert len(s)==24
total=0
with gzip.open('joint.csv.gz','rt') as f:
    groups=groupby(csv.DictReader(f),lambda r:tuple(r[k] for k in ['p','T','n']))
    for row,(key,sub) in zip(s,groups,strict=True):
        assert key==tuple(row[k] for k in ['p','T','n'])
        p,t,n=float(key[0]),int(key[1]),int(key[2])
        x,c,a,b=np.array([[float(r[k]) for k in ('X','q0','q1','q2')] for r in sub]).T
        assert len(x)==n and max(abs(x-(np.arange(n)+.5)/n))<1e-14
        assert max(abs(c+a+b-1))<1e-10
        hit=np.maximum(a,b)<=.75
        share=np.minimum(a,b)>=.2
        assert hit.sum()==int(row['count'])
        assert (hit & share).mean()==float(row['M75_both20'])
        assert abs(float(row['mean1'])-a.mean())<1e-12
        assert np.all(hit==(np.where(x<p,a,b)<=.75))
        if p==.7 and t>=32 and n==6400:
            ref=next(z for z in old if z['power']=='1' and z['T']==key[1] and z['samples']==key[2])
            assert abs(float(ref['frac_at_most_75'])-hit.mean())<1e-10
            assert abs(float(ref['mean_1'])-a.mean())<2e-6
        total+=n
assert total==179200
cert=table('certified.csv')
assert len(cert)==5 and F(cert[0]['joint_lower'])==1
assert F(cert[1]['joint_lower'])==F(3853,8192) and F(cert[1]['M75_upper'])==F(15483,32768)
assert all(float(r['tie_center_approx'])<.01 for r in cert)
assert max(float(r['refined_margin']) for r in table('width.csv'))<1e-7
assert len(table('phase.csv'))==34
assert max(abs(float(r['C'])-float(r['pred'])) for r in table('phase.csv'))<1e-8
assert all(abs(sum(float(r[k]) for k in ('none','only1','only2','both'))-1)<1e-12 for r in table('clicks.csv'))
for row in table('root-bounds.csv'):
    n=int(row['n'])
    a,b=F(row['lower']),F(row['upper'])
    assert 0<a<b<8 and b-a<F(1,1000) and float(row['derivative_lower'])>0
    cells=[r for r in table('root-cells.csv') if int(r['n'])==n]
    assert len(cells)==int(row['cells'])
    for flag,start,end in [('1',F(0),a),('0',b,F(8))]:
        edge=start
        for cell in cells:
            if cell['capped']==flag:
                assert edge==F(cell['left'])<F(cell['right']) and float(cell['strict_margin'])>0
                edge=F(cell['right'])
        assert edge==end
assert {r['n'] for r in table('root-bounds.csv')}=={'2','4'}
cross=table('root-checks.csv')
assert len(cross)==8
assert all(float(r['complex_error'])<1e-7 and float(r['cutoff_change'])<float(r['cutoff_allowance']) for r in cross)
print('Checked',total,'joint rows,',len(s),'summaries, 36 canonical cases, enclosures, controls and links.')
