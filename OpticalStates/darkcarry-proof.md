# Sharp delivery and entanglement guarantees without a Gaussian model

[Reader](darkcarry.md) · [Checks](darkcarry-check.md) · [Literature and protocol](darkcarry-protocol.md)

## Setting

A fixed deterministic quantum channel acts on an optical mode restricted to vacuum and one photon. Keep one calibrated outgoing mode with annihilator $a$, putting everything else in the environment. Use a common isometric dilation $|0\rangle\mapsto\psi$, $|1\rangle\mapsto\phi$. No energy conservation or Gaussian law is assumed. Keep only trials drawn from the same channel, with no selection on the outcome. The four probes $(|0\rangle+\alpha|1\rangle)/\sqrt2$, $\alpha=1,-1,i,-i$, have measured complex means $m_\alpha=\langle a\rangle$. Assume finite moments as required for these means. As in [56D](seenblank-proof.md), polarization gives

$$
g=\Re\frac{m_1-m_{-1}-i(m_i-m_{-i})}{2}
=\Re\langle\psi|a|\phi\rangle.
$$

Use a fixed target phase. Measuring only magnitudes cannot certify that phase. In fact the real score uses just one quadrature at each setting.

Let $\langle\psi|a^\dagger a|\psi\rangle\le n<1$ and $\sqrt{2n}\le g\le\sqrt{1+n}$. The upper limit follows by Cauchy on $a^\dagger\psi$. Define

$$
s=\sqrt{1-n},\qquad
t=\frac{s g-\sqrt{2n}\sqrt{1+n-g^2}}{1+n}.
$$

For a lower bound on $g$ in this range use it in the formula. For a larger reported lower bound the data are inconsistent. Below this range we make no positive claim with this certificate.

* The one-photon input delivers exactly one target photon with probability at least $t^2$.
* Sending half of $(|00\rangle+|11\rangle)/\sqrt2$ through the channel gives fidelity (squared convention) at least $(s+t)^2/4$ with the same state on reference and target. Both are sharp jointly.
* The trace distance between the two environment states on the basis inputs is at most $\min(1,\sqrt n+\sqrt{1-t^2})$. For **every** reference and input in the code the trace distance of the joint output from ideal transfer with a fixed environmental state is at most $\min(1,\sqrt{2(2-s-t)})$. We do not claim sharpness of the two finite-error distances.

## Resolve the blank into occupations

Write $\psi=\sum_j |j\rangle e_j$ and $\phi=\sum_j |j\rangle f_j$ in environment vectors. Put $p=1-\|e_0\|^2\le n$, $x=\|f_1\|$ and $\gamma=\Re\langle e_0|f_1\rangle$. Cauchy gives

$$
g\le\gamma+\sqrt{p+n}\sqrt{1-x^2}
 \le\sqrt{1-p}\,x+\sqrt{p+n}\sqrt{1-x^2}.
$$

Indeed the squared norm of the portion of $a^\dagger\psi$ above the first photon is $\sum_{j\ge1}(j+1)\|e_j\|^2\le n+p$. This is where a mean energy bound is needed.

To see the geometry, the vector $(\sqrt{1-p},\sqrt{p+n})$ has radius $R=\sqrt{1+n}$ and angle at most $\beta=\arccos(s/R)$. Its scalar product with $(x,\sqrt{1-x^2})$ is at least $g$. Hence $\arccos x\le\beta+\arccos(g/R)\le\pi/2$, which yields $x\ge t$. This is the **larger angular separation**, hence the smaller permissible projection. At the boundary $g=st+\sqrt{2n}\sqrt{1-t^2}$. It follows that $\gamma\ge st$. The joint Bell test probability is $\|e_0+f_1\|^2/4$, giving the stated bound.

For the environment use $e=e_0/\|e_0\|$. With $p$ held fixed the same angular argument gives $t_p=(\sqrt{1-p}\,g-\sqrt{p+n}\sqrt{1+n-g^2})/(1+n)\ge t$. Repeating the last estimate gives $\gamma\ge\sqrt{1-p}\,t_p$, so $\Re\langle e|f_1\rangle\ge t$. The joint basis outputs have pure-state trace distances at most $\sqrt n,\sqrt{1-t^2}$ from $|0\rangle e,|1\rangle e$. Trace out the target and use the triangle inequality. The squared Hilbert–Schmidt norm of the difference of the actual and ideal isometries is at most $2(2-s-t)$. It dominates the squared operator norm even when extending the input by a reference, giving the uniform guarantee by purification and contractivity. At $n=0,g=1$ the two columns are exactly the ideal ones. The connection between undisturbed transmission and decoupling is standard [prior work](darkcarry-protocol.md).

## Sharpness and failure cases

With two orthogonal environment labels $E,F$ take

$$
\psi=s|0,E\rangle+\sqrt n|1,F\rangle,\qquad
\phi=t|1,E\rangle+\sqrt{1-t^2}|2,F\rangle.
$$

They are orthonormal, achieve the claimed score, and saturate both guarantees. For $n=0$ another example, $|0,E\rangle$ and $|1\rangle(g E+\sqrt{1-g^2}F)$, always delivers one but leaves a distinguishable environmental record of trace distance $\sqrt{1-g^2}$. This is why checking the amount alone misses dephasing.

If one estimates only the nonempty fraction, choose integer $k\ge3$ and

$$
\psi=\sqrt{k/(k+1)}|0,E\rangle+|k,F\rangle/\sqrt{k+1},\qquad \phi=|k+1,F\rangle .
$$

All four means are $\alpha/2$ and $p=1/(k+1)$, while $x=0$. The factor $\sqrt{k+1}$ in $a$ cancels the rare amplitude. A different limitation holds with $\psi=|0,E\rangle$, $\phi=g|1,E\rangle+\sqrt{1-g^2}|k,F\rangle$. Now the delivery probability is $g^2$ but the mean $g^2+k(1-g^2)$ is unbounded as $k$ grows at any fixed $g<1$.
