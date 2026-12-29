# 42K · A local Gaussian comparison and its information loss

[Guide](twoprobes.md) · [Checks](twoprobes-check.md) · [Sources](twoprobes-protocol.md)

## 1. What can be read directly?

Use [42J normalization](twowindows-proof.md#1-a-positive-resolvent-representation). The real current smeared with $h$ has mean $2\int v h$ and variance $\tau(h)=\int |k|\,|\widehat h(k)|^2dk/(2\pi)$. Choose polarity consistently. On disjoint supports two such observables commute. In a coherent state they have a jointly normal distribution with vacuum covariance. The Kullback–Leibler divergence of one reading from its own blank is
$$
 K(h)=2\bigg(\int v h\bigg)^2/\tau(h),\qquad
 K_{\rm opt}=2\langle v,T^{-1}v\rangle,\quad T=|\partial|_E .
$$
Here $T$ is the exterior-zero half-Laplacian quadratic form on the measured windows. The formula follows from equal variances and Cauchy–Schwarz. It is the $s=0$ integrand, with its factor two, in [42J Eq. (2)](twowindows-proof.md). The local projection principle is [prior work](gatecost-proof.md). These divergences concern individual **fixed** displacements. A randomized displacement gives a mixture and has a different divergence.

One optimum smeared field supported on the union can be read by measuring its two disjoint parts and adding the records. For any two chosen local weights, the divergence of their joint Gaussian data equals the optimum over their real linear combinations. Indeed for mean vector $m$ and covariance $V$ the optimum coefficient is $V^{-1}m$ and the divergence is $m^TV^{-1}m/2$. No optimization over all collective measurements is asserted.

## 2. Two fixed receiver shapes

On $I=(-1,1)$ use $h(x)=\sqrt{1-x^2}$, zero outside. Inside, $|\partial|h=1$ by the [power function formula](twoprobes-protocol.md), or the first sine mode of [42J](twowindows-check.md). Its integral and its variance both equal $\pi/2$. This is the optimum shape for a constant plateau in one window. It can be approximated in the form norm by interior smooth weights.

Use the same shape in $J=(D-1,D+1)$, $D>2$. Standardize both readings to variance one. For signed unit plateaus the means are $\sqrt{2\pi}(1,\pm1)$. Their correlation is
$$
 \rho_D=-\frac2{\pi^2}\int_{-1}^1\!\!\int_{-1}^1
 \frac{h(x)h(z)}{(D-x-z)^2}\,dx\,dz
 =-\frac1{2D^2}+O(D^{-4}).
$$
The second coordinate is reflected. Positivity of the full form on independent tests implies $-1<\rho_D<0$. The expansion follows by symmetry. Thus
$$
 K_\pm^{\rm fixed}=\frac{2\pi}{1\pm\rho_D},\qquad
 K_+^{\rm fixed}-K_-^{\rm fixed}
 =\frac{-4\pi\rho_D}{1-\rho_D^2}
 =\frac{2\pi}{D^2}+O(D^{-4}).
$$

Its leading coefficient is $15/32$ of that of the **difference** of the two quantum relative entropies in [42J](twowindows-proof.md). This ratio says nothing about a fraction of all quantum information available, or about the fraction of trials needed for sign discrimination.

## 3. Strict improvement by tailoring both filters

Use the vacuum-normalized sine basis $e_j$ on each interval from [42J](twowindows-check.md#independent-calculation). The variance operator is the block matrix with diagonal identity and off-diagonal $C$, the form with kernel $-1/[\pi(D-x-z)^2]$ in these coordinates. For fixed $D>2$ it is a compact perturbation of identity since the kernel is bounded and the form norm controls $L^2$. Both $I\pm C$ are positive and invertible by strict positivity and compactness. In the sector of sign $\pm$ the optimum is $2\pi[(I\pm C)^{-1}]_{11}$. Write $u=(C_{j1})_{j\ge2}$, $C'$ for the remaining block, $x_\pm=1\pm\rho_D$ and $b_\pm=u^T(I\pm C')^{-1}u$. The positive Schur complement gives
$$
 K_\pm^{\rm opt}-K_\pm^{\rm fixed}
 =\frac{2\pi b_\pm}{x_\pm(x_\pm-b_\pm)}>0 .
$$
Indeed $C_{21}\ne0$ since the positive potential from $e_1$ is strictly increasing and $e_2$ is odd and positive on the positive half.

The leading covariance is a constant kernel, supported on the first mode in these coordinates. The next term $-2(x+z)/(\pi D^3)$ connects that mode to the second. Since $\int e_1=\sqrt{\pi/2}$, $\int x e_2=\sqrt\pi/4$, we obtain $C_{21}=-1/(2\sqrt2 D^3)+O(D^{-5})$. The remaining entries of $u$ have norm $O(D^{-4})$ from the uniform kernel remainder and the $L^2$ embedding. The odd moment of the next term vanishes. Hence
$$
 K_\pm^{\rm opt}-K_\pm^{\rm fixed}=\pi/(4D^6)+O(D^{-8}).
$$
Both choices give the same inverse-square leading sign term. The tailored choice uses the hypothesized sign as part of the receiver design. Two fixed readings are available for either hypothesis without retuning.

## 4. A simpler reconstruction at almost every point

For a half-width $r$ about $p$ use $h_{r,p}(t)=h((t-p)/r)$. Its variance is scale invariant. Let $X_p$ be the standardized reading and $V_{r,p}$ the average of $v$ against $h_{r,p}$ divided by its integral $\pi r/2$. Suppose every shot carries the same field up to a random common polarity $\xi=\pm1$ and the additive noise has the blank covariance and zero mean conditional on that polarity. For distinct $p,q$ take disjoint windows. Before losses,
$$
 \mathbb E[X_p X_q]-\mathbb E_0[X_p X_q]
        =2\pi r^2 V_{r,p}V_{r,q}.
$$
The means at fixed polarity are $\xi\sqrt{2\pi}\,r V_{r,p}$ and its counterpart at $q$. The identity needs only these means, conditional second moments and $\xi^2=1$. Gaussianity and a known absolute sign are unnecessary. Independent vacuum loss of efficiencies $\eta_p,\eta_q$ multiplies the difference by $\sqrt{\eta_p\eta_q}$, with the actual blank acquired after loss.

Divide by the known factor and take $r\downarrow0$. The normalized compact bounded kernel is an approximate identity at every Lebesgue point. This recovers $v(p)v(q)$ for almost every distinct pair for locally integrable fields with the specified responses. For example the diagonal magnitude can be taken from the corresponding single-probe second moment minus its blank. For a nonzero field fix one regular point with nonzero value, choose its sign and use the products. With the coherent-state energy assumptions of 42I we thus recover $v$ almost everywhere and its action. The signal now scales as $r^2$ at fixed separation, in place of the $r^4$ of the scalar entropy excess. Noise on a single normalized product stays finite and nonvanishing even at zero shift for the Gaussian model.

This observation compares two different data sets. It needs a relative polarity reference, accurate blanks, identical repeated preparation up to common sign and access to paired analogue readings. With independent signs on the windows the same raw second moments can instead describe a mixture. A background that changes with the source can imitate the product. A fixed two-bit record is a further reduction treated separately in the [experiment](twoprobes-check.md).
