"""48L. Random choice restores sensitivity at one port."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,ROOT,blue,green,orange,ink
from pairalarm import dark

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.4),layout='constrained')
s={r['rule']:float(r['minimum']) for r in read("pairalarm-data") if r['M']=='8'}
order=['one','opposite','drift','triangle','uniform24']
v=[100*s[k] for k in order]
bars=a.bar(range(5),v,width=.7,color=[orange,orange,blue,green,green])
a.bar_label(bars,labels=[f'{p:.2f}' for p in v],padding=4)
a.set_xticks(range(5),['Fixed','Opposite','Drifted\ntriple','Equal\ntriple','24-step\nscan'])
a.set(ylabel='Minimum alarm probability (%)',ylim=(0,15.6))
a.set_title("Three phases suffice",weight='bold',pad=10)
data=dark(8)
chart=b.imshow(data,cmap='PuOr',vmin=-.5,vmax=.5,interpolation='none')
b.set_xticks(range(8),range(1,9))
b.set_yticks(range(8),range(1,9))
b.set(xlabel='One arrival slot',ylabel='Other arrival slot')
b.set_title("The hardest pair has a fixed time sum",weight='bold',pad=10)
fig.colorbar(chart,ax=b,shrink=.8,label="Signed amplitude")
fig.savefig(ROOT/"pairalarm.png",dpi=180)
