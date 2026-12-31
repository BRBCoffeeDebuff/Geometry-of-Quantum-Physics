"""Reader figures. Use only forward trajectories and analytic constructions."""
from model import evolve,np
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from matplotlib.lines import Line2D
from binary import write
ink,muted,blue,rust,teal='#172d42','#4d6372','#195aa5','#c14519','#008174'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'text.color':ink,
 'axes.labelcolor':ink,'xtick.color':muted,'ytick.color':muted,'axes.edgecolor':'#bacad0',
 'axes.spines.right':False,'axes.spines.top':False,'axes.titleweight':'bold','axes.titlecolor':ink})
def title(fig,a,b):
    fig.text(.055,.94,a,fontsize=21,weight='bold')
    fig.text(.055,.884,b,fontsize=12,color=muted)
def tie():
    fig,axes=plt.subplots(2,2,figsize=(12.5,8.3))
    fig.subplots_adjust(top=.775,bottom=.15,left=.09,right=.96,wspace=.21,hspace=.47)
    title(fig,'What happens where the scores cross?',
        'Two equal links   /   Gains 70 and 30 percent   /   The shaded region marks the 75% cap on the larger deposit.')
    rows=[]
    for ax,T,span in zip(axes.flat,[1,32,128,2048],[.27,.27,.08,.012]):
        x=np.linspace(.7-span,.7+span,501)
        q=evolve(x,T)
        for xx,(c,a,b) in zip(x,q):
            rows.append(dict(T=T,X=xx,q0=c,q1=a,q2=b))
        ax.fill_between(x,0,1,where=q[:,1:].max(1)<=.75,color='#e5f1ef',lw=0)
        ax.axvline(.7,color=muted,ls=':',lw=1.1)
        ax.axhline(.75,color='#9dafba',ls='--',lw=.9)
        for i,color,ls in [(1,blue,'-'),(2,rust,'--'),(0,teal,'-.')]:
            ax.plot(x,q[:,i],lw=2.6,ls=ls,color=color,clip_on=False)
        ax.set(xlim=(x[0],x[-1]),ylim=(0,1),xticks=np.linspace(x[0],x[-1],5),
               yticks=[0,.25,.50,.75,1])
        ax.yaxis.set_major_formatter(PercentFormatter(xmax=1,decimals=0))
        ax.set_title(f'T = {T:,}',loc='left',pad=10)
        ax.set_title(f'Center at tie   {q[250,0]*100:.3g}%',loc='right',fontsize=10,fontweight='normal',pad=10)
    fig.text(.5,.079,'Residual share X   •   Horizontal scale changes between panels',ha='center',color=muted)
    fig.legend([Line2D([],[],color=c,ls=s,lw=2.6) for c,s in [(blue,'-'),(rust,'--'),(teal,'-.')]],
               ['Port 1','Port 2','Center at turn'],loc='lower center',frameon=False,ncol=3)
    fig.savefig('tie.png',dpi=155)
    write('profiles',rows)
def circle(ax):
    t=np.linspace(0,2*np.pi,250)
    ax.plot(np.cos(t),np.sin(t),color='#c1cdd2')
    ax.axhline(0,color='#dce2e4',lw=.9)
    ax.axvline(0,color='#dce2e4',lw=.9)
    ax.set(aspect='equal',xlim=(-1.28,1.28),ylim=(-1.28,1.28))
    ax.axis('off')
def arrow(ax,x,y,color):
    ax.annotate('',xy=(x,y),xytext=(0,0),arrowprops=dict(arrowstyle='-|>',lw=2.4,color=color,mutation_scale=16))
def pictures():
    fig,axes=plt.subplots(1,3,figsize=(12,5))
    fig.subplots_adjust(left=.04,right=.96,bottom=.19,top=.77,wspace=.23)
    title(fig,'One wave, two coefficients','Hold the polarization fixed. Rotate the phase of just one arm relative to the reference.')
    for ax,t in zip(axes,[0,np.pi/2,np.pi]):
        circle(ax)
        ax.text(1.03,-.17,'cos',color=muted)
        ax.text(.06,1.08,'sin',color=muted)
        arrow(ax,np.cos(t),np.sin(t),blue)
        ax.text(0,-1.33,f'{int(np.degrees(t))}°   •   Arm intensity 1',ha='center',weight='bold')
        ax.text(0,-1.63,f'Combined fraction  {(1+np.cos(t))/2:.1f}',ha='center',color=teal)
    fig.savefig('quarter.png',dpi=140)
    fig,axes=plt.subplots(1,3,figsize=(12,5))
    fig.subplots_adjust(left=.04,right=.96,bottom=.19,top=.77,wspace=.23)
    title(fig,'The same chord in three experiments','Draw from each opposite port direction (dots) to the unit input (arrow). Use squared lengths.')
    for ax,t,angles,caption,value in zip(axes,[np.pi/3,0,np.pi],[[0,np.pi],[0,2*np.pi/3,-2*np.pi/3],[np.pi/3,4*np.pi/3]],
            ['Binary at 60°','Aligned trine','Singlet given Alice +'],
            ['3 / 4','4 / 6 = 2 / 3','1 / 4 agreement at 60°']):
        circle(ax)
        x,y=np.cos(t),np.sin(t)
        for j,a in enumerate(angles):
            u,v=-np.cos(a),-np.sin(a)
            col=rust if j==0 else teal
            ax.plot([u,x],[v,y],lw=2.8 if j==0 else 1.5,color=col)
            ax.scatter(u,v,s=45,color=col,zorder=6)
        arrow(ax,x,y,blue)
        ax.text(0,-1.33,caption,ha='center',weight='bold')
        ax.text(0,-1.63,value,ha='center',color=rust)
    fig.savefig('chords.png',dpi=140)
if __name__=='__main__':
    tie()
    pictures()

def crossings():
    from scipy.optimize import brentq
    x=np.linspace(0,1,2001)
    roots=[]
    for t in (16,32,128,2048):
        m=np.max(evolve(x,t)[:,1:],axis=1)
        for i in np.where(np.diff(m<=.75))[0]:
            root=brentq(lambda a:max(evolve(a,t)[0,1:])-.75,x[i],x[i+1])
            roots.append(dict(T=t,x=root,capped_on_left=bool(m[i]<=.75)))
    write('crossings',roots)

if __name__=='__main__':
    crossings()
