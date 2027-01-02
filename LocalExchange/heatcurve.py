"""90M. Heat sublevels in the stationary-slot limit."""
from math import sqrt
from decimal import Decimal, localcontext
from scipy.linalg import null_space
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
from common import np, save, figure, finish, blue, green, orange, gray

name = "heatcurve"
rng = np.random.default_rng(90013)
tol = 1e-9
cases,curves,wit,cal,grid,finite = [],[],[],[],[],[]


def heat(z):
    p = abs(np.asarray(z))**2
    return (p/(1+p)).sum(axis=-1)


def inverse(y):
    return np.sqrt(y/(1-y))


def least(z):
    # Differentiate F in the full real space, then project out the normal.
    d = np.column_stack([z.real,z.imag])
    p = (d*d).sum(axis=1)
    grad = (2*d/(1+p[:,None])**2).ravel()
    A = np.diag(np.repeat(2/(1+p)**2,2))
    for k,v in enumerate(d):
        A[2*k:2*k+2,2*k:2*k+2] -= 8*np.outer(v,v)/(1+p[k])**3
    Q = null_space(grad[None,:])
    return np.linalg.eigvalsh(Q.T@A@Q)[0]


def boundary(u,H):
    return brentq(lambda r: heat(r*u)-H,0.,1e5,xtol=1e-14)*u


for n in [2,3,5,17]:
    for H in [.01,.249,.25,.3,.49,.49999,.5,.50001,.55,.9,1.,1.9,n-.02]:
        if H>=n:
            continue
        y = np.zeros(n)
        y[:2] = min(H/2,.99)
        if n>2 and H>1.98:
            y[:] = H/n
        phase = np.exp(1j*rng.uniform(-np.pi,np.pi,n))
        x = inverse(y)*phase
        assert abs(heat(x)-H)<tol
        l = least(x)
        if H<=.5:
            assert l>=-tol
        else:
            assert l<0
            # Exchange two radial displacements, then move halfway to their
            # common rescaling back to the requested boundary.
            d = min(.14,.2*sqrt(H-.5))
            direction = np.zeros(n)
            direction[:2] = [d,-d]
            f = inverse(y)
            test = (f+direction)*phase
            assert heat(test)<H
            scale = brentq(lambda c: heat(c*test)-H,1.,2.,xtol=1e-14)
            left = .5*(1+scale)*(f+direction)*phase
            right = .5*(1+scale)*(f-direction)*phase
            mid = (left+right)/2
            assert max(heat(left),heat(right))<H<heat(mid)
            wit.append(dict(n=n,H=H,endpoint=heat(left),mid=heat(mid),
                         endpoint_gap=H-heat(left),crossing=heat(mid)-H))
        chord = -np.inf
        smallest = l
        for _ in range(70):
            z = rng.normal(size=(2,n))+1j*rng.normal(size=(2,n))
            L,R = [boundary(v,H) for v in z]
            smallest = min(smallest,least(L))
            s = rng.random()
            chord = max(chord,heat(s*L+(1-s)*R)-H)
        if H<=.5:
            assert smallest>=-tol and chord<tol
        cases.append(dict(n=n,H=H,symmetric=l,min_curvature=smallest,worst_chord=chord))

for H in [.1,.25,.49,.5,.501,.51,.7,.9,.99]:
    for u in np.linspace(0,1,161):
        z = inverse(H*np.array([u,1-u]))
        curves.append(dict(H=H,u=u,first=z[0],second=z[1],curvature=least(z)))
for n in [1,2,3,4,5,6,8,12,17,32,64]:
    H = .1*n
    grid.append(dict(n=n,physical_trip=.1,slot_threshold=H,
                     stationary_convex=int(n==1 or H<=.5)))
for r in (1.,3.):
    for label,z in [("left",[r,0.]),("right",[0.,r]),("mean",[r/2,r/2])]:
        ref = heat(z)
        assert abs(ref-1)>.05
        cal.append(dict(r=r,probe=label,stationary=ref,cross=int(ref>1)))
        for a in (.01,.3,10.):
            state = [0.,0.]
            peak = 0.
            for p in np.square(z):
                sol = solve_ivp(lambda _,s: [(p*(1-s[0])-s[0])/a,s[0]-.002*s[1]],
                       (0.,1.),state,method="Radau",rtol=1e-10,atol=1e-12)
                assert sol.success
                state = sol.y[:,-1]
                peak = max(peak,max(sol.y[1]))
            finite.append(dict(r=r,probe=label,a=a,at_end=state[1],
                               peak_sampled=peak,cross=int(peak>1)))
assert [d["cross"] for d in finite if d["r"]==3 and d["probe"]=="mean" and d["a"]!=.3]==[1,0]
# Verify the close two-slot separation independently of float arithmetic.
with localcontext() as ctx:
    ctx.prec = 60
    H = Decimal("0.50001")
    r = (H/(2-H)).sqrt()+Decimal("0.000000000003")
    d = Decimal("0.00089")
    value = lambda v: v*v/(1+v*v)
    end = value(r+d)+value(r-d)
    middle = 2*value(r)
    assert end<H<middle
    save(name+"-precision",[dict(H=str(H),r=str(r),d=str(d),endpoint=str(end),mid=str(middle))])
for tag,rows in (("data",cases),("boundary",curves),("witness",wit),("probes",cal),
                 ("resolution",grid),("finite",finite)):
    save(name+"-"+tag,rows)
fig,(a,bx) = figure(name,"How saturation changes the geometry of silence",(10.8,3.95))
for H,c in [(.25,gray),(.5,blue),(.7,green),(.9,orange)]:
    points = np.array([[x['first'],x['second']] for x in curves if x["H"]==H])
    a.plot(*points.T,color=c,label=f"Heat {H:g}")
a.plot([0,3],[3,0],ls=":",color=orange)
a.scatter([1.5],[1.5],color=orange,s=31,zorder=5)
a.set_aspect("equal")
a.set(xlabel="Field in first slot",ylabel="Field in second slot",title="Below the curve the counter is silent")
a.legend(fontsize=8,loc="upper right")
r = np.linspace(.001,3,301)
bx.plot(r,heat(np.column_stack([r,0*r])),label="One lit slot",color=blue)
bx.plot(r,heat(np.column_stack([r/2,r/2])),label="Average field",color=orange)
bx.axhline(1,color=gray,ls=":",label="Probe threshold")
bx.set(xlabel="Field in the lit slot before averaging",ylabel="Heat / S",title="Two silent inputs can have a loud average")
bx.legend(fontsize=8,loc="upper left")
finish(fig,name)
