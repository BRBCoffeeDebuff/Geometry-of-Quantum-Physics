"""Known control. Run with Python 3 and NumPy, redirect stdout to qubit.json."""
import json
import numpy as np

I = np.eye(2)
pauli = np.array([[[0,1],[1,0]], [[0,-1j],[1j,0]], [[1,0],[0,-1]]])
def sigma(v):
    return np.tensordot(v, pauli, axes=1)

def matrix(r, n, a, t):
    # Unitary computed by spectral decomposition of H, hbar=1.
    e, v = np.linalg.eigh(sigma(a)/2)
    u = (v * np.exp(-1j*t*e)) @ v.conj().T
    rho = (I + sigma(r))/2
    p = np.trace((I + sigma(n))/2 @ u @ rho @ u.conj().T)
    assert abs(p.imag) < 1e-12
    return float(p.real)

def sphere(r, n, a, t):
    c, s = np.cos(t), np.sin(t)
    y = c*r + s*np.cross(a,r) + (1-c)*(a@r)*a
    return float((1+n@y)/2)

def main():
    seed = 73219
    rng = np.random.default_rng(seed)
    cases = 4096
    worst = 0.
    for _ in range(cases):
        rows = rng.normal(size=(3,3))
        r, n, a = rows / np.linalg.norm(rows, axis=1, keepdims=True)
        t = rng.uniform(-2*np.pi, 2*np.pi)
        p, q = matrix(r,n,a,t), sphere(r,n,a,t)
        assert -1e-12 <= p <= 1+1e-12 and -1e-12 <= q <= 1+1e-12
        worst = max(worst, abs(p-q))
    assert worst < 1e-12
    x,y,z = np.eye(3)
    controls = []
    for r,n,a,t,target in [(x,x,z,0,1), (x,x,z,np.pi,0),
                           (z,x,z,1,0.5), (x,y,z,np.pi/2,1)]:
        p,q = matrix(r,n,a,t), sphere(r,n,a,t)
        assert max(abs(p-target), abs(q-target)) < 1e-12
        controls.append([p,q,target])
    reversed_p = sphere(x,y,z,-np.pi/2)
    assert abs(reversed_p) < 1e-12
    print(json.dumps(dict(seed=seed, cases=cases, numpy=np.__version__,
        max_absolute_difference=worst, matrix_sphere_target=controls,
        reversed_rotation_probability=reversed_p), indent=2))

if __name__ == "__main__":
    main()
