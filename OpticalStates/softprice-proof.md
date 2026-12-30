# The lowest boundary energy predicts the full ideal frontier

[Reader](softprice.md) · [Checks](softprice-check.md) · [Literature and protocol](softprice-protocol.md)

Let $B$ be the mean absolute angular order and $e$ the mean error with uniform phase as in [51D](halfprice-proof.md). Write $D=|-i\partial_\theta|$ for the positive angular frequency multiplier, $W$ for multiplication by the indicator of the wrong semicircle $\cos\theta<0$, and $t>0$ for a dimensionless penalty. Define
$$\lambda(t)=\min_{\|f\|=1}\langle f,(D+tW)f\rangle.$$
All norms use normalized angle measure. The first term is exactly the least normalized integral of squared gradients on a disk with trace $f$. Then
$$e_{\rm best}(B)=\sup_{t>0}\frac{\lambda(t)-B}{t},$$
for a budget at most $B\ge0$ in the external-clock model.

### Why disconnected decision sets do not help

For each record the wrong endpoints comprise a measurable half of the circle, since exactly one of each antipodal pair is guessed. Randomized decisions may be refined first. For every scalar outcome amplitude in the [general representation](halfwave-proof.md), take the modulus and rearrange about angle zero as in 51D. This does not increase the frequency cost. The smallest integral of its squared modulus over a set of half measure is the integral over the wrong semicircle after rearrangement, by sorting the values. Thus the record's contribution to $B+t e$ is at least $\lambda(t)$ times its norm squared. Integrate over outcomes. Equality is attainable by preparing the minimizing amplitude, measuring the conjugate angle, then choosing the nearer endpoint. This also gives uniform performance for each true angle. The [usual group-estimation variational method](softprice-protocol.md) alone would need a reason to restrict more general records to this decision geometry.

### Why this traces the full curve

The operator $D$ has compact resolvent and second eigenvalue one. Since $W\ge0$ and the dark-half test wave has cost $B_*<1$, the lowest eigenvalue of $D+tW$ is simple and separated from the rest. Its normalized ground state can be chosen nonnegative, even and decreasing in absolute angle by rearrangement. For the simple isolated eigenvalue bounded perturbation theory gives
$$e(t)=\lambda'(t)=\langle W\rangle,\qquad B(t)=\lambda(t)-t\lambda'(t).$$
The second derivative is strictly negative. Indeed it is minus twice the quadratic form of the reduced inverse of $D+tW-\lambda$ on the component of $Wf$ orthogonal to $f$, by differentiating the eigenvector equation. If that component vanished, the ground state would simultaneously be an eigenfunction of $D$ of eigenvalue below one and of $W$, impossible for the constant. Thus $B(t)$ strictly increases.

At $t=0$ the constant gives $(B,e)=(0,1/2)$. As $t$ grows, $B(t)\le B_*$ and $e(t)\le B_*/t$. Any diverging sequence has a subsequence of normalized ground states converging in $L^2$ by the uniform Fourier tail bound. The limit vanishes on the wrong semicircle. Lower semicontinuity of the frequency cost forces $B(t)\to B_*$. This covers all intermediate budgets. The limiting zero-error endpoint handles all larger budgets. Taking the supremum proves the formula.

Near zero the Fourier coefficients of $W$ give
$$\lambda(t)=t/2-A t^2+O(t^3),\qquad
A=\sum_{n\ne0}\frac{|\hat W_n|^2}{|n|}=\frac{7\zeta(3)}{4\pi^2}.$$
This follows from the same second derivative at the constant state. So $e_{\rm best}=1/2-2\sqrt{AB}+O(B)$. Extending that approximation to order-one budgets can yield negative errors.

### A charged optical clock at low mean number

Now let $B\le1$ be total mean photon number over all received modes, including any reference. Use a fixed source, passive single-pass phase shifts of orders $-1,0,1$ per photon, uniform common phase averaging, no other accessible phase record and no label leakage. In each count sector one may purify and give the sector to the receiver. Vacuum scores chance. In the one-photon sector an arbitrary scalar measurement amplitude is $a+b e^{i\theta}+c e^{-i\theta}$. Put $L=|a|^2+|b|^2+|c|^2$. Its two endpoint densities differ by $4\Re[(\bar a b+a\bar c)e^{i\theta}]$. The gain over chance from this row is at most
$$\frac{2}{\pi}|\,\bar a b+a\bar c\,|\le \frac{\sqrt2}{\pi}L,$$
by integrating the absolute difference with factor $1/4$. Summing gives the same bound with $L=1$. The three coefficients $(a,b,c)=(1/\sqrt2,1/2,1/2)$ with conjugate phase detection attain it, as does [50Y's real-plane receiver](allaxes-proof.md). Sectors with at least two photons can gain at most $1/2$, hence at most $1/4$ per photon. The optimal charged error for $0\le B\le1$ is exactly
$$e_{\rm charged}(B)=1/2-(\sqrt2/\pi)B,$$
by mixing vacuum with the single photon at probability $B$. This uses sector-independent priors. No conclusion about a complete laboratory energy bill follows. The ordinary free-reference heterodyne comparison uses variance $1/2$ in coherent-amplitude units along the revealed axis and error $(1-\operatorname{erf}\sqrt B)/2$.
