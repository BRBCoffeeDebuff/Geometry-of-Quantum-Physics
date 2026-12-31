# 33K · Coherent-state fidelity on a temporal boundary

[Physical explanation](overlap.md) · [Prior results and protocol](overlap-protocol.md) · [Sharp continuation theorem](credit-proof.md)

## An operational distance

At a fixed point take one nondispersive real traveling channel with power-normalized signed field as in [33G](boundary-proof.md). Use the usual positive-frequency Fock quantization, no DC mode, and a phase reference. Measure time in units of a chosen pulse time and action in units of $\hbar$. Let $v_a,v_b$ be two coherent **mean** signed fields. Use the causal real coordinates $q_a,q_b$ obtained with multiplier $(i\omega)^{-1/2}$, as in 33H. In physical units use $q/\sqrt{\hbar}$ for the coherent label. With $\Delta q=q_b-q_a$ and $P_T$ the projection onto $t<T$, define
$$
d_T^2=\|P_T\Delta q\|^2.
$$
This is a squared distance on past histories and a pseudometric squared on whole traces. For power-normalized fields the normalization is fixed by the conventional energy per excitation $\hbar|\omega|$ and yields a mean number $\|q\|^2$ above vacuum. The complex Hilbert structure is given by $J$ of 33I with real inner product $(g,q)=\int gq$. We take $\langle g,q\rangle=(g,q)+i(Jg,q)$, linear in the second slot, so multiplication by $i$ is $J$. These choices are quantum assumptions.

For a measurement $M$ let $P_a^M,P_b^M$ denote the two entire outcome laws, including failures. Define the squared affinity by
$$
B^2(P,Q)=\left(\int\sqrt{\frac{dP}{d\mu}\frac{dQ}{d\mu}}\,d\mu\right)^2,\quad\mu=P+Q .
$$
It is independent of the dominating measure. Use causality on **all** allowed coherent waveforms. Identical pasts must give the same outcome law, including when the future is varied independently for each waveform. Use a common instrument with no independent label channel. Admit ideal measurements of one smeared field supported in the past and limits of such measurements.

Then for a known pair, with the observable chosen for that pair and deadline,
$$
\boxed{\inf_{M\ \mathrm{causal}} B^2(P_a^M,P_b^M)
=e^{-d_T^2}
=\sup_{\text{completions }a',b'}|\langle q_{a'}|q_{b'}\rangle|^2.}
$$
Inside the last expression the kets are normalized coherent states. The squared quantity is the fidelity convention of [Eq. (1) in the Gaussian reference](overlap-protocol.md). The result is a specialization of established Gaussian and subspace geometry. It holds on the real action completion and on the finite field energy domain of 33I by approximation. The last supremum need not be attained by finite-energy waves. In the compact-past class of 33H the separation cost is the **infimum** of total action of the difference wave. Attainment requires that the half integral of the difference vanish at $T$. To realize an allowed difference completion in that class keep one allowed full signal and add the difference to form the second.

## Lower bound on every outcome overlap

For any two pure states $\psi,\phi$ and a positive measurement, Cauchy–Schwarz on each measurement cell and the triangle inequality give
$$
|\langle\psi,\phi\rangle|\le\sum_i\sqrt{P_\psi(i)P_\phi(i)} .
$$
The general outcome version follows by applying positivity to the $2\times2$ matrix of measure densities or by refining finite partitions. Coherent states have squared overlap $\exp(-\|q_a-q_b\|^2)$ by the exponential vector formula. A causal measurement sees the same pair of distributions for every pair of completions. Use the **closest** completions for the strongest bound.

In the completion of the action space set the future coordinates equal to remove all remaining cost. For finite-energy waves keep the original pair and approximate the negative future difference by smooth compactly supported future corrections of $q_b$. They change no past field, by [33I](blind-proof.md), and their inverse causal half derivatives have finite energy. This gives the same supremum. For bounded finite-start waveforms the explicit taper construction in 33H gives the stronger physical class statement. A hard bandwidth, restricted source or external reference containing information about the preparation can invalidate this comparison.

## A single accessible field observable attains the bound

For a real unit vector $g$ define the quadrature $X(g)=a(g)+a^\dagger(g)$ in consistent annihilator conventions. Coherent-state means and variances are $2(g,q)$ and $1$. The distribution is normal. Take $g=P_T\Delta q/d_T$ if $d_T>0$. The means differ by $2d_T$. Integrating the square root of two unit-variance normal densities separated by $\Delta\mu$ gives $\exp(-\Delta\mu^2/8)$. Squaring gives the lower bound exactly. For $d_T=0$ every causal measurement has identical distributions.

This is one observable. It is important to show it belongs to the past field algebra. Let $D$ be the left half derivative with multiplier $(i\omega)^{1/2}$ so that $v=Dq$. For smooth real voltage tests $\eta$ supported before $T$, use the field observable $X(D^*\eta)$. It has
$$
\mathbb E_q X(D^*\eta)=2\int\eta(t)v(t)\,dt,\qquad
\operatorname{Var}_q X(D^*\eta)=\int|\omega|\,|\hat\eta(\omega)|^2\,\frac{d\omega}{2\pi}.
$$
$D^*$ is the right half derivative, so $D^*\eta$ is supported before $T$. The two expressions fix the gain of the meter. The vacuum variance is the ordinary free-field spectrum. No experiment measures all the noncommuting voltages separately and combines the values afterward.

For density first approximate $g$ by smooth compactly supported $g_0$ strictly before $T$. A voltage smear giving $g_0$ is
$$
\eta(t)=\pi^{-1/2}\int_t^T \frac{g_0(s)}{\sqrt{s-t}}\,ds
$$
for $t<T$, zero later. The right integral and derivative cancel by the reflected half-integral identity. Although $\eta$ can have a $|t|^{-1/2}$ tail at the remote end, it is a limit of admissible test functions in the field variance norm. Use a smooth cutoff toward the remote past. Decompose the omitted portion into smooth dyadic shells of scale $L,2L,\ldots$ with cutoff derivatives of order inverse scale. At scale $S$, $\eta=O(S^{-1/2})$ and $\eta'=O(S^{-3/2})$ by differentiation away from the support. The shell has $L^2$ norm $O(1)$ and derivative norm $O(S^{-1})$. By Fourier Cauchy–Schwarz its half-derivative norm is $O(S^{-1/2})$. Summing gives vanishing error. Thus the functions $D^*\eta$ span a dense subspace of the real past. Strong continuity of Weyl operators puts the limiting quadrature's spectral projections in the von Neumann algebra of the past. With only compact tests the same overlap infimum follows by convergence of the two normal laws. There is no assertion about the work needed to implement the sharp limit.

This explicit half-line representation is consistent with the projected field of [Prop. 5.2](https://arxiv.org/pdf/2611.17948), which uses a different quadrature convention. For the family $q_\theta=q_a+\theta\Delta q$ the matched normal distribution has Fisher information $4d_T^2$ independent of $\theta$. That derivative is not needed for the finite-separation proof.

## Independent calculation from voltage weights

Take triangular hats $\eta_j(t)=(1-|t-t_j|/h)_+$ spaced by $h$ and vanishing outside the finite receiver interval. Their transforms are $h e^{-i\omega t_j}\mathrm{sinc}^2(\omega h/2)$ with unnormalized sinc. For $b_j=\int\eta_j(v_b-v_a)$ and vacuum Gram matrix $K$ the best squared exponent of a single such linear meter is
$$
\sup_c\frac{(c^\top b)^2}{c^\top K c}=b^\top K^{-1}b .
$$
The Gram matrix is positive definite by independence of the hats and positivity of the spectral weight almost everywhere. It is Toeplitz, with lag $\ell$ entries
$$
K_\ell=\frac1\pi\int_0^\infty x\,\mathrm{sinc}^4(x/2)\cos(\ell x)\,dx
=\frac1{2\pi}\sum_{j=-2}^2 (1,-4,6,-4,1)_{j+3}\,F(\ell+j),\qquad F(x)=x^2\log|x|,\quad F(0)=0.
$$
Here the list is indexed from 1. To obtain the last form expand $(2-2\cos x)^2$ in the numerator over $x^3$. Integrating twice by parts leaves differences of cosine integrals over $x$, evaluated by $\int_0^\infty(\cos ax-\cos bx)dx/x=\log|b/a|$ for nonzero $a,b$. The canceled second moments remove the common constant. Terms with zero argument follow by continuity.

The [solver](overlap.py) solves this linear system without the causal filter, using a convergent expansion for lags at least seven to avoid cancellation. It checks [nine lags](overlap-covariance.csv) by oscillatory quadrature, with maximum observed difference below $9\times10^{-14}$. Both a longer listening window and a finer mesh improve the primary result. At $h=1/64$ and start $-62$, the measured exponent is .810859 versus .813260. The [held-out tests](overlap-data.csv) meet .02. A naive truncated pulse weight proportional to $b$ degrades as the mesh resolves its sharp edges. The variance integral penalizes abrupt switching. The primary raw value falls from .608 to .420 as $h$ falls from $1/8$ to $1/64$. No random simulation is involved.

## Interpretation and limits

* For known pure attenuation of power fraction $\eta_{\rm tr}$ into a vacuum bath, coherent amplitudes scale by $\sqrt{\eta_{\rm tr}}$ and the exponent by $\eta_{\rm tr}$. Thermal noise, mode mismatch or additional observations of the bath change this premise.
* For the **whole** known binary coherent ensemble with unit prior weights normalized to one half each, a matched quadrature threshold has error $\Phi(-\sqrt A)$, with $A$ the dimensionless complete difference action. At $A=2$, vacuum versus the signal, ordinary ideal on/off counting has error $e^{-2}/2$, below the quadrature's error. The unrestricted Helstrom error is $(1-\sqrt{1-e^{-A}})/2$. None of these whole-wave error optima was asserted for a causal interval.
* Vacuum and a single photon in the completed mode both have zero field mean and are orthogonal. The coherent formula on the means fails. The [number control](overlap-number.csv) checks this directly. The [interval problem](../Fields/local-proof.md) requires a more detailed calculation.
* A classical Gaussian generalized field with the stated mean and covariance reproduces every one of these individual linear readouts. Finite-set Gaussian whitening gives the same optimal direction by the Gram formula. A classical assumption that all such linear values are jointly accessible is stronger than a quantum measurement of a selected smear. The overlap equality does not establish that a single apparatus can attain all deadlines.
