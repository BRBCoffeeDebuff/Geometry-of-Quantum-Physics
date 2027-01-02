"""Stop a single fixed optical circuit at alternative complete sections."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
from scipy.optimize import linprog
name='intercept'
rng=np.random.default_rng(78010)
# Hofmann, arXiv:2312.13670, Eqs. 1-4. Keep both ends of the circuit.
keys=[['1','2','3'],['1','S1','D1'],['f','S1','P1'],['f','S2','P2'],
      ['2','S2','D2'],['2','1','3']]
v={'1':[1,0,0],'2':[0,1,0],'3':[0,0,1],'S1':[0,1,1],'D1':[0,1,-1],
   'f':[1,1,-1],'P1':[2,-1,1],'S2':[1,0,1],'P2':[-1,2,1],'D2':[1,0,-1]}
B=np.array([[np.array(v[k])/np.linalg.norm(v[k]) for k in keys0] for keys0 in keys])
# Independently specify the five two-port transformations (row conventions above).
a,b,c=1/np.sqrt(2),1/np.sqrt(3),np.sqrt(2/3)
gates=np.array([[[1,0,0],[0,a,a],[0,a,-a]],
    [[b,0,c],[0,1,0],[c,0,-b]],
    [[1,0,0],[0,.5,np.sqrt(.75)],[0,np.sqrt(.75),-.5]],
    [[b,0,c],[0,1,0],[c,0,-b]],
    [[1,0,0],[0,a,a],[0,a,-a]]])
assert np.max(abs(gates@B[:-1]-B[1:]))<1e-8
def fields(x):
    vec=[x]
    for u in gates:vec.append(u@vec[-1])
    return np.array(vec)
paths=np.array([p for p in product(range(3),repeat=6) if all(
      gates[t][p[t+1],p[t]]!=0 for t in range(5))])
D=np.array([paths[:,t]==i for t in range(6) for i in range(3)],float)
switched=(paths[:,0]!=np.array([1,0,2])[paths[:,-1]])
def flow(p):
    w=p[0,paths[:,0]].copy()
    for t,gate in enumerate(gates):
        # Aggregated output probabilities of each mixing block, divided
        # by its incident probability. Conditional on the unmeasured field.
        support=(gate!=0)
        s=p[t]@support.T
        trans=np.divide(p[t+1],s,out=np.zeros_like(s),where=s>1e-15)
        w*=trans[paths[:,t+1]]
    return w

cases=[('Nx',[2,2,1]),('balanced',[1,1,1]),('first',[1,0,0]),('second',[0,1,0]),
    ('third',[0,0,1]),('phase',[2,1j,-1]),('phase two',[.1j,1,1])]
for i in range(30):cases.append(('random '+str(i),rng.normal(size=3)+1j*rng.normal(size=3)))
summary=[]
all_paths=[]
samples=[]
read=[]
for n,(label,x) in enumerate(cases):
    x=x/np.linalg.norm(x)
    state=fields(x)
    p=abs(state)**2
    err=np.max(abs(state-B@x))
    w=flow(p)
    residual=np.max(abs(D@w-p.ravel()))
    assert max(residual,err)<1e-8 and min(w)>=0
    res=linprog(switched.astype(float),A_eq=D,b_eq=p.ravel(),method='highs')
    assert res.success and abs(res.fun-switched@res.x)<1e-8
    closed=linprog(np.zeros(len(w)),A_eq=np.vstack([D,switched]),b_eq=np.r_[p.ravel(),0],method='highs')
    gap=p[2,0]-p[1,2]-p[4,2]
    if gap>1e-8:assert not closed.success
    summary.append(dict(input=label,f=p[2,0],D1=p[1,2],D2=p[4,2],gap=gap,minimum_end_change=res.fun,
                flow_end_change=switched@w,closed_possible=int(closed.success),error=err,flow_error=residual))
    if n<2:
        for j,path in enumerate(paths):
            all_paths.append(dict(input=label,route=' '.join(keys[t][k] for t,k in enumerate(path)),
                       flow=w[j],minimum_change=res.x[j],changed=int(switched[j])))
        for t,basis in enumerate(keys):
            for k,key in enumerate(basis):
                read.append(dict(input=label,stage=t,wire=key,direct=p[t,k],
                      coupled=w[paths[:,t]==k].sum(),optimized=res.x[paths[:,t]==k].sum()))
    if n<7:
        for N in [4096,32768,262144]:
            sample=rng.multinomial(N,w/w.sum())
            freq=(D@sample).reshape(6,3)/N
            se=np.sqrt(np.maximum(0.,p*(1-p))/N)
            assert np.max(abs(freq-p)-6*se)<1e-8
            samples.append(dict(input=label,n=N,max_abs_error=np.max(abs(freq-p)),
                       end_change=switched@sample/N,expected=switched@w))
save(name+'-data',summary)
save(name+'-paths',all_paths)
save(name+'-read',read)
save(name+'-samples',samples)
# Compare ordinary unitary propagation with actual dephasing after the first coupler.
tests=[]
for label,x in cases[:7]:
    x=x/np.linalg.norm(x)
    ans=fields(x)
    inc=abs(ans[1])**2
    nextp=(abs(gates[1])**2)@inc
    tests.append(dict(input=label,uninterrupted=abs(ans[2,0])**2,read_earlier=nextp[0]))
save(name+'-controls',tests)
# One untouched beam wire spans seven possible sections. Score it twice for
# each of three distinct names and dump it in the seventh section.
witness=[]
for i in '1234578':
    pair=next((e for e in ['17','25','34'] if i in e),None)
    witness.append(dict(setting=i,observed=pair or 'dump',success=int(pair!=None)))
assert sum(r['success'] for r in witness)==6
save(name+'-trials',witness)
fig,(ax,bx)=figure(name,'One circuit can reproduce a basis without preserving a trajectory',(12.1,4.2))
for t,u in enumerate(gates):
    for i,j in zip(*np.nonzero(u)):
        ax.plot([t,t+1],[2-j,2-i],color='#bdd0da',lw=1.5,zorder=0)
for t,r in enumerate(keys):
    for k,e in enumerate(r):
        col=orange if e in ['f','D1','D2'] else blue
        ax.text(t,2-k,e,ha='center',va='center',color='white',weight='bold',fontsize=9,
            bbox=dict(boxstyle='round,pad=.36',facecolor=col,edgecolor='none'))
ax.set(xlim=(-.27,5.27),ylim=(-.35,2.36),yticks=[],xlabel='Possible stopping stage',title='The two outer columns describe the same basis')
ax.spines['left'].set_visible(False)
labels=['f','D1','D2']
I=np.arange(3)
for k,(key,lab,cl) in enumerate([('direct','Wave',blue),('coupled','Route mixture',green)]):
    values=[next(o[key] for o in read if o['input']=='Nx' and o['wire']==e) for e in labels]
    bx.bar(I+(k-.5)*.31,values,width=.3,color=cl,label=lab)
bx.axhline(1/9,c=orange,ls='--',label='Bound on f with same endpoints')
bx.set(xticks=I,xticklabels=labels,ylim=(0,.42),ylabel='Probability',title='The individual readings still agree')
bx.legend(fontsize=8,loc='upper right')
finish(fig,name)
