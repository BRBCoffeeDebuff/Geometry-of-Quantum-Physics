# A sharp test using two random groups

[Reader](twogroups.md) · [Checks](twogroups-check.md) · [Literature and protocol](twogroups-protocol.md)

## Access model

Take $m\ge2$ phase settings $x$ in the product of $m$ circles or $m$ copies of the $d$th roots of unity, using additive angles. Write $f(x)$ for a unit vector in a common Hilbert space, measurable on the torus. Fix the input and include all coherent spectators. We assume the same controlled preparation in every branch including phase relative to the reference. No factorization into arm operators or time composition. Work in normalized Haar measure, uniform on the finite grid.

Choose $x$ uniformly, independently assign each arm to $S$ or its complement with fair coins, and take independent uniform angles $a,b$. Allow empty groups. Let $h$ be $a$ on $S$ and $b$ elsewhere, $u=e^{ia}$, $v=e^{ib}$. Measure a single interference port with probability

$$
Z=E\left\|\frac{f(x+2h)-(u+v)f(x+h)+uv f(x)}{4}\right\|^2 .
$$

Use four equal coherent histories, the middle preparation twice with different phases. On separate launches, for a fresh uniform $x$, prepare $2^{-m/2}\sum_c |c\rangle f(x+\pi c)$ for binary strings $c$, where the half-turn exists. Read the controls in the Hadamard basis. Let $q$ denote the probability of other than one minus.

## The bound

Expand $f(x)=\sum_k f_k e^{ik\cdot x}$ in mean square, with $k$ integral on the torus or modulo $d$ on the grid. Parseval gives $\sum_k\|f_k\|^2=1$. For $d\ge3$ or the torus,

$$
B=\min_{v_1,\ldots,v_m} E_x\left\|f(x)-\sum_j e^{ix_j}v_j\right\|^2
=\sum_{k\notin\{e_j\}}\|f_k\|^2\le16Z .
$$

The minimizing coefficients are $v_j=f_{e_j}$. In the half-turn experiment a mode $k$ contributes its parity vector $k\bmod2$ to the Hadamard output. Averaging over $x$ removes all cross terms between distinct frequencies, so $q$ is precisely the weight with parity of Hamming weight different from one. Thus $q\le B\le16Z$.

At $Z=0$ the representation holds almost everywhere, everywhere on a grid or for continuous $f$. Since $\|f(x)\|=1$, the coefficients at nonzero differences $e_i-e_j$ of its squared norm vanish. Those differences are distinct for $d\ge3$, so the $v_j$ are pairwise orthogonal, with total squared norm one. The minus probabilities are $\|v_j\|^2$. The finite-error statement concerns a mean square approximation, without demanding exact orthogonality of the fitted vectors. Even exact reconstruction on a finite dial leaves all off-grid behavior open.

## Two elementary steps

For one frequency let $A=\sum_{j\in S}k_j$, $C=\sum_{j\notin S}k_j$. Translation multiplies it by $r=u^A v^C$. The polynomial $(r-u)(r-v)$ vanishes on a good pair $(A,C)=(1,0)$ or $(0,1)$. On any other pair its mean squared modulus divided by 16 is

$$
\tfrac14 E[(1-\cos((A-1)a+Cb))(1-\cos(Aa+(C-1)b))]
=\tfrac14+\tfrac18\,{\bf1}_{2A=2C=1}.
$$

The indicator uses equality in the frequency group. Indeed neither cosine is constant and their arguments have different coefficient vectors. Only opposite vectors can supply a constant in the product. This includes the possible odd-grid exception. Orthogonality in $x$ again gives a weighted sum of these probabilities.

If total order differs from one, no partition is good. Otherwise a wrong frequency has at least two nonzero entries $p,r'$. Condition on all other coin flips. The four subset sums are $s,s+p,s+r',s+p+r'$. If all four are in $\{0,1\}$ then from $s=0$ one needs both increments $+1$, and from $s=1$ both $-1$. In each case the last value is impossible outside the binary group. Thus at least one in four assignments is bad, proving $Z\ge B/16$.

For $m\ge3$ take $k=(1,1,-1,0,\ldots)$. Only separating the negative entry from both positives fails, with probability $1/4$. On every even dial of size at least four and on the circle, $Z=1/16$, $B=q=1$. Orthogonally mixing this wave with an ideal term attains the slope at every smaller error. On the binary dial the same mode gives $Z=0,q=1$.

## Why the starting point matters

On three arms take scalar $f(x)=e^{ix_1}$ and reverse its sign at just $x=0$ on an even grid. The eight half-turn histories contain the defect for $8/d^3$ starting settings. The one sign reversal changes the expected Hadamard amplitude to $3/4$ and gives magnitudes $1/4$ on the other seven outputs. Five are invalid counts, so the error conditional on encountering the defect is $5/16$. The mean is $5/(2d^3)$. The port rate tends to zero too since only three translated settings can meet the defect. This rules out an analogous dimension-free fixed-start inference.

There is no converse from counts alone. In $f=(e^{ix_1}\cos t,e^{ix_2}\sin t)$ with $t=\lambda\sin(x_2-x_3)$, half-turns on the second and third coordinates flip the sign of $t$. The two components therefore transform as the first and third signs. One minus is certain even when the harmonic content lies largely outside the desired space.
