# 60B · How much energy could the wave have delivered?

[Index](README.md) · [Prior work and test design](reach-protocol.md) · [Program](reach.py) · [Data](reach-data.csv) · [Controls](reach-tests.csv) · [Replay](README.md#replay)

A wave changes in time. Start with its initial shape. Add the direction of its first change, then the new direction in the second change, and continue. A contact that can add at most one unit in a single step cannot place any of the first two directions above one unit. So any receipt above one has to come from the part of the wave that those two directions miss.

For the example below at time 2.5 that missing fraction is 9.6935%. The actual chance of receiving more than one is 5.7168%. Another contact with the same complete return amplitude achieves 9.6935%, and reaches the ceiling at all other thresholds too.

![Tail probabilities as a function of threshold and time](reach.png)

## The geometric statement

In finite dimension let $H=H^\dagger$ generate evolution in angular frequency units, $\psi_t=e^{-itH}v$, $\|v\|=1$. Let receiver energy $Q\ge0$ satisfy $Qv=0$ and let $E_x$ project onto its values through $x$. Assume $(I-E_{x+\Delta})HE_x=0$ for every $x\ge0$ and $\Delta>0$. If a separate bound $Q\le B$ holds in the accessible sector, keep it, else take $B=\infty$.

Orthogonalize $v,Hv,H^2v,\ldots$ up to dependence to form $e_0,\ldots,e_{d-1}$, the Krylov basis of the orbit. Write $F_j$ for projection through index $j$, capped at $d-1$. Define a comparison variable $J$ by probabilities $|\langle e_j,\psi_t\rangle|^2$ and let $Y=\min(\Delta J,B)$. Then for every $0\le x<B$,

$$
\Pr_t(Q>x)\ \le\ \Pr_t(Y>x)
=\|(I-F_{\lfloor x/\Delta\rfloor})\psi_t\|^2
=\min_{\deg p\le\lfloor x/\Delta\rfloor}
\int |e^{-it\omega}-p(\omega)|^2\,d\mu_v(\omega).
$$

Here $\mu_v$ is the launch distribution of generator frequencies. Both tails are zero at and above $B$. Use strict inequalities at a step. In particular the chance of any positive receipt cannot exceed $1-|\langle v,\psi_t\rangle|^2$.

**Proof and attribution.** By induction $H^jv$ lies in $E_{j\Delta}$, so $\mathrm{ran}(F_{\lfloor x/\Delta\rfloor})\subseteq\mathrm{ran}(E_x)$. The distance to the larger subspace can only decrease. This is the projector argument of [Parker et al., Appendix E, especially E4–E5](https://arxiv.org/pdf/1812.08657#page=27) for an exactly empty launch. Their more general initial support through $M$ would give $(j+1)M$ by induction. Replacing it by $2jM$ at $j=0$ requires care since a positive initial value defeats a zero intercept. In the present problem the exact empty condition gives $j\Delta$ immediately. The last equality is the spectral theorem. Geometrically the residual is the squared sine of the angle to the nearest ray in the span of the first derivatives including the original wave.

The **complex** launch return $\langle v,\psi_t\rangle=\int e^{-it\omega}d\mu_v$ for all times determines this finite measure by Fourier uniqueness. A frequency shift changes no residual. Exact identification from noisy short measurements has not been assumed. There is no joint measurement of $J$ and $Q$ here. All increasing functions of a receipt inherit the expectation bound by summing tail increments.

## Why one device attains all of them

On the orbit, $H$ has a tridiagonal matrix in the $e_j$ basis. Indeed $He_j$ is in the span through $j+1$, and self-adjointness removes entries below $j-1$. Keep this very matrix on the states

$$
|B'-y_j\rangle_S |y_j,j\rangle_R,\qquad
y_j=\min(j\Delta,B),\qquad B'\ge y_{d-1}.
$$

Choose $B'=B$ when finite. The second receiver label allows degeneracy at the cap. The contact preserves bare energy and changes the receiver by at most $\Delta$ on every edge. Extend by zero on other states. Its overlaps agree for all times in the interaction picture and its receipt is exactly $Y$. This proves simultaneous optimality over the stated class. No optimization over a prescribed list of atomic lines or fixed local multiplicities is implied. A stationary orbit gives zero. A degenerate closed receiver can move without charging.

## Attempt to break it

[Checks](reach-tests.csv) use seeds 341, 782 and 813 for complex contacts including repeated energies. Compare full propagation, a tridiagonal matrix rebuilt solely from spectral weights and frequencies, and separate polynomial least squares. On 41 then 81 times and all listed break points the largest legal excess was below $2\,10^{-16}$, the largest comparison error below $4\,10^{-15}$. The physical observable fails to commute with the index in all three examples. Adding an illegal direct jump exceeds the bound by over 0.92. No convergence of a time integral or experimental confidence is inferred from grid density.

A full quantum calculation would simply propagate and sum port probabilities, while classical wave arrays give the same fractions of intensity. The geometric advantage is the ability to bound the result without knowing the ports' internal couplings. Test the single preselected threshold one at time 2.5 with 5,000 independent launches. If independent spectroscopy, timing and readout bound the combined upward shift in the ceiling and observed rate by 0.01, reject the calibrated assumptions for a lower observed fraction above $0.096935+0.01+\sqrt{\log(100)/10000}$ (about 12.84%). Count missing trials as failures for this lower fraction. The one-sided Hoeffding risk is 1% conditional on calibration. The ceiling itself requires an independent return or generator calibration.
