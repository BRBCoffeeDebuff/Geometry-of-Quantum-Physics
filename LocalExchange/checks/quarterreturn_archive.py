"""Check the independently archived input grids without writing to the repository.
Run with --write in a disposable copy to regenerate the small comparison table."""
import csv
import gzip
import hashlib
from io import StringIO
from pathlib import Path
import sys
import numpy as np

here = Path(__file__).resolve().parent
path = here.parents[1]/'PhaseRouting'/'FollowUp'/'joint.csv.gz'
assert hashlib.sha256(path.read_bytes()).hexdigest() == \
    '5c741bda7a7f7550b0de9ee1be46c3a7f8ae2dc91c08299a4691c33a8edfb64f'
with gzip.open(path, 'rt') as f:
    data = np.loadtxt(f, delimiter=',', skiprows=1)
out = StringIO()
tab = csv.writer(out, lineterminator='\n')
tab.writerow(['p','duration','size','same','opposite','product_contrast','center_mean',
              'mean_smaller','lower_smaller','both_above_20','lower_both_20','max_identity_error'])
start = 0
while start < len(data):
    p, t, n = data[start, :3]
    group = data[start:start+int(n)]
    start += len(group)
    assert len(group)==n and np.all(group[:, :3] == [p,t,n])
    x, q, l, r = group[:,3:].T
    assert np.allclose(x, (np.arange(n)+.5)/n, rtol=0, atol=1e-12)
    same = abs(q+1j*l+1j*r)**2
    opposite = abs(q+1j*l-1j*r)**2
    product = 4*l*r
    diff = max(abs(same-opposite-product))
    assert diff < 1e-9
    m = opposite.mean()
    smaller = np.minimum(l,r)
    b1 = max(0., (1-np.sqrt(2*m))/2)
    b2 = max(0., 1-m/.18)
    assert smaller.mean() >= b1-1e-9 and np.mean(smaller>.2) >= b2-1e-9
    tab.writerow([format(v,'.13g') for v in [p,t,n,same.mean(),m,product.mean(),
         q.mean(),smaller.mean(),b1,np.mean(smaller>.2),b2,diff]])
store = here/'quarterreturn-archive.csv'
if sys.argv[1:] == ['--write']:
    store.write_text(out.getvalue())
else:
    assert store.read_text()==out.getvalue()
print(len(data),'archived trajectories matched')
