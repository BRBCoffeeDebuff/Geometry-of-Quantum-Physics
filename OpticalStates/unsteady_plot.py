import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read, ROOT, style, blue, orange, green, gray
import numpy as np

style(plt)
rows = [r for r in read('unsteady-data') if r['case']=='corrected_equal' and float(r['mix'])==.5]
rows.sort(key=lambda r:float(r['rare']))
def arr(label):
    return np.array([float(r[label]) for r in rows])
fig, (a,b) = plt.subplots(1, 2, figsize=(12,4.5), layout='constrained')
x = 100*arr('rare')
for label,y,color in [('Bright mean',arr('full_mean'),orange),
                      ('Apparent common amount',np.sqrt(arr('corrected')),gray),
                      ('Dim mean',arr('min_mean'),blue)]:
    a.plot(x,y,label=label,lw=2.5,c=color)
a.legend(loc='upper left',frameon=False,fontsize=9)
a.set(title='A perfect score can hide unequal means',xlabel='Concentrated preparations (%)',
      ylabel='Amount in units of the full average',xlim=(0,25),ylim=(.7,1.30))
b.plot(arr('sigma'),arr('lower'),c=green,lw=2.5,label='Guaranteed minimum')
b.plot(arr('sigma'),arr('min_mean'),c=blue,lw=2.5,label='Actual minimum in this example')
b.set(xscale="log",xlim=(1e-5,.5),ylim=(-.04,1.05),title='The general bound needs quiet inputs',
      xlabel='Largest aligned standard deviation',ylabel='Amount in units of the full average')
b.legend(loc='lower left',frameon=False,fontsize=9)
fig.savefig(ROOT/'unsteady.png',dpi=180)
