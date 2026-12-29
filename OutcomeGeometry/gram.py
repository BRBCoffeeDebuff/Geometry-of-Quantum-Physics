"""A finite log of matched tests, their centroid identity and a non-Euclidean rival."""
from math import ceil,log,sqrt,pi
import numpy as np
from common import save
from reverse import optical,basis,sign
from scramble import weights

V = basis(3,3)
L = len(V)
U = np.eye(3)+(1j-1)*np.ones((3,3))/3
H = np.array(list(map(sign,V)))
T = optical(U,3)
STEP = 2*np.outer(H,H)/81
A = (3+sqrt(3))/6


def matrix(p,m,offset,change):
    wave = np.zeros((m,3),complex)
    wave[:,0] = sqrt(p)
    wave[:,1] = sqrt(1-p)*np.exp(1j*(offset+2*pi*np.arange(m)/m))
    # A unit is split into the single-mode wave above, followed by either analyzer.
    w = weights(V,np.array([p,1-p,0.]))
    b = weights(V,abs(wave@U.T)**2)
    a = np.tile(w,(m,1))
    g = abs(wave@wave.conj().T)**6
    B = T+change*STEP
    P = np.block([[np.eye(L),B.T,a.T],[B,np.eye(L),b.T],[a,b,g]])
    z = np.r_[w,np.zeros(L),-np.ones(m)/m]
    t = np.r_[np.zeros(L),H,np.zeros(m)]
    # Separate construction via normalized creations including the preparation mixer.
    if m<=8:
        states = []
        for u in wave:
            R = np.array([[u[0],-u[1].conjugate(),0],[u[1],u[0],0],[0,0,1]])
            k = V.index((3,0,0))
            states.append(R)
            assert np.max(abs(optical(R,3)[:,k]-w))<1e-9
            assert np.max(abs(optical(U@R,3)[:,k]-b[len(states)-1]))<1e-9
        for i,R in enumerate(states):
            for j,S in enumerate(states):
                assert abs(optical(S.conj().T@R,3)[k,k]-g[i,j])<1e-9
    return P,z,t


def study(case,p,m,shift,rival):
    P,z,t = matrix(p,m,shift,rival)
    n = len(P)
    C = np.eye(n)-np.ones((n,n))/n
    Q = C@P@C
    lo = np.linalg.eigvalsh(Q)[0]
    raw = np.linalg.eigvalsh(P)[0]
    d = np.sqrt(np.maximum(0.,1-P))
    np.fill_diagonal(d,0)
    i,j,k = np.indices((n,n,n))
    tri = (d[i,j]+d[j,k]-d[i,k])[(i!=j)&(i!=k)&(j!=k)]
    energy = z@P@z
    delta = z@P@t
    w = z-delta*t/(t@P@t)
    bound = w@P@w
    assert np.max(abs(P-P.T))<1e-9 and max(abs(np.diag(P)-1))<1e-9
    assert min(P.ravel())>-1e-9 and P.max()<1+1e-9
    assert abs(bound-(energy-delta**2/6))<1e-9
    if not rival:
        assert raw>-1e-9 and lo>-1e-9 and bound>-1e-9
    if m>=4:
        assert abs(energy)<1e-9
        assert abs(delta-rival*4/9*p*(1-p)*(2*p-1))<1e-9
    if case=="chosen" and rival:
        B = w[w>0].sum()
        pos = np.maximum(w,0)/B
        neg = np.maximum(-w,0)/B
        score = (pos@P@pos+neg@P@neg-pos@P@neg-neg@P@pos)/4
        assert abs(score-bound/(4*B*B))<1e-9 and score<0
        bias = -score/10
        samples = ceil(2*log(100)/(.4*score)**2)
        save("gram-test",[dict(delta=delta,coefficient=-delta/6,mass=B,
                               quadratic=bound,expected=score,threshold=score/2,
                               bias=bias,risk=.01,n=samples)])
        tags = ["in"+"".join(map(str,x)) for x in V]+["out"+"".join(map(str,x)) for x in V]+[
                "phase"+str(i) for i in range(m)]
        save("gram-weights",[dict(setting=tag,plus=pos[i],minus=neg[i])
                             for i,tag in enumerate(tags)])
        P0,_,_ = matrix(p,m,shift,0)
        save("gram-pairs",[dict(prepared=a,matched=b,ordinary=P0[i,j],rival=P[i,j])
                           for i,a in enumerate(tags) for j,b in enumerate(tags)])
        save("gram-line",[dict(coefficient=s,ordinary=(z-s*t)@P0@(z-s*t),
                               rival=(z-s*t)@P@(z-s*t)) for s in np.linspace(-.003,.017,101)])
    return dict(case=case,phases=m,offset=shift,rival=rival,states=n,
                centroid=energy,delta=delta,best_quadratic=bound,
                smallest_eigenvalue=raw,smallest_centered=lo,
                triangle_min=tri.min(),failed_triangles=int((tri < -1e-9).sum()))


def main():
    cases = [("chosen",A,4,0),("rotated",A,4,.37),("equal",.5,4,0),
             ("three",A,3,0),("offset",A,3,.37),("two",A,2,0),("dense",A,32,0)]
    save("gram-data",[study(*args,f) for args in cases for f in [0,1]])


if __name__=="__main__":
    main()
