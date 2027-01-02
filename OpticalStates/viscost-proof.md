# Error exponents for marker extrapolation

[Picture](viscost.md) · [Prior results](viscost-protocol.md) · [Checks](viscost-check.md)

## Metric

Use [48V's experiment](visibility-proof.md) with $M\ge3$, cap $D\ge2$, arbitrary hidden label dimension, phase-averaged probability histograms and squared overlaps $w\in[1-\delta,1]$. Assume ideal efficiency and $0<\delta<1$. Let $e$ be the maximum over settings of total variation distance (half the coefficient one-norm) between two source histograms. Divide their difference in incident $p_1$ by $e$ in absolute value and take the supremum. Call this amplification $K$. Sources with zero denominator also have zero numerator by identification. Ratios are unchanged by mixing both sources with the same background at the same weight. Thus large factors can describe arbitrarily small differences. They need not be realizable at a stipulated large separation.

Put $n=\lfloor D/2\rfloor$, $k=\lfloor D/4\rfloor$ and $L=T_n((2-\delta)/\delta)$ for the Chebyshev polynomial. For totals,

$$2D L\ \le K_{\rm total}\le(4D-2)L.$$

For the two time groups and the complete clock, as $\delta$ tends to zero at fixed $D$,

$$2D\delta^{-k}\le K_{\rm full}\le K_{\rm groups}\le C_D\delta^{-k}.$$

The constants are independent of length. Supremum over a continuum favors inference. The upper exponents are available with the minimal numbers of well placed overlap values from 48V.

## Total counts

Each histogram coordinate is a polynomial of degree at most $n$ in $w$. Interpolate at the mapped $n+1$ Chebyshev extrema. The absolute interpolation weights for evaluation at zero sum to $L$. Indeed the Lagrange weights alternate in sign at an exterior point and the alternating Chebyshev values saturate the sum. This familiar [extrapolation bound](viscost-protocol.md) applies directly to total variation by the triangle inequality. At zero we have uniform half loss. The [inverse single-count coefficients](darkmode-proof.md) have range $4D-2$.

The exact amplification for the **histogram at zero**, before inverse thinning, is $L$. For the lower example write $f(w)=T_n(1+2(w-1)/\delta)$. Realize the signed total generating law

$$[(z-1)/2]^D f(w).$$

For each monomial $w^j$ use the signed preparation $(B-1)^{D-2j}(4U)^j$ of [48V](visibility-proof.md), with independent labels across product factors. At the observed total, $B-1=(z-1)/2$ and $U=w(z-1)^2/16$. At the entrance $U$ vanishes and $B=z$. The entrance difference is therefore $(z-1)^D f(0)$. The signed preparation has mass zero, so normalizing the positive and negative parts gives two physical mixtures with all ratios preserved. The maximum TV difference before common normalization is $1/2$ over available controls and $L/2$ at zero. Its input single difference is $D L$, proving both lower statements. Since $T_n$ grows as its argument to power $n$, the total exponent follows.

## Timing upper bound

Write the restricted generating law using formal variables $h=x+y$, $X=\sqrt w\, x$, $Y=\sqrt w\, y$. As in 48V it is the restriction of a degree-$D$ polynomial $P(h,X,Y)$ even in $X,Y$. For a general difference assume zero constant. Let $R(w)$ be the linear map from polynomial coefficients to grouped histogram coefficients.

The map consisting of $R(1)$ and its first $k$ derivatives is injective. If these vanish, substitute $w=r^2$. The polynomial $P(x+y,rx,ry)$ vanishes through order $k$ in $r-1$. Change variables to $X=rx,Y=ry$ and work over rational functions in $X,Y$. Then $P((X+Y)/r,X,Y)$ has the same order of vanishing. Its first argument crosses $X+Y$ with nonzero formal derivative. Thus $(h-X-Y)^{k+1}$ divides $P$. Monic division gives polynomial coefficients. Evenness supplies all four sign choices with that multiplicity, requiring degree $4(k+1)>D$ unless $P=0$.

Choose any $k+1$ fixed distinct normalized nodes $s_j\in[0,1]$ and measure at $w_j=1-\delta s_j$. Invert the fixed Vandermonde matrix on $s_j$ then divide row $j$ by $\delta^j$ for $j=0,\dots,k$. This extracts the jets up to signs and factorials plus an operator error $O_D(\delta)$ from the higher Taylor terms. The limiting map is injective and has a bounded left inverse in finite dimensions, hence so does this rescaled map for small $\delta$. The scaling costs at most a constant times $\delta^{-k}$. Evaluation at $P(z-1,0,0)$ and extraction of its linear coefficient is fixed. Keeping all clock times can only improve matters by data processing.

## Timing lower bound

On the three-slot subaperture take $k$ independent signed copies of [48R's identity](fullclock-proof.md), in disjoint internal labels, and multiply by $(B-1)^{D-4k}$. Work before normalization. For the **full** arrival law use the two middle variables $x=(z_2-1)/4,y=(z_3-1)/4$. Each identity becomes

$$(1-w)(x+y)^2[(x+y)^2-w(x-y)^2].$$

Each factor other than $1-w$ has coefficient one-norm one, and multiplying preserves these norms. To verify, flip the signs of both counting variables. Up to overall signs all coefficients become nonnegative since $0\le w\le1$, and evaluation at both flipped arguments equal to one gives magnitude one. The leftover $B-1=x+y$ obeys the same rule. The largest TV distance is $\delta^k/2$ before normalization. The input signed law is $(z-1)^D$. Normalize as above. This proves the lower bound, including $k=0$.

## Instrument error

Positive fixed additional efficiency merely composes each finite histogram with an invertible loss matrix. Its norm and inverse norm can change constants. A calibration error $\epsilon$ in $w$ also changes the supplied probabilities. For every event the probability is a degree-$n$ polynomial bounded between zero and one on $[0,1]$. The classical Markov polynomial inequality after rescaling bounds its derivative by $n^2$, giving at most $n^2\epsilon$ TV error if both overlaps stay in range. A mistaken marker model or source drift between settings is outside this bound. No particular count sample size is guaranteed.
