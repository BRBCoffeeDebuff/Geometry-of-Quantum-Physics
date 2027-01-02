# 72L · A ceiling for every gain power

[Index](README.md) · [Prior work and test design](allpowers-protocol.md) · [Program](allpowers.py) · [Data](allpowers-data.csv) · [Entries](allpowers-entries.csv) · [Residuals](allpowers-residual.csv) · [Pivots](allpowers-pivots.csv) · [Certificate](allpowers-certificate.csv) · [Stress tests](allpowers-trials.csv) · [Different meter](allpowers-change.csv) · [Replay](README.md#replay)

**Stop adding powers of the hidden gain to this preparation.** The [simple pair](matchedgain.md) already achieves at least 11.8814 extra returns per million. Even infinitely many powers give at most **12.2333 per million** with this detector and identical gain distributions. The largest possible improvement is under three percent. This bounds a difference of probabilities, not the time needed to measure it.

The reason is specific to the meter. High powers favor very large gains. At a huge gain, almost every reading exceeds the fixed small threshold in absolute value. Subtracting the two packets' responses gives little back. The proof needs to handle interference too. Neighboring powers overlap, so we account for that overlap before concluding that many tiny responses cannot combine into a large one.

![Numerical upper limits and a certified bound over all degrees, with the suppression of high input powers](allpowers.png)

## What the bounds cover

Use the exact lognormal model and [72I](onedial.md) readings with unit additive noise, thresholds ±1 and orthogonal packets. Keep the [72J](undo.md) projection and binary meter with mean $M=D/2$. Write T for the vacuum block of $M^2$. For any two normalized density operators $\rho_1,\rho_2$ on the **vacuum polynomial completion** with identical gain distributions, consider
$$
 \delta=\left|\operatorname{Tr} T(\rho_1-\rho_2)\right|.
$$
The upper bound applies to pure and mixed states and to the full completion. It uses the specific real effect T. Other measurements can distinguish the inputs much better. In fact the [control](allpowers-change.csv) projecting directly onto the first optimal vector of 72K gives gap one. Such a measurement itself needs access to the gain amplitudes.

## Removing everything shared by the preparations

In normalized monomials $u_i(v)=e^{-4i^2+2i}v^i$ the Gram entries are $G_{ij}=e^{-2(i-j)^2}$. Let $T_{ij}=\langle u_i,T u_j\rangle$ and similarly for other forms. The [72G row bound](compressedcos.md) gives $G\ge\lambda I$ with $\lambda=.728$ and $\|G\|<1.272$. Thus coefficient sequences of states are square summable with a uniform bound.

Put $l=\lfloor(i+j)/2\rfloor$, $h=i+j-l$ and define
$$
 H_{ij}=\frac{G_{ij}}{G_{lh}}T_{lh},\qquad E_{ij}=T_{ij}-H_{ij}.
$$
The comparison H assigns the same linear functional to all products of polynomials because $u_i u_j/G_{ij}$ depends only on $i+j$. Removing it leaves zero on the diagonal and the first neighbors. In particular $E_{02}$ is exactly the signed contrast C of 72J.

Here is why this works beyond finite degree. Every amplitude series converges uniformly on each compact set of complex v by Cauchy–Schwarz and the factor $e^{-4i^2+2i}$. Mixed intensities are sums of products of such functions with conjugated coefficients weighted by the state eigenvalues. They too extend to entire functions by the same uniform bounds. Equality almost everywhere for the lognormal with full positive support implies equality of every power coefficient. This cancels H one anti-diagonal at a time. Regrouping is legitimate since the matrix of absolute values of H has bounded row and column sums by the Gaussian decay in $i-j$ and $|T_{lh}|\le1$. Thus the trace difference uses E alone.

For a finite cutoff the best upper bound of this kind is twice the operator norm distance from T to the real symmetric forms assigning the same value to equivalent polynomial products. Indeed the trace-norm unit ball annihilating this subspace is the dual ball of the quotient by finite-dimensional Hahn–Banach. A real symmetric annihilator has trace zero since the subspace contains the identity. Splitting it into positive and negative parts and normalizing gives equal-intensity states. Their difference has trace norm at most two, with equality attainable for the normalized split. We use an **explicit** H, without claiming it minimizes that distance.

## Uniform tail estimate

Use [72I's Hermite coefficients](onedial.md) $c_r(v)$ with total order $2r$. For $k\ge r$ set $A_{ri}(k)=\langle u_k,c_r u_i\rangle$ and $G_r=(G_{kl})_{k,l\ge r}$. The factor of one quarter from the signed meter gives
$$
 T_{ij}=\frac12\sum_{r\ge1} A_{ri}^*G_r^{-1} A_{rj}.
$$

Uniformly in positive integer r,
$$
 |c_r(v)|\le\sqrt{2/\pi}\,v^{-1/2}.
$$
To see this, use the complement of the two-sided tail. Given a fixed additive noise sample, the inside interval for the standard Gaussian packet has length $2/\sqrt v$. The normalized Hermite polynomial of even order n times Gaussian density has absolute maximum at most $1/\sqrt{2\pi}$. Fourier inversion of the nth derivative of that density gives this bound times $\mathbb E|Z|^n/\sqrt{n!}\le1$ for standard normal Z, by the central binomial coefficient formula for even moments. The constant component does not contribute.

By completing the square,
$$
 |A_{ri}(k)|\le\sqrt{2/\pi}\,e^{-2(k-i)^2+1.5-2(k+i)} .
$$
Since each k appears in k tail spaces, $L_i=\sqrt{T_{ii}}$ satisfies
$$
 L_i^2\le \frac{e^{3-8i}}{\pi\lambda}
 \sum_{j\ge1-i}(i+j)e^{-4j(j+1)} .
$$
Pair j with $-1-j$ and majorize the nonnegative tail by the geometric derivative sum $\sum_{j\ge0}(j+1)e^{-8j}$. This yields $L_i\le3\sqrt{2i+1}e^{-4i}$ for $i\ge1$. At $i=0$ start at one to get $L_0\le3e^{-4}$. Consequently $\sum_i L_i<.16$ and $\sum_{j\ge6} L_j<4.2\times10^{-10}$ by geometric ratios.

For $0\le i\le j-2$, $|T_{ij}|\le L_iL_j$. Also $|H_{ij}|\le 9(2j+1)e^{-8j}$ since $4d-2(d^2-(d\bmod 2))\le0$ for $d=j-i\ge2$. Summing the H bound over these indices with $j\ge6$ costs below $2\times10^{-18}$. Using the row sum for E outside its first six rows and columns (all entries with at least one index above five), and dividing by $\lambda$, costs less than $10^{-10}$ in operator norm. Double this for the difference of two states.

## Finite part with error bounds

The [program](allpowers.py) uses interval arithmetic at 35 decimal digits. Ordinary floating-point solves propose vectors and spectral bounds. Only interval residuals and positive pivots are used to certify them. This is a computer-assisted proof conditional on the stated interval arithmetic implementation.

1. **Integrals.** Each entry $A_{ri}(k)$ is $G_{ki}$ times a Gaussian mean of $c_r(e^{-2+4(k+i)+2x})$. For $r\le8$ integrate on the real line with grid step .1 from −10 to 10. For $|\operatorname{Im}x|\le.7$ the exponential v has positive real part, so $|(1+v)^{-1/2}|\le1$ and $|v/(1+v)|\le1$. In the formula of 72I the complex Gaussian at $(1+v)^{-1/2}$ is bounded by its real maximum because the real part of $1/(1+v)$ is positive. Bounding the Hermite polynomial by the sum of absolute coefficients, and including $e^{.7^2/2}$ for the shifted Gaussian, bounds horizontal integrals by $10^5$. The [strip theorem](allpowers-protocol.md) and outer real tails cost at most $2\cdot10^5/(e^{14\pi}-1)+2\phi(10)/10<2\times10^{-14}$ per mean. Here $\phi$ is the standard normal density. Real coefficients have magnitude at most one.
2. **Inverse.** For proposed solutions w supported on r through 21 use $\|G_r^{-1}A-w\|\le\|A-G_rw\|/\lambda$. Sum absolute interval residuals through 21. For the rest add $R(22-i)+\sum_k|w_k|R(22-k)$, where $R(j)=e^{-2j^2}/\sqrt{1-e^{-4(2j+1)}}$. This bounds Gaussian column tails in norm. The other column norm is at most two by the absolute Gram row sum. See [residuals](allpowers-residual.csv).
3. **Remaining packets.** As in 72I, Jensen and $\sum c_r(v)^2\le1/4$ give a residual at most $R(9-i)R(9-j)/(8\lambda)$ for orders $r\ge9$. The [entries](allpowers-entries.csv) include all three errors. The explicit pair at $t=1$ thus gives $2E_{02}/(1+e^{-8})>11.8814\times10^{-6}$.
4. **Overlap with omitted coordinates.** Write $G_6^{\rm low}$ for indices 0 through 5. Minimizing the full squared norm over higher coefficients costs at most the squared norm of the cross block applied to the first six coefficients divided by $\lambda$. If those coefficients are x, the numerator is bounded by
$$
 1.001 R(1)^2 |x_5|^2 +1001\left(\sum_{l=2}^6 R(l)^2\right)\sum_{i=0}^4|x_i|^2 .
$$
This follows by separating the last column and using Cauchy–Schwarz. Thus $Q=G_6^{\rm low}-\operatorname{diag}(.00016,.00016,.00016,.00016,.00016,.026)$ is a valid lower bound for the effective Gram form on the low coefficients.
5. **Spectral interval.** Interval elimination gives [positive pivots](allpowers-pivots.csv) for both comparisons
$$
 -6.0039\times10^{-6} Q \le E_{\rm low}\le 6.2292\times10^{-6} Q .
$$
The spread plus the two tail errors is at most $12.2333\times10^{-6}$. The finite part alone would miss the possibility that high components reduce the norm of low ones.

## Checks and decision

The independent Gauss–Hermite computation through degree 20 uses different cutoffs for input, projection and packets. Low entries agree to within $10^{-9}$ with the enclosures. Random complex polynomial pairs made by conjugating selected roots have equal intensities and obey the bounds (seed 72012). The first attempts overflowed on large factorials and squared polynomial coefficients. The program converts the factorials in the exploratory integration and rescales coefficients before norms. These sampled pairs are stress checks. The interval calculation never uses them. There are no new experimental trials. The [count test and calibration](matchedgain.md) remain for its preselected pair only.

**Decision.** Stop optimizing input degree for this particular effect. Equal gain distributions ensure exactly equal rates for all gain-dependent responses on the full wave space. We have bounded a difference created by the prescribed projection. Whether a physical local apparatus could realize the difference is more important than its last fraction of a count per million.
