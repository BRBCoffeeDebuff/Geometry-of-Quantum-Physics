"""Independent signed-port cross-check. Needs NumPy and SciPy from pinned.txt."""
from boundary import F, compute, cover, tail
import csv
import numpy as np
from scipy.integrate import solve_ivp

def spinor(R,k,n,sign=1):
    # Top eigenstate of the complete 2 x 2 Hamiltonian at R. Reverse only
    # the off-diagonal terms in the sign control, including the initial basis.
    def H(y):
        return np.array([[y**n,-sign*k*.5],[-sign*k*.5,0.]])
    state=np.linalg.eigh(H(R))[1][:,-1].astype(complex)
    sol=solve_ivp(lambda y,v: -1j*H(y)@v,(R,0),state,method='DOP853',
                  rtol=2e-12,atol=1e-14,t_eval=[0])
    assert sol.success
    B,D=sol.y[:,-1]
    assert abs(abs(B)**2+abs(D)**2-1)<1e-7
    return (abs(B-D)**2-abs(B+D)**2)/2

with open('root-checks.csv','w') as f:
    writer=csv.writer(f,lineterminator='\n')
    writer.writerow('n k R R2 finite_target complex_error reverse cutoff_change cutoff_allowance'.split())
    for n,R,R2 in [(4,4,5),(2,10,12)]:
        for x in ['.45','1.12','2.32','4.75']:
            k=F(x)
            a,e=compute(n,R,k)
            b,g=compute(n,R2,k)
            allowance=tail(n,R,k)+tail(n,R2,k)+e+g
            assert abs(a-b)<allowance
            c=spinor(R,float(k),n)
            wrong=spinor(R,float(k),n,-1)
            assert abs(float(a)-c)<float(e)+1e-7
            assert abs(wrong+c)<1e-7 and abs(wrong-c)>.1
            writer.writerow([n,float(k),R,R2,float(a),abs(float(a)-c),wrong,float(abs(a-b)),float(allowance)])
        # independent check using larger cutoffs and the same brackets
        print(cover(n,R2,F('1.3715' if n==4 else '.83335'))[0])
