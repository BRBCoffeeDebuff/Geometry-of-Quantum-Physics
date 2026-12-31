"""Four angular profiles constrained by the absence of a distant signal, Note 26V."""
from math import sqrt,ceil,log,pi
from fractions import Fraction as Q
import numpy as np
from scipy.special import eval_legendre, roots_legendre
from scipy.spatial.transform import Rotation
from regions import save
from square import TSTAR,shape
from square_certificate import candidate,bernstein,legendre,add,scale
from steering import quantum

TOL=1e-10
SIGN=np.array([1.,1.,-1.,-1.])
TESTS=(0.,1/7,TSTAR,1/3,3/5,1.)
DEGREES=(*range(13),17,23)


def certificate():
    a,b=candidate()
    results=[]
    for l,(p,q) in enumerate(zip(legendre(2,-1,15),legendre(1,0,15))):
        for name,poly in [('common',add([Q(1)],p,scale(q,-2))),
                          ('opposite',add([Q(1)],p,scale(q,2))),
                          ('within',add([Q(1)],scale(p,-1)))]:
            coeff=bernstein(poly,a,b)
            low,high=min(coeff),max(coeff)
            if (l==0 and name!='opposite') or (l==1 and name=='common'):
                assert low==high==0
            elif l==2 and name=='opposite':
                assert low>Q(85,1000) and high<Q(86,1000)
            else:
                assert low>Q(15,100)
            results.append(dict(degree=l,mode=name,lo12=int(low*10**12),hi12=-int((-high*10**12)//1)))
    save("axes-certificate",results)


def integrations(t,order):
    z,w=roots_legendre(order)
    phi=np.arange(2*order+1)*2*pi/(2*order+1)
    u=np.sqrt(1-z[:,None]**2)*np.exp(1j*phi)
    grid=np.stack([u.real,u.imag,z[:,None]+0.*u.real],axis=-1).reshape(-1,3)
    weight=np.repeat(.5*w/len(phi),len(phi))
    directions=shape(t)
    x=grid@directions.T
    # Construct the actual four columns from Legendre coefficients, then integrate.
    out=[]
    for l in DEGREES:
        columns=np.polynomial.legendre.legval(x,[0]*l+[1])*SIGN*sqrt(2*l+1)
        gram=columns.T@(columns*weight[:,None])
        out.append(gram)
    return out


def check_grams():
    data=[]
    for t in TESTS:
        low,adequate,refined=[integrations(t,n) for n in (8,24,40)]
        for l,bad,g,r in zip(DEGREES,low,adequate,refined):
            p=eval_legendre(l,2*t-1)
            q=eval_legendre(l,t)
            theory=np.array([1+p-2*q,1+p+2*q,1-p,1-p])
            expected=np.array([[1,p,-q,-q],[p,1,-q,-q],[-q,-q,1,p],[-q,-q,p,1]])
            errors=[np.max(abs(k-expected)) for k in (bad,g,r)]
            assert max(errors[1:])<TOL
            assert np.max(abs(np.linalg.eigvalsh(g)-np.sort(theory)))<TOL
            rank=sum(np.linalg.eigvalsh(g)>TOL)
            need=4
            if t==1 or l==0:
                need=1
            elif t==0:
                need=2
            elif l==1 or (t==1/7 and l==4) or (t==1/3 and l in (2,5)) or (t==3/5 and l==3):
                need=3
            assert rank==need,(l,t,rank)
            data.append(dict(t=t,degree=l,common=theory[0],opposite=theory[1],within=theory[2],
                 rank=rank,error8=errors[0],error24=errors[1],error40=errors[2]))
    save("axes-gram",data)
    print("worst Gram errors",*[max(d[k] for d in data) for k in ("error8","error24","error40")])


def weight_settings(t):
    h,r=sqrt(t),sqrt(1-t)
    k=2*t-1
    assert abs(k)<=r
    path=[(1.,k),(k,-k),(-k,-1.)]
    rows=[]
    for j in range(2):
        for i,(a,b) in enumerate(path):
            center=(a+b)/(2*h)
            sep=(a-b)/(2*r)
            free=sqrt(max(0.,1-center**2-sep**2))
            for turn in (1,-1):
                v=np.array([center,turn*sep,free])
                if j: v=v[[0,2,1]]
                dot=shape(t)@v
                assert abs(v@v-1)<TOL
                assert np.max(abs(dot[2*j:2*j+2]-([a,b] if turn==1 else [b,a])))<TOL
                rows.append(dict(pair=j+1,step=i+1,turn=turn,x=v[0],y=v[1],z=v[2],
                                 a=dot[0],b=dot[1],c=dot[2],d=dot[3]))
    save("axes-settings",rows)


def control(v,epsilon=.25):
    p=.5*(1+shape(TSTAR)@v)
    rates=p+epsilon*np.array([v[2]**3,-v[2]**3,0.,0.])
    assert rates.min()>=-TOL and rates.max()<=1+TOL
    a=.5*rates.reshape(2,2)
    full=np.stack((a,.5-a),axis=-1)
    assert np.max(abs(full.sum(2)-.5))<TOL
    assert np.max(abs(full[0].sum(0)-full[1].sum(0)))<TOL
    return full


def test_cases():
    data=[]
    xy=shape(TSTAR)
    for v in np.concatenate([xy,-xy,np.eye(3),-np.eye(3)]):
        # The last row of the right rotation is the requested analyser.
        trial=np.eye(3)[np.argmin(abs(v))]
        w=np.cross(v,trial)
        w/=np.linalg.norm(w)
        rotation=Rotation.from_matrix(np.array([w,np.cross(v,w),v]))
        answer,err=quantum(TSTAR,rotation)
        base=control(v,0.)
        assert err<TOL and np.max(abs(base-answer[0]))<TOL
        alt=control(v)
        for i,s in enumerate(xy@v):
            if abs(abs(s)-1)<TOL:
                assert abs(alt[i//2,i%2,0]-base[i//2,i%2,0])<TOL
        data.append(dict(x=v[0],y=v[1],z=v[2],quantum_plus_A=base[0,0,0],
                     control_plus_A=alt[0,0,0],control_minus_A=alt[0,1,0],
                     control_total1=alt[0,:,0].sum(),control_total2=alt[1,:,0].sum(),
                     amplitude_error=err))
    save("axes-comparison",data)


def samples():
    seed=262200
    rng=np.random.default_rng(seed)
    n=10000
    rows=[]
    results=np.zeros((2,2,2,2))
    for i,sign in enumerate([1,-1]):
        both=control(np.array([0.,0.,float(sign)]))
        for j in range(2):
            hits=rng.multinomial(n,both[j].ravel()).reshape(2,2)
            results[i,j]=hits/n
            rows.append(dict(seed=seed,z=sign,basis=j+1,n=n,
                  plus_A=hits[0,0],plus_B=hits[0,1],minus_A=hits[1,0],minus_B=hits[1,1],
                  right_A=hits[:,0].sum(),left_plus=hits[0].sum()))
    save("axes-counts",rows)
    left=max(abs(results[0,: ,0].sum(1)-results[1,:,0].sum(1)))
    right=max(abs(results[:,0,:,0].sum(1)-results[:,1,:,0].sum(1)))
    observed=results[0,0,0,0]-results[1,0,0,0]
    b=sqrt(log(3200)/(2*n))+.002
    test=dict(max_left=left,max_right=right,marginal_radius=4*b,
              observed=observed,prediction=.25,axial=0.,radius=2*b,
              sufficient=ceil(log(3200)/(2*(.25/4-.002)**2)))
    save("axes-test",[test])
    print(test)


if __name__=="__main__":
    certificate()
    check_grams()
    weight_settings(TSTAR)
    test_cases()
    samples()
