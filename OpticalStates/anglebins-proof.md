# The optimum after phase binning and a strict improvement before recording

[Reader](anglebins.md) · [Checks](anglebins-check.md) · [Literature and protocol](anglebins-protocol.md)

Fix $k\ge m\ge2$. Start with the [51U](clockbits-proof.md) periodic orbit. In the **restricted** class the intermediate result is one angle $\phi$ with conditional density $p(\theta-\phi)$ relative to uniform angle, with no side labels. Process this angle by any channel into $k$ symbols. After disclosure choose one of the $m$ candidates. In the direct class use any $k$-outcome POVM. These are nested classes. The angle-only restriction includes a calibrated phase readout with shift symmetry, and does not cover a noiseless classical variable equal to the true input.

## Best possible bins

The input is uniform. Let $b_j(\phi)\in[0,1]$ be the conditional probability of reporting symbol $j$. Its correct set $S_j$ of true angles has measure $1/m$. The success contribution is
$$
\iint b_j(\phi)\,1_{S_j}(\theta)\,p(\theta-\phi)\,d\mu(\theta)d\mu(\phi).
$$
Apply [Christ and Iliopoulou, Thm 1.5](anglebins-protocol.md) to each upper level set of $p$. This bounds the expression by the one with $b_j$ replaced by an arc of the same mass, $S_j$ by a centered correct arc and $p$ by $p^*$, all centered together. The single-symbol bound as a function of bin mass is concave since its integrand after convolution with the correct arc is symmetric decreasing. The latter follows by decomposing $p^*$ into centered arcs and intersecting them with a translated arc. Jensen gives equal bin masses. All bounds are attained together for the sorted profile by tiling the dial with equal arcs, centering each correct arc on the corresponding bin. These correct arcs are admissible selectors of the rotating lists. The [51P rearrangement and outer synthesis](clockarc-proof.md) makes $p^*$ at no greater mean.

Put $\alpha=\pi/m,\ \beta=\pi/k$. The remaining cost at displacement $u$ equals
$$
W_b(u)=\min\left(1,\max\left(0,\frac{|u|-\alpha+\beta}{2\beta}\right)\right),\qquad |u|\le\pi.
$$
This is the wrong fraction when the estimated phase lies uniformly within a bin. Its Toeplitz entries are
$$
(T_b)_{ij}=\delta_{ij}-\frac1m\mathrm{sinc}((i-j)/m)\mathrm{sinc}((i-j)/k).
$$
The minimum binned error at mean at most $B$ equals
$$
\sup_{t>0}\frac{\lambda_b(t)-B}{t},\qquad \lambda_b(t)=\min\operatorname{spec}(N+tT_b).
$$
The proof in 51P applies verbatim to the spectral step. The shift interlacing remains exact and the adjacent entry is nonzero. An arbitrarily narrow phase density drives error towards zero. A bounded-mean sequence doing so would have a norm-convergent subsequence with zero on an open wrong arc, impossible for a nonzero Hardy wave. Thus the ground vectors cover all positive finite means.

For $k>m$ the exact asymptotic exponent in this restricted class is $2\pi\tan((\alpha-\beta)/2)$. Achievability is [51U](clockbits-proof.md). For any $0<d<2\beta$, the error controls the mass outside half-width $\alpha-\beta+d$ by $2\beta e/d$. The arc converse of [51O](clockrate-proof.md) applies to that mass using its actual complement length and kernel integral $2\cot((\alpha-\beta+d)/2)/\pi$. Take the large-mean limit first, then $d\downarrow0$.

## Why a direct receiver strictly improves every finite positive budget

Take the attaining ground probe and the equal bins. Realize canonical phase as position on the whole circle, embedding the prepared states in one Fourier half. Let $P_j$ multiply by the indicator of bin $j$ and let
$$
A_j=\int_{S_j}|\psi_\theta\rangle\langle\psi_\theta|\,d\mu(\theta)
$$
be the trace-class reward operators in this dilation. The success is $\sum_j\operatorname{Tr}(P_j A_j)$. If this were optimal for fixed decoding under arbitrary measurements, then
$$
P_j(A_j-A_l)P_l=0
$$
for each pair. Indeed a simultaneous unitary perturbation of the projections mixing just two bins gives this stationarity condition by differentiating success in both signs. Both real and imaginary matrix elements can be tested with finite-rank rotations. Any such changed measurement compresses to a valid POVM on the input.

Each difference has a square-integrable kernel with only one sign of Fourier orders in the first variable and the opposite sign in the second. Vanishing on the product of two bins of positive length forces it to vanish everywhere. Apply boundary uniqueness for scalar Hardy functions first to almost every slice in one variable, then in the other by Fubini. Thus stationarity would require all $A_j$ equal. It would give success $\operatorname{Tr} A_j=1/m$, contradicted by the strict improvement over chance for $B>0$ from the nonzero adjacent Fourier entry. Therefore a direct measurement improves the optimum even on the same input. A constant state at zero budget supplies no information in either class.

This proves a strict finite gap. It does not settle whether the optimum direct detector has a better exponential rate as energy tends to infinity.
