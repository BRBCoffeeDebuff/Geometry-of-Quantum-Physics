"""Complement controls for each tag. Matrix propagation and adversarial probability tables."""
from common import save, figure, finish, np, blue, green, orange, gray

name = "unusedpair"
rng = np.random.default_rng(88305)
H = np.array([[1., 1.], [1., -1.]])/np.sqrt(2)
F = np.exp(2j*np.pi*np.outer(np.arange(3),np.arange(3))/3)/np.sqrt(3)
eye = np.eye(3, dtype=complex)


def plate(z):
    return np.diag(np.exp(1j*np.asarray(z)))


def route(a):
    p = np.array([0., np.pi/2]) - np.angle(a)
    return p, -np.angle(H@plate(p)@a)


def table(v, change, history=1):
    x = abs(v)**2
    bias = np.zeros(3)
    if change == "phases only":
        bias[:2] = history*x[0]*x[1]*np.array([1, -1])
    if change == "real mixers only":
        bias = np.imag(v.conj()**2*np.dot(v, v))
    g = (x+bias)/3
    assert abs(g.sum()-1/3) < 1e-12 and min(g) > -1e-12 and max(g) < 1/3+1e-12
    return g


def scatter(x, j, G):
    y = x.copy()
    k = np.arange(3) != j
    y[k] = G @ x[k]
    return y


def unit(n):
    u = rng.normal(size=n)+1j*rng.normal(size=n)
    return u/np.linalg.norm(u)


rows = []
for f, U in enumerate([eye,F]):
    for j in range(3):
        k = np.arange(3) != j
        err = []
        for t in np.r_[0, 1, 1e-25, 1-1e-15, .7, rng.random(1024)]:
            u, v = np.sqrt(t)*eye[j], np.sqrt(t)*eye[j]
            u[k], v[k] = np.sqrt(1-t)*unit(2), np.sqrt(1-t)*unit(2)
            p, r = route(u[k])
            q, s = route(v[k])
            # Mix in signal order and read the resulting analyzer by taking the adjoint.
            program = plate(-p)@H@plate(s-r)@H@plate(q)
            A = eye.copy()
            A[np.ix_(k,k)] = program
            b = U@u*np.exp(2j*np.pi*rng.random())
            out = (U@A@U.conj().T).conj().T@b
            direct = U@v
            z = v-u
            B = eye.copy()
            if np.linalg.norm(z) > 0:
                h = z/np.linalg.norm(z)
                ratio = np.vdot(h,v)/np.vdot(h,u)
                B += (ratio-1)*np.outer(h,h.conj())
            a = rng.random()*2*np.pi
            O = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
            C = scatter(u,j,plate(rng.random(2)*2*np.pi))
            D = scatter(u,j,O)
            err.append([np.linalg.norm(np.outer(out,out.conj())-np.outer(direct,direct.conj())),
                        np.linalg.norm(B@u-v), np.linalg.norm(B.conj().T@B-eye),
                        abs(table(C,'phases only')[j]-table(u,'phases only')[j]),
                        abs(table(D,'real mixers only')[j]-table(u,'real mixers only')[j])])
        assert np.max(err) < 1e-10
        rows.append(dict(frame="IF"[f],tag=j,tests=len(err),**dict(zip(
            ["ray_error","one_delay_error","unitary_error","phase_only_change","real_only_change"],
            np.max(err,axis=0)))))
save(name+"-data",rows)

u = np.array([1,1,0],dtype=complex)/np.sqrt(2)
v = scatter(u,0,H)
w = scatter(u,0,plate([np.pi/4,0]))
trials = []
for label,a,b,history in [('phases only',u,v,1),('real mixers only',u,w,1),
                          ('identity with leaked control',u,u,-1)]:
    kind = 'phases only' if history < 0 else label
    g, g2 = table(a,kind)[0], table(b,kind,history)[0]
    trials.append(dict(control=label,initial=g,final=g2,absolute_change=abs(g2-g),
                       change_efficiency_60pct=.6*abs(g2-g)))
save(name+'-trials',trials)
assert np.allclose([t["absolute_change"] for t in trials], [1/24,1/12,1/6],rtol=0,atol=1e-12)
fig,(ax,bx) = figure(name,'Same tagged amplitude, different responses if one control is missing',(10.4,3.85))
data = []
for t in np.linspace(0,1,241):
    x = np.array([1,np.cos(np.pi*t/2),np.sin(np.pi*t/2)])/np.sqrt(2)
    y = np.array([1,np.exp(2j*np.pi*t),0])/np.sqrt(2)
    data.append(dict(fraction=t,redistribute=table(x,"phases only")[0],
                     rephase=table(y,"real mixers only")[0],squared=table(x,"ideal")[0]))
save(name+'-settings',data)
for panel, key, color, label, target, direction in [
        (ax,"redistribute",blue,"Passes all phase tests",.5,"Mixing angle (degrees)"),
        (bx,"rephase",orange,"Passes all real mixing tests",.125,"Delay on the second path (degrees)")]:
    factor = 90 if panel == ax else 360
    panel.plot([r["fraction"]*factor for r in data],[r[key] for r in data],color=color,lw=2,label=label)
    panel.axhline(1/6,ls="--",color=gray,label="Squared projection")
    panel.scatter([0,target*factor],[data[0][key], data[round(240*target)][key]],color=color, zorder=5)
    panel.set(xlabel=direction,ylim=(.065,.303),xticks=np.linspace(0,factor,5))
    panel.legend(loc="upper center",fontsize=9,ncol=2)
ax.set_ylabel("Joint chance of tag 0 and yes")
finish(fig,name)
