"""Run from repo root. Recalculate scores directly from the prior joint data."""
from pathlib import Path
import numpy as np
import csv
import gzip
import hashlib

root=Path(__file__).resolve().parents[1]
archive=root.parent/'PhaseRouting'/'FollowUp'/'joint.csv.gz'
checksum=hashlib.sha256(archive.read_bytes()).hexdigest()
with gzip.open(archive,'rt') as fp:
    table=np.loadtxt(fp,delimiter=',',skiprows=1)
with (root/'singlemeter-data.csv').open() as fp:
    fresh={int(r['T']):r for r in csv.DictReader(fp) if r['grid']=='3200'}
rows=[]
for p,T,n in np.unique(table[:,:3],axis=0):
    sample=table[(table[:,0]==p)&(table[:,1]==T)&(table[:,2]==n)]
    c,x,y=sample[:,4:].T
    assert len(x)==n and np.max(abs(x+y+c-1))<1e-8
    # Independent evaluation of the three possible meter settings.
    def tent(z):
        return np.minimum(5*z,1.25*(1-z))
    E=(tent(x)+tent(y)+1-tent(1-c)).mean()/3
    both=np.mean(np.minimum(x,y)>=.2)
    gap=''
    if p==.7 and n==3200 and T in fresh:
        gap=abs(float(fresh[T]['score'])-E)
        assert gap<1e-5 and abs(float(fresh[T]['both20'])-both)<1e-10
    rows.append(dict(p=p,T=int(T),grid=int(n),both20=both,center=c.mean(),score=E,
                     new_difference=gap))
with (root/'checks'/'singlemeter-archive.csv').open('w',newline='') as fp:
    writer=csv.DictWriter(fp,fieldnames=list(rows[0]),lineterminator='\n')
    writer.writeheader()
    for row in rows:
        writer.writerow({k:format(v,'.13g') if isinstance(v,float) else v for k,v in row.items()})
print('Input SHA256',checksum)
print('Largest independent difference',max(r['new_difference'] for r in rows if r['new_difference']!=''))
