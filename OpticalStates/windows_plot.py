"""38I. Compare disjoint windows and an isolated orthogonality point."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,gray,orange

style(plt)
d,c,r=[np.array([float(row[k]) for row in read('windows-curve')])
       for k in ('d','contrast','tuned')]
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.7),layout="constrained")
a.axhline(0,ls='--',c=gray)
a.plot(d,100*c,c=blue,lw=2.5)
a.scatter(2.1,100*c[2],color=blue,zorder=3)
a.annotate('2.30 points',xy=(2.1,100*c[2]),xytext=(2.87,2.28),color=blue,
           arrowprops=dict(arrowstyle='->',color=blue))
a.text(3.2,1.18,"Two separate meters\non one field",color=blue)
a.text(4.68,-.24,"Independent copies",color=gray)
a.set(ylim=(-.38,2.8),xlim=(1.95,8.1),ylabel="Change in both blanks (percentage points)",
      xlabel="Time between centers in window half-widths")
a.set_title("Reverse the second pulse",loc='left',pad=14)
b.axhline(0,ls='--',c=gray)
b.plot(d,r,c=green,lw=2.5)
b.scatter(2.1,0,c=orange,zorder=3)
b.annotate("Zero at the chosen delay",xy=(2.1,0),xytext=(2.96,.002),
           color=orange,arrowprops=dict(arrowstyle='->',color=orange))
b.text(4.85,-.0067,"Same tuned meter\nat other delays",color=green)
b.set(ylim=(-.011,.0058),xlim=(1.95,8.1),ylabel="Correlation of the two field readings",
      xlabel="Time between centers in window half-widths")
b.set_title("Tune the waveform to cancel correlation",loc='left',pad=14)
fig.savefig(ROOT/'windows.png',dpi=180)
