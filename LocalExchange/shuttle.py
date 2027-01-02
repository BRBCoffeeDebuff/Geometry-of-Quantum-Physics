"""Move the same intensity pattern between sources. Counts include invalid trials."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.signal import fftconvolve
slope=np.log(2.)
rules=[('ordinary',0.,0.,.8),('shared',slope,slope,.8),('different',slope,0.,.8),
       ('loss',0.,0.,-.2),('silent',slope,0.,0.)]
combs={'doublet':[(0,.7),(1,.3)],'overlap':[(0,.2),(.0625,.3),(.125,.5)]}
def mesh(n):
    h=1/(16*n)
    f=(np.arange(2*n)+.5)/n
    return h,f/f.sum(),np.ones(n)/n
def pattern(p,A,h):
    z=np.zeros(len(p)+int(round(A[-1][0]/h)))
    for d,v in A:
        j=round(d/h)
        z[j:j+len(p)]+=v*p
    return z
def meter(p,b,h):
    v=p*np.exp(-b*(np.arange(len(p))+.5)*h)
    return v/v.sum()
def trial(n,A,rule,first):
    h,p,g=mesh(n)
    name,b,c,eta=rule
    if first:p=pattern(p,A,h)
    else:g=pattern(g,A,h)
    left=meter(p,b,h)
    right=meter(g,c,h)
    if eta<0:right*=.8+eta*(np.arange(len(g))+.5)*h
    else:right*=eta
    # Discrete quadrature for uniform read noise on the second detector.
    right=np.convolve(right,np.ones(n)/n)
    z=fftconvolve(left,right)
    t=3+(np.arange(len(z))+1.5-n/2)*h
    if n<=64:
        i,j=np.indices((len(left),len(right)))
        bins=np.bincount((i+j).ravel(),weights=np.outer(left,right).ravel())
        assert np.max(abs(z-bins))<1.e-11
    return z,t,1-z.sum()
def compare(n,tag,rule):
    x,t,r=trial(n,combs[tag],rule,True)
    y,ty,s=trial(n,combs[tag],rule,False)
    assert np.array_equal(t,ty)
    v=.5*(abs(x-y).sum()+abs(r-s))
    lo=t<3.5
    if rule[0] in ('shared','ordinary','silent'):assert v<1.e-8
    return dict(n=n,comb=tag,model=rule[0],A_low=x[lo].sum(),B_low=y[lo].sum(),
                A_invalid=r,B_invalid=s,mean_diff=(x-y)@t,TV=v)
rows=[compare(n,tag,rule) for n in (4,16,64,256) for tag in combs for rule in rules]
save('shuttle-data',rows)
for case in rows:
    if case['comb']=='doublet' and case['model']=='different':
        assert abs(case['TV']-.8*(14/17-.7))<1.e-8
steps=[]
# Independent smooth score of every valid sum, with zero score for invalids.
for n in (4,8,16,32,64,128,256,512,1024,2048,4096):
    x,t,r=trial(n,combs['overlap'],rules[1],True)
    val=x@np.cos(3*t)
    steps.append(dict(n=n,score=val,change=abs(val-steps[-1]['score']) if steps else 0.))
assert steps[-1]['change']<1.e-8
save('shuttle-steps',steps)
fig,(L,R)=figure('shuttle','Move the spectral pattern and compare the sum',size=(10.2,3.85))
for ax,rule,title in [(L,rules[1],'Same preference'),(R,rules[2],'Only the first meter favors low frequencies')]:
    for first,col,style,label in [(True,blue,'-','Pattern on first pulse'),(False,orange,'--','Pattern on second pulse')]:
        x,t,r=trial(64,combs['doublet'],rule,first)
        ax.plot(t,np.cumsum(x),color=col,ls=style,label=label)
    ax.set(xlabel='Sum frequency',ylim=(0,.97))
    ax.set_title(title,fontsize=10)
L.set_ylabel('Cumulative fraction of all launches')
L.legend(loc='lower right',fontsize=8)
R.axvline(3.5,color=gray,ls=':',lw=1.)
finish(fig,'shuttle')
print(rows[-8],steps[-1])
