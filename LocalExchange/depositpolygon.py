"""65F. Binary decision regions, classical postprocessing and optical amplitudes."""
from common import np,save,figure,finish,blue,orange,green,gray
from fractions import Fraction as F
from scipy.optimize import linprog

rng=np.random.default_rng(65006)


def chain(vectors):
    out=[(F(0),F(0))]
    for a,b in sorted(vectors,key=lambda v:F(2) if sum(v)==0 else v[1]/sum(v)):
        if a+b:
            x,y=out[-1]
            out.append((x+a,y+b))
    return out


def lower(points):
    out=[]
    for x,y in sorted(set(points)):
        while len(out)>1:
            a,b=out[-2]
            c,d=out[-1]
            if (c-a)*(y-d)>(d-b)*(x-c):
                break
            out.pop()
        out.append((x,y))
    return np.array(out,float)


def split(src,dst):
    # Postprocess each polygon edge into the requested output distribution.
    s=len(src)
    t=len(dst)
    a=np.vstack([np.kron(np.eye(s),np.ones((1,t))),np.kron(src.T,np.eye(t))])
    b=np.r_[np.ones(s),dst.T.ravel()]
    sol=linprog(np.zeros(s*t),A_eq=a,b_eq=b,bounds=(0,None),method='highs',
                options={'primal_feasibility_tolerance':1.e-10})
    assert sol.success,sol.message
    return np.maximum(0,sol.x.reshape(s,t))


def affinity(v):
    return np.sqrt(v[:,0]*v[:,1]).sum()


def meter(p,joint):
    d=len(p)
    # Map prepared columns to (remaining level, receipt, signed pointer).
    u=np.zeros((d,2,2,2))
    u[0,0,:,0]=np.sqrt(p[0]/2)
    u[-1,1,:,1]=np.sqrt(p[-1]/2)*np.array([1,-1])
    for s in range(1,d):
        for q in range(2):
            for j in range(2):
                u[s-q,q,:,j]=np.sqrt(joint[s-1,q,j]/2)*np.array([1,(-1)**j])
    z=u.reshape(-1,2)
    assert abs(z.T@z-np.eye(2)).max()<1.e-7
    reports=[]
    for sign in (1,-1):
        x=(u[:,:,:,0]+sign*u[:,:,:,1])/np.sqrt(2)
        reports.append((x*x).sum(axis=(0,1)))
    v=(reports[0]-reports[1])@np.array([1,-1])/2
    a=(u[:,1,:,0]**2).sum()
    b=(u[:,0,:,1]**2).sum()
    return a,b,v


def run(counts,x,y):
    r=[F(int(c),int(sum(counts))) for c in counts]
    p=np.array(r,float)
    l,h=1-r[0],1-r[-1]
    a,b=l*x,h*y
    R=list(zip(r[1:],r[:-1]))
    D=[(l-a,b),(a,h-b)]
    rt,dt=chain(R),chain(D)
    polygon=lower(rt+dt)
    edges=np.diff(polygon,axis=0)
    rows,dep=np.array(R,float),np.array(D,float)
    j=np.einsum('ki,kj,ka->ija',split(edges,rows),split(edges,dep),edges)
    assert max(abs(j.sum(axis=0)-dep).max(),abs(j.sum(axis=1)-rows).max())<1.e-7
    aa,bb,v=meter(p,j)
    exact=affinity(edges)
    assert max(abs(aa-float(a)),abs(bb-float(b)),abs(v-exact))<1.e-7
    sep=rows[:,None,:]*(dep/dep.sum(axis=0))[None,:,:]
    _,_,blind=meter(p,sep)
    assert blind<=exact+1.e-7 and exact<=min(affinity(rows),affinity(dep))+1.e-7
    return (dict(levels=len(p),weights='/'.join(map(str,counts)),alpha=float(a),
                 beta=float(b),clock=affinity(rows),receipt=affinity(dep),
                 independent=blind,hull=exact,propagated=v,error=abs(v-exact)),
            (np.array(rt,float),np.array(dt,float),polygon),j)


target=[1,99,99,1]
row,polys,joint=run(target,F(20,199),F(20,199))
data=[row]
for counts in [[1,1],[1,0,1],[0,1,1,0],[1,3,0,4,2],[1,1,1],[9,5,3,8],[3,2,7,1,4]]:
    for a,b in [(0,0),(0,1),(1,1),(1,0),(F(1,3),F(2,5))]:
        data.append(run(counts,a,b)[0])
for d in (3,4,6,9):
    for _ in range(25):
        data.append(run(list(rng.integers(1,200,d)),F(int(rng.integers(101)),100),
                        F(int(rng.integers(101)),100))[0])
save('depositpolygon-data',data)
save('depositpolygon-allocation',[dict(total=s+1,receipt=q,low=joint[s,q,0],high=joint[s,q,1])
                                  for s,q in np.ndindex(joint.shape[:2])])

u=.5*np.sqrt(.005/.495)
h=.5*np.sqrt(.095/.4)
g=1/(4*h)-h
edge=1/(4*u)-g-u-h
offset=u+h+.01*edge
prices=[(u,1/(4*u)-g),(h,h),(1/(4*u)-g,u)]
for a,b in prices:
    assert min(a*(b+g),b*(a+g))>=.25-1.e-12
assert abs(row['hull']-offset-.2*g)<1.e-10

cases=[]
for name,mean in [('attain',row['propagated']),('independent',row['independent']),('flag',row['clock'])]:
    m=100000
    a,b=rng.binomial(m,.1,2)/m
    v=2*rng.binomial(m,(1+mean)/2)/m-1
    excess=v-offset-g*(a+b)
    cases.append(dict(case=name,expected=mean,alpha=a,beta=b,beat=v,offset=offset,
                      slope=g,edge_slope=edge,excess=excess,reject=int(excess>.06)))
assert [r['reject'] for r in cases]==[0,0,1]
save('depositpolygon-trials',cases)

curve=[]
for i in range(81):
    curve.append(run(target,F(i,160),F(i,160))[0])
save('depositpolygon-curve',curve)
fig,(a,b)=figure('depositpolygon','The clock and the energy reading constrain the same beat')
for points,label,color,style in zip(polys,['Total','Deposit','Combined'],[blue,orange,green],['--',':','-']):
    a.plot(*points.T,linestyle=style,lw=2 if label!='Combined' else 1.4,
           marker='o' if label=='Combined' else None,color=color,label=label)
a.set(xlabel='Selected mass for low input',ylabel='Selected mass for high input',title='Lower edges of decision regions')
a.legend(fontsize=8,loc='upper left')
for k,label,color in [('receipt','Deposit',orange),('clock','Total',blue),('hull','Combined',green),
                      ('independent','Independent allocation',gray)]:
    b.plot([r['alpha'] for r in curve],[r[k] for r in curve],color=color,label=label,lw=1.8)
b.scatter([.1],[row['hull']],color=green)
b.set(xlabel='Exchange probability on each input',ylabel='Contrast',title='Uneven four-level clock')
b.legend(fontsize=8,loc='lower right')
finish(fig,'depositpolygon')
