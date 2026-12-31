# 41T · Exact classification through three Laguerre modes

[Picture](twinpower.md) · [Screen](twinpower-protocol.md) · [Checks](twinpower-check.md)

## Assumptions

Use the positive-frequency [density wave correspondence](lastterm-proof.md) at width $\tau>0$. Write $x=2\tau k$ and normalize in $dx$. Restore the physical amplitude with $g(k)=\sqrt{2\tau}\,f(2\tau k)e^{it_0k}$. A common phase is immaterial. A common translation multiplies the particle and vacancy orbitals by separate phases and preserves the singular values. For the measurement of a particular mode, take its temporal reference at $t_0$.

Let $f(x)=\sqrt{x} e^{-x/2}P(x)/\sqrt N$ for $x>0$ and zero elsewhere, with a monic polynomial $P$ of degree at most two and $N=\int_0^\infty x e^{-x}|P(x)|^2dx$. This is precisely the first three Laguerre modes up to phase. Use the free initial preparation and the full finite-sector, number-preserving, at most two-body control budget of [41Q](oneangle-proof.md). The minimum dimensionless cost is the arccosine of the largest singular amplitude of the normalized kernel.

## What the spectrum leaves open

The exponential slope determines $\tau$ in the ideal full spectrum. After removing it and the known $x$ factor the degree and leading coefficient determine the degree of $P$ and $N$. On a real interval the intensity determines the polynomial $P(z)\overline{P(\bar z)}$. Its nonreal zeros occur in conjugate pairs. A real zero has even multiplicity in this product. Splitting the nonreal pairs between the factors is the only ambiguity for monic $P$. This is the familiar [zero reflection](twinpower-protocol.md) in a finite setting.

Degree zero is unique. Degree one has at most conjugation, which preserves all singular values. At degree two, up to conjugation and permuting the roots, compare $P=(x-u)(x-v)$ and $\widetilde P=(x-u)(x-\bar v)$. Their intensities agree exactly, including all moments of frequency. There are at most two distinct choices modulo conjugation even for repeated roots.

## The exact obstruction

Write $s=u+v$ and $z=uv$. Expand the polynomial in the generalized Laguerre basis $1,2-x,3-3x+x^2/2$. By the [addition formula](lastterm-proof.md) the **unnormalized** orbital matrix and its squared norm are

$$
 H=\begin{pmatrix}a&b&2\\ b&2&0\\2&0&0\end{pmatrix},\qquad
 a=6-2s+z,\quad b=s-6,\quad
 N=|a|^2+2|b|^2+12 .
$$

Let $\lambda$ be the largest eigenvalue of $HH^\dagger$. The cost is $\arccos\sqrt{\lambda/N}$. The characteristic polynomial is

$$
 t^3-Nt^2+Et-64,\qquad
 E=|2a-b^2|^2+8|b|^2+48 .
$$

Indeed $E$ sums the squared moduli of the two-row minors and $\det H=-8$. Only $E$ can change under a reflection. Since $2a-b^2=8-(u-4)^2-(v-4)^2$, direct subtraction gives

$$
 E-\widetilde E=16\,\mathrm{Im}(u)\mathrm{Im}(v)
 \big[(\mathrm{Re}(u)-4)(\mathrm{Re}(v)-4)+2\big].
$$

If this vanishes the two singular spectra agree. Otherwise the two cubics cannot share any root, since their difference is a nonzero multiple of $t$ and the constant term is nonzero. The larger $E$ gives the **larger cost**. At its largest root the other cubic is negative and must cross zero again at a larger argument. No simple-eigenvalue assumption is needed.

For $u=v=2+i$ we get $N=29$, $E=180$ and $\widetilde E=84$. The largest squared singular amplitudes are about .69930 and .89123. The two polynomials differ by the phase factor $(x-2-i)/(x-2+i)$ on the real axis. For $u=3+i,v=6+i$ the bracket vanishes, giving a genuine phase change at equal cost .15504. Thus neither universal phase independence nor strict sensitivity to every nonlinear phase is correct.

## A single added mode measurement suffices for this cost

The normalized second mode is $\phi_2(x)=\sqrt{x/2} e^{-x/2}(2-x)$. Its probability $p_2=|\langle\phi_2,f\rangle|^2=2|b|^2/N$ changes by

$$
 p_2-\widetilde p_2=8\,\mathrm{Im}(u)\mathrm{Im}(v)/N.
$$

Whenever two possible costs differ, the right side is nonzero. Therefore the spectrum and this one extra real probability select a unique cost, though they can still leave conjugation undetermined. For the main example the first mode also separates the two, with probabilities $1/29$ and $9/29$. With an independent clock displacement these projections change. The result presumes a pure wave in the stated family. Neither an arbitrary mixture nor an unknown response function is covered.

The mean energy, full energy distribution, and any fixed weighted spectral norm agree for these two waves. Comparing a boundary history only to zero cannot encode the required interaction if that comparison uses just such a norm. Comparisons with other histories can contain additional phase information.
