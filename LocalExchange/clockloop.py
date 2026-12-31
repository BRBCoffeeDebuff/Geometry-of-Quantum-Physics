"""64V. Direct four-arm propagation, random trial records and time-gate checks."""
from common import np,save,figure,finish,blue,orange,green,gray

pi=np.pi
had=np.array([[1,1],[1,-1]])/np.sqrt(2)
mix=np.kron(had,had)
idx=np.arange(4)
rng=np.random.default_rng(64022)


def arms(a,closed):
    z=np.stack([np.ones(a.shape),np.exp(-1j*a)],axis=-1)/np.sqrt(2)
    phase=np.stack([-(idx%2),idx//2],axis=-1)
    v=(z[:,None,:]*mix[:,0,None])*np.exp(1j*a[:,None,None]*phase)
    if closed:
        v=mix@v
    power=abs(v)**2
    mass=power.sum(axis=2)
    assert np.max(abs(mass.sum(axis=1)-1))<1.e-12
    if closed:
        assert np.max(mass[:,3])<1.e-12
        assert np.max(abs(2*power[:,0]-np.cos(a[:,None]/2)**2))<1.e-12
        assert np.max(power[:,1,0]+power[:,2,1])>.1
        assert np.max(power[:,1,1]+power[:,2,0])<1.e-12
    beat=(power.min(axis=2)>1.e-22)
    return mass,beat,np.angle(v[:,:,1]*v[:,:,0].conj())


def moment(a,closed,k,height):
    mass,beat,angle=arms(a,closed)
    return np.sum(mass*beat*height*np.cos(k*angle),axis=1)


def experiment(closed,order,visibility):
    count=100000
    a=rng.uniform(0,2*pi,count)
    mass,beat,angle=arms(a,closed)
    port=(mass.cumsum(axis=1)<rng.random((count,1))).sum(axis=1)
    assert (port<4).all()
    who=np.arange(count),port
    v=visibility*beat[who]
    phi=angle[who]
    # Draw the time stamp itself from the exit law by rejection sampling.
    clock=np.empty(count)
    todo=np.arange(count)
    while len(todo):
        theta=rng.uniform(0,2*pi,len(todo))
        yes=(1+v[todo])*rng.random(len(todo))<=1+v[todo]*np.cos(order*(theta-phi[todo]))
        clock[todo[yes]]=theta[yes]
        todo=todo[~yes]
    return -4*np.cos(a)*np.cos(13*clock)


rows,trials=[],[]
for name,k,v in [('filter',1,2*np.sqrt(.0099)),('independent',1,1.),('ripple',13,.8)]:
    for count in [8,12,13,14,16,28,64,512]:
        a=2*pi*np.arange(count)/count
        m1=moment(a,False,k,v/2)
        m2=moment(a,True,k,v/2)
        signed=np.mean(-4*np.cos(a)*(m1-m2))
        rows.append(dict(model=name,settings=count,score_order=k,
                         max_difference=max(abs(m1-m2)),weighted=signed))
        if count>=28:
            assert abs(signed-(.4 if k==13 else 0))<1.e-9
        if count==12:
            assert max(abs(m1-m2))<1.e-10
    op=experiment(False,k,v)
    cl=experiment(True,k,v)
    trials.append(dict(model=name,open_mean=op.mean(),closed_mean=cl.mean(),
                       score=op.mean()-cl.mean(),
                       sdev=np.sqrt((op.var()+cl.var())/len(op))))
save('clockloop-data',rows)
save('clockloop-trials',trials)

# Fixed readouts of the reference law. Compute interval values by circular
# shifts and cumulative sums on midpoint cells, then integrate mixer outputs.
w=pi/4
q=.99
r=np.sqrt((1-q)/q)
delta=np.arccos(r)
d=.32019196479421647
l=pi/2
gates=[]
for n in [512,2048,8192,32768]:
    t=2*pi*(np.arange(n)+.5)/n
    x=np.minimum(t,2*pi-t)
    c=(1-np.cos(d))/d
    fall=(pi-d)*c+d*np.sin(d)
    z=np.where(x<l,l/d*(1-np.cos(d*x/l)),
               np.where(x<l+d,l*c+(x-l)*np.sin(d),
                        fall-(l-d)/d*(1-np.cos(d*(pi-x)/(l-d)))))
    a=2*pi*np.arange(n)/n
    power0,b0,t0=arms(a,False)
    power1,b1,t1=arms(a,True)
    for name,f in [('filter',1+2*np.sqrt(.0099)*np.cos(t)),
                   ('independent',1+np.cos(t)),
                   ('extreme',q*(1+fall/2-z)),('point',(t==t[0]).astype(float))]:
        p=f/f.sum()
        curve=np.r_[0,np.cumsum(np.tile(p,2))]
        data=dict(model=name,cells=n)
        for tag,center,half in [('bright',0,l),('left',pi-delta,w),('right',pi+delta,w)]:
            length=round(n*half/pi)
            first=round(n*(center-half)/(2*pi))
            def prob(power,beat,phase):
                start=(first-np.rint(n*phase/(2*pi)).astype(int))%n
                report=np.where(beat,curve[start+length]-curve[start],length/n)
                return np.sum(power*report,axis=1)
            residual=np.mean(-4*np.cos(a)*(prob(power0,b0,t0)-prob(power1,b1,t1)))
            start=first%n
            original=curve[start+length]-curve[start]
            proj=np.sum(p*np.cos(t-2*pi*(first+length/2)/n))*2*np.sin(half)/pi
            if tag=='bright':
                assert abs(residual-original+half/pi+proj)<8/n
            data[tag]=original
            data[tag+'_residual']=residual
        data['dark']=(data['left']+data['right'])/2
        data['dark_residual']=(data['left_residual']+data['right_residual'])/2
        data['partial_excess']=q*(1-r*r)*w/pi-data['dark']
        data['budget']=.5+2*np.sqrt(q*(1-q))*w/(pi*np.sin(w))+data['bright_residual']+(
            data['dark_residual']+data['partial_excess'])/(r*np.sin(w))
        gates.append(data)
save('clockloop-gates',gates)
assert abs(trials[0]['score'])<.12 and trials[2]['score']>.12
fig,(a,b)=figure('clockloop','A regular phase scan can miss a clock with thirteen peaks')
t=np.linspace(0,2*pi,751)
def difference(t):
    return moment(t,False,13,.4)-moment(t,True,13,.4)
a.plot(t/(2*pi),difference(t),color=blue,lw=1.7,label='Open minus mixed')
steps=2*pi*np.arange(12)/12
a.scatter(steps/(2*pi),difference(steps),color=orange,zorder=3,label='12 regular steps')
a.set(xlabel='Phase shift in turns',ylabel='Change in mean cosine score',ylim=(-.47,.56))
a.legend(fontsize=8,loc='upper center',ncol=2)
v=np.array([z['score'] for z in trials])
err=3*np.array([z['sdev'] for z in trials])
b.bar(['Filter','Independent','13 peaks'],v,yerr=err,color=[green,gray,blue],width=.6,capsize=4)
b.axhspan(-.12,.12,color=gray,alpha=.10)
b.axhline(.12,color=orange,ls='--',label='Upper threshold')
b.set(ylabel='Weighted difference at random phases',ylim=(-.14,.55))
b.legend(fontsize=8,loc='upper left')
finish(fig,'clockloop')
