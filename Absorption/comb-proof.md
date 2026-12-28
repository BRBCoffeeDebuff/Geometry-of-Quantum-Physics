# 30I · How many occupied clock energies buy a fixed advantage?

[Reader example](comb.md) · [Screen and frozen test](comb-protocol.md) · [Exact cancellation](chirp-proof.md)

## Claim

Use the [30H preparation](chirp-proof.md) with clock support within $[0,W]$, $W=3/4$, equal priors, time separation $\tau$, signal energy $(6+y)B$, $B=2\pi\hbar/\tau$ and density $f(y)=\cos^2(\pi y/2)$ on $[-1,1]$. The additional signal phase is $\beta y^2$, with $|\beta|\le D$. The signed score S per launch is the probability C of a correct valid report minus the probability L of a wrong valid report. A valid report absorbs the signal, gives one meter $5B$ and leaves the other unchanged. At total $(6+x)B$ the residual energy is $(1+x)B$. Assume a stationary, phase-blind device with arbitrary conserving interactions, resolved totals in the dynamics, sufficient orthogonal outputs and the usual probability rule.

For any fixed $0<s<H=.110258853821\ldots$ and any fixed $\epsilon>0$, require $S\ge s$ and $L\le\epsilon$ throughout the interval. The minimum number n of distinct initially occupied reference energies grows as $\Theta(D)$ as $D\to\infty$. The same order holds for the corresponding mean requirements under the triangular phase law below. This result counts distinct input energies, not the full Hilbert space of the apparatus. It gives neither the best constant nor the optimal unrestricted score.

## Necessary cost for arbitrary spacings

Let $\beta$ be the sum of two independent uniforms on $[-D/2,D/2]$, independent of the reference and of the time label. Apply the [30H trace norm argument](chirp-proof.md#what-a-finite-experiment-can-reject) with half-width $D/2$ and $d_{ij}=|a_i-a_j|$. For arbitrary populations $p_i$,

$$
\inf_{|\beta|\le D} S(\beta)
\le \mathbb E S \le
\frac{2\pi}{D}\sum_{i<j}\sqrt{p_i p_j}\,
\frac{|\sin(\pi d_{ij})|}{d_{ij}}
\le \frac{\pi^2(n-1)}D .
$$

Indeed $2\sum_{i<j}\sqrt{p_i p_j}=(\sum_i\sqrt{p_i})^2-1\le n-1$. The small spacing in the denominator is canceled by the small phase difference of the time labels. Repeated energies count once, since all degeneracies at one energy enter through a single normalized vector upon purifying the preparation. The bound allows errors, arbitrarily many output modes and any choice of the sites. All auxiliary systems providing time coherence must be counted together. A side channel carrying the phase would break the premise.

## A sufficient construction

Set $h=W/n$ and use coherent equal amplitudes on $a_i=(i+1/2)h$, $0\le i<n$. Their actual span is $W-h$. At each x choose the nearest integer k to $2x/h$. Match i with j when $i+j+1=k$, $i<j$. These pairs are disjoint at a given total. Leave unmatched inputs blank. A pair contributes over a strip of totals. Write

$$
m=x-(a_i+a_j)/2,\quad |m|\le h/4,\quad
r=(a_j-a_i)/2,\quad y_i=m+r,\quad y_j=m-r.
$$

Endpoint ties have measure zero. Both alternatives have **exactly** the required energy since $y_i+a_i=y_j+a_j=x$. Both offsets are within the band. Attenuate the larger amplitude coherently into a separate blank channel, leaving equal magnitudes. This keeps probability density $2f(r+|m|)/n$ per unit x. Store the pair index on accepted outputs at the specified residual energy. At most $\lfloor n/2\rfloor$ such orthogonal directions per label per total are required. Additional blanks and a continuous range of residual energies are assumed.

With a common phase suppressed, the normalized early and late columns at zero dispersion form

$$
X=\frac{1}{\sqrt2}\begin{pmatrix}
1&e^{-2\pi ir}\\
1&e^{2\pi ir}
\end{pmatrix},\qquad
c=\cos(2\pi r),\quad \ell=1-|c|.
$$

Here $0<r<3/8$. Apply the report contraction $V=\sqrt{\ell}X^{-1}$. Its largest singular value is one since $\lambda_{\min}(X^\dagger X)=\ell$. Completing the map with blank directions gives an isometry within this energy, extendible to a unitary with adequate unused inputs. The device uses x and r in a fixed block decomposition. It does not use the unknown coefficient. Dispersion inserts a diagonal matrix with entries $e^{\pm i\theta}$, $\theta=2\beta mr$. Multiplying by V gives, for a normalized surviving pair averaged over the two labels,

$$
L_{\rm pair}=\frac{\sin^2\theta}{1+|c|},\qquad
S_{\rm pair}=\ell\cos(2\theta).
$$

In detail the wrong amplitudes have modulus $\sqrt{\ell}|\sin\theta/\sin(2\pi r)|$. The correct ones have modulus $\sqrt{\ell}|\sin(2\pi r\pm\theta)/\sin(2\pi r)|$. Subtract the squared moduli after averaging. All unmatched weight, attenuation and remaining failure count as blanks.

For $r_d=dh/2$ and $I_r(b)=\int_0^{h/4} f(r+m)\cos(bm)\,dm$ this yields

$$
S_n=4\sum_{d=1}^{n-1}(1-d/n)\ell(r_d) I_{r_d}(4\beta r_d),\qquad
L_n=2\sum_{d=1}^{n-1}(1-d/n)
\frac{I_{r_d}(0)-I_{r_d}(4\beta r_d)}{1+|c(r_d)|}.
$$

Each spacing occurs $n-d$ times. In particular $C_n=S_n+L_n$ and blanks are $1-S_n-2L_n$. The [implementation](comb.py) integrates the cosine product by elementary sinc functions.

## Uniform bound and limiting cases

Let $G_n=S_n(0)$, $z=DW^2/(2n)$. Since $|2\theta|\le z$, for $z\le\sqrt2$,

$$
S_n(\beta)\ge G_n(1-z^2/2),\qquad L_n(\beta)\le z^2/4 .
$$

The latter uses total surviving probability at most one. Compare $G_n$ with the composite trapezoidal rule on the grid $t=d/n$ for

$$
g(t)=W(1-t)f(Wt/2)\ell(Wt/2),\qquad
H=\int_0^1 g(t)\,dt .
$$

Both endpoint values vanish. Averaging m on $[0,h/4]$ lowers f by at most $(\pi/2)h/8$. The sum of the other weights is at most $W/2$. Thus the difference between $G_n$ and this rule is at most $\pi W^2/(32n)$. On each side of the corner $t=2/3$, put $b=\pi W$. Then $|g'|\le W(1+b+b/4)<3$ and $|g''|\le W[2(b+b/4)+b^2+2b^2/4+b^2/8]<12$. On each smooth cell linear interpolation has pointwise error at most $12/(8n^2)$. On the possible single corner cell use the Lipschitz bound $3/n$ over width $1/n$. This gives

$$
|G_n-H|\le 5/n^2+\pi W^2/(32n).
$$

For a check on the constant, put $F_0(r)=r-r^2/W$ and

$$
F_k(r)=(1-2r/W)\frac{\sin(k\pi r)}{k\pi}
-\frac{2\cos(k\pi r)}{W(k\pi)^2},\qquad
P_\pm=F_0+F_1\pm[F_2+(F_1+F_3)/2].
$$

Integrating $2(1-2r/W)f(r)\ell(r)$ gives
$H=[P_-]_0^{1/4}+[P_+]_{1/4}^{3/8}\in(.11025,.11026)$.
For instance bound the eighth-turn and sixteenth-turn sines and cosines by half-angle square roots with outward rounding at $10^{-9}$ and use $3.1415926535<\pi<3.1415926536$. The [separate quadrature](chirp.py) gives .11025885382114.

Choose n a sufficiently large constant times D. The two inequalities give the desired fixed advantage and fixed positive error allowance for all sufficiently large D. With n fixed and $|\beta|\to\infty$, each oscillatory integral goes to zero, so $S_n\to0$ and $L_n$ tends to a positive constant for $n\ge2$. Taking $n\to\infty$ first gives H and zero for any fixed coefficient. The limits disagree. No finite comb recovers the [30H exact interval guarantee](chirp-proof.md). Setting $D=0$ removes the nuisance and does not make this particular reader optimal.

## Independent checks and failed variants

[Direct propagation](comb.py) uses the arriving complex columns, an attenuation rotation, singular value decomposition of the nominal pair and a norm-preserving map to reports and failures. It checks conservation at both incident frequencies and the accepted outputs. Identical energy translations at the same spacing are counted by multiplicity. The main run includes all [54 settings](comb-data.csv) with the frozen holdouts marked. Unsplit 64-node Gauss quadrature first gave a probability discrepancy of about $9.6\times10^{-7}$ for two sites at 256. The minimum of the two amplitudes has a cusp at zero. Splitting there, 32 to 64 nodes **per half** change probabilities by under $4\times10^{-16}$. The analytic expressions agree to within $3\times10^{-16}$. The isometry and energy residuals stay below $2\times10^{-15}$. These are numerical checks, separate from the uniform proof.

[Controls](comb-control.csv) swap the labels, dephase the reference, or freeze the pairing at $i+j=n-1$ for every $|x-W/2|\le1/4$ and reject outside. Freezing leaves the energy balance exact but retains mismatched offsets. Its score at 1,024 sites and 256 is .0000220. The matched reader with just eight sites also fails there, with more wrong reports than correct. [Limit data](comb-limits.csv) separate site refinement from increased phase. The high-frequency entries use the exact integral expression.

## The one planned test

At $D=256$ any three initial energies give mean score at most $2\pi^2/256=.07710628438\ldots$ under the randomization (rounded up to .07710629). For the proposed 1,024 sites $z=.0703125$ and $G_n\ge .11025-5/n^2-\pi W^2/(32n)$. The uniform score exceeds .1099189, and the wrong fraction is below .001236. The actual score at a single endpoint can exceed the conservative bound.

For N independent launches scored in $[-1,1]$, apply Hoeffding with $p=2\pi^2/256+.003$, $q=(.11025-5/n^2-\pi W^2/(32n))(1-z^2/2)-.003$. The adverse bias must include phase-law leakage, loss, gain calibration, timing, state and reporting errors. At $N=65536$ and $k=6200$ the size is bounded by $\exp(-(k-Np)^2/(2N))$ and the miss probability by $\exp(-(Nq-k+1)^2/(2N))$, using the integer score. [Power table](comb-cost.csv) includes illustrative two-endpoint draws with these means, seed 3000901. The proof supplies the guarantee. Only this rejection rule was predeclared. Other sizes, controls and limiting cases are diagnostics.
