"""47O. Information per declaration, retries and asymptotic envelope."""
import matplotlib.pyplot as plt
from common import ROOT,style,read,blue,orange,green,gray
import numpy as np
style(plt)
p=[x for x in read("raretag-data") if float(x['g'])==1]
r=[x for x in read("raretag-limit") if float(x['g'])==1 and int(x["L"])>=16]
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.65))
x=[int(row['L']) for row in p]
for key,c,l in [('nats',blue,'Tag information per decision (nats)'),
                ('energy',orange,'Difference energy per decision (thermal units)')]:
    a.semilogy(x,[float(row[key]) for row in p],'.-',lw=2.3,c=c,label=l)
a.set(xlabel="Occupation threshold",ylabel="Expected total per decision",ylim=(.03,4.e7))
a.set_title("Small tags can cost many fresh pulses",weight="bold",loc="left",fontsize=11.8)
a.legend(loc="upper left",frameon=False,fontsize=8.8)
for key,c,l in [('upper',orange,'Bound for any side system'),
                ('lower',blue,'Guaranteed by one binary label'),
                ('target',green,'Common limit')]:
    b.semilogx([float(row['minus_log_I']) for row in r],[float(row[key]) for row in r],
                 '-' if key!='target' else ':',lw=2.3,c=c,label=l)
b.set(xlabel="Negative log of available information I",ylabel=r"$\log(\mathrm{success}/I)\,/\,\sqrt{-\log I}$",
      ylim=(.25,2.55))
b.legend(frameon=False,fontsize=9.1,loc="lower right")
b.set_title("A single bit reaches the leading gain",loc='left',weight='bold',fontsize=11.8)
fig.tight_layout(pad=1.45)
fig.savefig(ROOT/"raretag.png",dpi=180)
