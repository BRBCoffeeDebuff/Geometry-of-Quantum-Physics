"""67A. Match a received prefix and keep the tail as a separate record."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
rng=np.random.default_rng(67001)
pairs=[(0,1),(0,2),(1,2)]
rows=[(0.,0.,np.pi/2),(.5,np.pi/3,np.pi/3),(.5,-np.pi/3,2*np.pi/3)]
bits=np.array(list(product([0,1],repeat=3)))
dark=.0001
eta=.85
G=np.array([.03,.96,.01])


def fields(n,i,style):
    z,u,v=rows[i]
    # Times are aligned at output gates. z is extracted before delay.
    g=np.ones(n)/np.sqrt(n)
    a=np.r_[g,0.]*.5*np.exp(1j*u)
    b=np.r_[0.,g]*np.sqrt(.75-z)*np.exp(1j*v)
    if style!='static':
        a[0]=.5*g[0]
    if style=='late switch':
        a[1]=.5*g[0] if n>=2 else 0.
    return np.array([[1,1,0],[1,-1,0],[0,0,np.sqrt(2)]])@np.vstack(
              [a,b,np.r_[g,0.]*np.sqrt(z)])/np.sqrt(2)


def predict(p,i):
    # p counts probabilities in the first n slots only.
    def silent(S):
        h=1-eta*sum(p[j] for j in S)
        return (1-dark)**len(S)*(G@[1.,h,h*h])
    j,k=pairs[i]
    return silent([j])+silent([k])-2*silent([j,k])


def visit(H):
    # Enumerate each possible detected or lost photon destination, including time.
    paths=[(0,1-eta)]
    n=H.shape[1]-1
    for i,t in product(range(3),range(n+1)):
        paths.append(((4>>i) if t<n else 8,eta*H[i,t]))
    initial=np.zeros(16)
    for m,r in enumerate(bits):
        initial[m]=dark**sum(r)*(1-dark)**(3-sum(r))
    final=G[0]*initial
    for w in G[1:]:
        dist=np.zeros_like(initial)
        for j,v in enumerate(initial):
            for flag,prob in paths:
                dist[j|flag]+=v*prob
        final+=w*dist
        initial=dist
    assert abs(sum(final)-1)<1e-10
    return final.reshape(2,8)


data=[]
tables=[]
samples=[]
fig,(a,b)=figure('beforetail','Switching after the first slot keeps the earlier records comparable')
for n in [1,2,3,4,8,16,32]:
    for style in ['switched','static','late switch','dephased']:
        wave=[fields(n,i,style) for i in range(3)]
        err=[max(abs(wave[i][j,:n]-wave[k][j,:n])) for j,i,k in
             [(0,0,1),(1,0,2),(2,1,2)]]
        if style=='switched':
            assert max(err)<1e-10
        dist=[]
        score=0.
        ideal=0.
        for i,F in enumerate(wave):
            P=abs(F)**2
            if style=='dephased':
                P[:2]=P[:2].sum(axis=0)/2
            assert abs(P.sum()-1)<1e-10
            full=visit(P)
            dist.append(full)
            p=P[:,:n].sum(axis=1)
            j,k=pairs[i]
            scored=full.sum(axis=0)@(bits[:,j]^bits[:,k])
            assert abs(scored-predict(p,i))<1e-10
            ideal+=(p[j]+p[k])/3
            score+=scored/3
            if style=='switched':
                tables.append(dict(n=n,setting=i,A=p[0],B=p[1],C=p[2],late=P[:,-1].sum(),
                           score=scored,late_report=sum(full[1])))
            if n==8 and i<2 and style=='switched':
                a.step(np.arange(n+2)+.5,np.r_[F[0].imag,0.],where='post',
                      c=[blue,orange][i],ls=['-','--'][i],lw=[2.6,1.6][i],
                      label=['No tap','Tap on'][i])
        if style=='switched':
            assert abs(ideal-(1-.5/n))<1e-10
        data.append(dict(n=n,style=style,ideal=ideal,prediction=score,
                    prefix_error=max(err) if style!='dephased' else 'not a single field'))
        if n==8 and style=='switched':
            counts=rng.multinomial(20000,np.array(dist).ravel()/3).reshape((3,2,8))
            for i,(j,k) in enumerate(pairs):
                for t in range(2):
                    row=counts[i,t]
                    samples.append(dict(setting=i,late=t,N=sum(row),points=row@(bits[:,j]^bits[:,k]),
                            **{f'p{m:03b}':v for m,v in enumerate(row)}))
save('beforetail-data',data)
save('beforetail-law',tables)
save('beforetail-trials',samples)
a.axvline(8.5,ls=':',c=gray,label='Deadline')
a.set(xlabel='Arrival slot',ylabel='Imaginary part of field at A',xticks=range(1,10),ylim=(-.04,.39))
a.legend(fontsize=8)
for style,name,c in [('switched','Switched',blue),('dephased','No coherence',orange)]:
    sub=[r for r in data if r['style']==style]
    b.semilogx([r['n'] for r in sub],[r['prediction'] for r in sub],'o-',c=c,label=name)
b.axhline(2/3,ls='--',c=gray,label='Local ceiling')
b.set(xlabel='Slots in the incident pulse',ylabel='Mean disagreement',ylim=(.28,.99))
b.legend(fontsize=8,ncol=2)
finish(fig,'beforetail')
