"""A second angle identifies what one ray misses."""
import numpy as np
from matplotlib import pyplot as plt
from common import ROOT,read,style,blue,orange,gray,green
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12,5.2))
fig.subplots_adjust(left=.076,right=.96,top=.715,bottom=.22,wspace=.32)
fig.text(.046,.91,"One phase can hide half of the response",size=17,weight="bold")
fig.text(.046,.83,"A detector sensitive to one quadrature matches the reference at zero degrees for every strength. A quarter turn separates them.",size=10.6)
x=np.linspace(0,180,301)
for y,c,s,label in [(np.ones_like(x),blue,'-','Ideal reference'),(np.cos(np.deg2rad(x))**2,orange,'--','One quadrature')]:
    a.plot(x,y/np.e,color=c,ls=s,lw=2.5,label=label)
a.scatter([90,90],[1/np.e,0],color=[blue,orange],zorder=3)
a.axvline(90,ls=':',color=gray,lw=1)
a.set_ylim(-.018,.416)
a.set_xlim(0,180)
a.set_xticks([0,45,90,135,180])
a.set_xlabel('Phase in degrees')
a.set_ylabel('Probability of the exact amount')
a.set_title('Response to a wave of strength one',loc='left',size=12)
a.legend(loc='center',bbox_to_anchor=(.5,.56),frameon=True,facecolor='white',edgecolor='white',framealpha=1,fontsize=9)
r=read('quarter-weak')
for m,e,c,l,mark in [(2,0,blue,'Two phases, exact','o'),(4,0,green,'Four phases, exact','s'),(4,.0001,orange,'Four phases, ±0.0001','^')]:
    rows=[a for a in r if int(a['phases'])==m and float(a['absolute_error'])==e]
    b.loglog([float(a['t']) for a in rows],[float(a['distance_upper']) for a in rows],color=c,marker=mark,lw=2,label=l)
b.set_xlabel('Wave strength')
b.set_ylabel('Upper bound on reference distance')
b.set_title('Faint probes without independent splitting',loc='left',size=12)
b.set_ylim(.0007,2.2)
b.legend(loc='lower right',fontsize=9,frameon=False)
fig.text(.046,.046,'The four phases include the reversed waves. Fainter probes reduce geometric error but make small probability errors more costly.',color=gray,fontsize=10)
fig.savefig(ROOT/'quarter.png',dpi=180)
