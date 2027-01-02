# The first Fourier harmonic of a rotating half-plane

[Reader](onesignmode.md) · [Checks](onesignmode-check.md) · [Literature and protocol](onesignmode-protocol.md)

## Statement

Use a fixed quantum channel from a two-dimensional input to one observed oscillator with arbitrary environment. Write the images of the two input basis vectors in a common isometric dilation as $\psi=\sum_j|j\rangle e_j$ and $\phi=\sum_j|j\rangle f_j$. Each is normalized. For a uniform angle $\theta$ send $(|0\rangle+e^{i\theta}|1\rangle)/\sqrt2$ and record $Y=\pm1$ by measuring

$$
S_\theta=e^{i\theta N}\operatorname{sgn}(Q)e^{-i\theta N}.
$$

Here $N$ is the oscillator number operator, $Q=(a+a^\dagger)/\sqrt2$ and the rotated quadrature is $Q\cos\theta+P\sin\theta$. The angle controls the input and trusted readout only. Let $w=\sqrt{2/\pi}$, $r=\sqrt3/2$, $g=EY/w=(2p_+-1)/w$. Then $g\le1$. For $r\le g\le1$,

$$
\Pr(0\mid 0),\,\Pr(1\mid 1)\ \ge\ \frac{g^2-r^2}{1-r^2},\qquad
 F_{\rm Bell}\ \ge\ \frac{g-r}{1-r}.
$$

$F_{\rm Bell}$ is the squared overlap with the same Bell pair after sending one half through the channel. Each lower bound is optimal on its own. Below $r$ use zero as a lower bound. The result imposes **no energy or dimension cutoff** on the output.

## Filter the phase

The part of the mean from each input basis vector averages to zero because $S_{\theta+\pi}=-S_\theta$. The cross term contains $e^{i\theta}\langle\psi|S_\theta|\phi\rangle$. Averaging keeps only

$$
g=\sum_{j\ge0} r_j\,\Re\langle e_j,f_{j+1}\rangle,\qquad
w r_j=\langle j|\operatorname{sgn} Q|j+1\rangle .
$$

The angular calculation on finite number vectors extends by norm density since the operators have norm one. The final series is absolutely convergent by Cauchy. Equivalently choose an input phase $\alpha$ independently from $0,\pi/2,\pi,3\pi/2$ and keep a uniform analyzer angle $\theta$. Replace $Y$ by $2\cos(\alpha-\theta)Y$. Averaging over $\alpha$ kills the constant part and gives the same cross term. This version scores each trial in $[-2,2]$.

## Which pair is strongest?

For real normalized Hermite functions $h_j$ with positive leading polynomial coefficient, the oscillator equation and integration by parts on the positive half-line give

$$
w r_j=2\int_0^\infty h_j h_{j+1}\,dx
=h_j(0)h'_{j+1}(0)-h'_j(0)h_{j+1}(0).
$$

Use $h_{2k}(0)=(-1)^k\pi^{-1/4}\sqrt{c_k}$, $c_k={2k\choose k}/4^k$, $h_{2k+1}(0)=0$ and $h'_j(0)=\sqrt{2j}\,h_{j-1}(0)$. Thus

$$
r_{2k}=\sqrt{2k+1}\,c_k,\qquad r_{2k+1}=\frac{2k+1}{\sqrt{2k+2}}c_k.
$$

The even subsequence starts at one and decreases strictly because the squared successive ratio is $(2k+1)(2k+3)/(2k+2)^2$. Each odd term is smaller than the preceding even one and $r_1=1/\sqrt2<r_2$. Thus the entire remainder has maximum $r_2=r<1$. The leading qubit value is [standard](onesignmode-protocol.md).

## Cauchy bounds with equality examples

Write $x=\|e_0\|$, $y=\|f_1\|$ and $\gamma=\Re\langle e_0,f_1\rangle$. Then

$$
g\le\gamma+r\sqrt{(1-x^2)(1-y^2)}
\le xy+r\sqrt{(1-x^2)(1-y^2)}\le\sqrt{r^2+(1-r^2)y^2}.
$$

The symmetric estimate gives the other basis fidelity. Also $F_{\rm Bell}=(x^2+y^2+2\gamma)/4$. Bounding the geometric mean by the arithmetic mean yields

$$
g\le\gamma+r(1-(x^2+y^2)/2)\le r+(1-r)F_{\rm Bell}.
$$

The slack of the last inequality is $(1+r)\|e_0-f_1\|^2/4$. For orthogonal memory labels $E,F$ use

$$
\psi=x|0,E\rangle+\sqrt{1-x^2}|2,F\rangle,\quad
\phi=y|1,E\rangle+\sqrt{1-y^2}|3,F\rangle .
$$

For the delivery bound take $y^2=(g^2-r^2)/(1-r^2)$ and $x=y/g$. Swap $x,y$ for the vacuum bound. For the Bell bound use $x=y$ with $x^2=(g-r)/(1-r)$. Thus $g=1$ forces $\psi=|0,E\rangle$ and $\phi=|1,E\rangle$ with the same environment. The conclusion is about transfer at the end of the channel. It puts no location on the message at intermediate times. A rare arbitrarily bright tail can still carry large **mean energy** at any score just below one.

## Aliasing control

For even $M\ge4$ and $\theta=2\pi j/M$ let $c=\langle0|\operatorname{sgn}Q|M+1\rangle/w$, which is nonzero by the same boundary integral with an extra denominator $M+1$. With $\psi=|0\rangle$ use

$$
\phi=\frac{1-c^2}{1+c^2}|1\rangle+\frac{2c}{1+c^2}|M+1\rangle.
$$

Every grid point gives normalized cross term $(1-c^2+2c^2)/(1+c^2)=1$, while continuous sampling removes the second component. For $M=4$, $c^2=3/40$. The probability of one is $(37/43)^2$. This defeats applying the continuous result unchanged to a discrete grid.
