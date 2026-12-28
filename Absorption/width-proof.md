# 30K · A time and energy cost for replacing output multiplicity

[Reader version](width.md) · [Screen and frozen design](width-protocol.md) · [Earlier rank result](room-proof.md)

## The physical change

Keep the [30J inputs, priors, clock interval and phase law](room-proof.md#statement). One unit of energy is $B=2\pi\hbar/\tau$. At total energy $(6+x)B$ allow one meter to gain $(5+e)B$ and the remaining system to take $(1+x-e)B$ while the other meter stays unchanged and the outgoing signal is vacuum. The split variable e is now continuous with Lebesgue measure on $I_x=[0,L]\cap[0,1+x]$, $0<L\le1$. Assume one orthogonal channel per label per split, including all physical systems. Thus each accepted label has output space $L^2(I_x,de)$. Other output spaces are blanks. A closed, stationary joint interaction is still allowed to depend on the total sector. The signed score always includes all launches.

A finite resolution display applied to a single discrete gain would leave the old output dimension unchanged. Here the Hamiltonians of both receiving systems permit a continuum of different partitions at the **same** total. This is a physical change. In particular a discrete line at 5 and an interval shrinking to width zero are different spectral models.

## No timing requirement

For any $L>0$ use the [30I pair construction](comb-proof.md#a-sufficient-construction). All its accepted totals have $x\ge0$, so $I_x=[0,L]$. At each total and label replace its orthogonal pair registers by the orthonormal functions

$$
b_j(e)=\sqrt{2/L}\sin(j\pi e/L),\qquad 1\le j\le k,\qquad k=\lfloor n/2\rfloor .
$$

The map preserves inner products at fixed total. Coherent superpositions of pairs are allowed. Extending it on unused sectors with sufficient blanks gives the same correct, wrong and blank probabilities. The total energy is unchanged pointwise. The individual payment is spread out. This works for every finite n, no matter how small L is.

Trying instead to erase all k distinctions into one normalized envelope with equal amplitudes $\alpha$ fails. The squared norm of that row is $k|\alpha|^2$. A contraction requires $|\alpha|^2\le1/k$. An apparatus discarding distinctions into an unobserved environment must count that environment in the channel multiplicity.

## What the relative time measures

For an accepted amplitude $\psi_x$ extend it by zero off $I_x$ and apply the canonical Fourier measurement

$$
\widehat\psi_x(u)=\frac1{\sqrt{2\pi}}\int_{I_x} e^{-iue}\psi_x(e)\,de,\qquad
u=\frac B\hbar (t_{\rm meter}-t_{\rm residual}).
$$

Indeed the joint energy phase $(5+e)t_{\rm meter}+(1+x-e)t_{\rm residual}$ depends on the split only through the difference. Integrating out common time removes interference between different totals. Equivalently use the direct integral of this normalized relative-time POVM. Common time translation makes no change. The sign convention reverses u if both Fourier conventions are reversed. This observation assumes additive free output energies and fixed phase conventions for the two continua. It supplies neither a self-adjoint absolute time on a half-line of energy nor the duration of the interaction.

One can first project coherently onto the allowed interval and exclusive label, then use this time measurement. An exact readout of e before the Fourier test generally destroys the needed coherence. The final time analyzer may itself exchange energy. The payment refers to the state **before** that analyzer.

## A time gate gives a uniform bound

Count a report only for $|u|\le R$. The concentration effect $F_x$ is the Fourier restriction to the gate followed by its adjoint. Its kernel is $\sin(R(e-e'))/(\pi(e-e'))$ with diagonal $R/\pi$. This positive contraction has

$$
\operatorname{Tr}F_x=\frac{R|I_x|}{\pi}\le M,\qquad
M=\frac{LR}{\pi}
=\frac{\text{physical energy width}\,\times\,\text{full physical time window}}{2\pi\hbar}.
$$

For the trace take the squared Hilbert–Schmidt norm of the restricted Fourier transform. This is the standard [time-bandwidth count](width-protocol.md). The effect generally has infinite rank.

On the output use $F_x\oplus(-F_x)$ for the two labels and zero on blanks. Its squared Hilbert–Schmidt norm is $2\operatorname{Tr}(F_x^2)\le2M$. Compressing through the interaction cannot increase this norm. Insert it into the [30J proof](room-proof.md#proof) in place of the rank estimate. The input calculation is unchanged. For mean score $\bar S_R$ with outside reports scored zero,

$$
|\bar S_R|^2 \le \frac{4\pi^2(2+W)}{3D} M ,
\qquad W=.75 .
$$

A multiplicity of g independent channels per label per split, with the same relative-time gate on each, multiplies the right side by g. No conclusion about an unspecified joint time instrument follows from the band width alone. Even with arbitrary input clocks in the specified span, a fixed positive gated advantage requires M at least proportional to D. The universal bound may be loose.

## Sufficiency and an alternative moment bound

With zero extension, finite second moment requires a square-integrable weak derivative and zero traces at the two ends. For any linear combination of the first k sine modes, Plancherel gives

$$
\int u^2 |\widehat\psi_x(u)|^2du
=\int|\psi'_x(e)|^2de
\le (k\pi/L)^2\|\psi_x\|^2 .
$$

A rectangular amplitude sharply truncated at both edges would have infinite second moment. A phase ramp preserves the energy distribution and translates the relative time. Therefore a moment about the gate center must include any such displacement.

Sum over labels, integrate over x and average the inputs. Count blanks as zero weight. By Markov's inequality the fraction of reports outside the window is at most $(k/M)^2$. It bounds the possible drop of the signed score, irrespective of interference between the k modes. For $0<s<H=.110258853821\ldots$ choose an ungated score strictly between s and H by [30I](comb-proof.md). That construction needs $k=O(D)$, with any fixed positive error allowance. Choose M a sufficiently large constant times k to keep the gated score above s. Thus the least product M is of order D in this model.

Conversely define $U^2$ as the unconditional second moment of u, assigning zero to blanks before gating. Suppose the ungated mean score is at least s. For $R=U\sqrt{2/s}$ at most $s/2$ of the mass is outside, so $\bar S_R\ge s/2$. Substitution gives

$$
\frac{LU}{\pi}\ge
\frac{3D s^{5/2}}{16\sqrt{2}\,\pi^2(2+W)} .
$$

Here $U=0$ is incompatible with positive accepted mass for the continuous Fourier readout. An infinite U satisfies the lower bound trivially. The sine construction gives $LU/\pi\le k$ and hence matching growth in D. This is a bound about a fixed time origin. Recentring each wave by a hidden, trial-specific amount would change the instrument.

## The same calibrated gate on two devices

Set $D=16384$, $L=.02$, $R=100\pi$, hence $M=2$ and the time half-window is $50\tau$. For the one-channel null the bound on the signed mean is .06646464 rounded up. In the alternative use the 65,536-site 30I device with a separate internal register for the pair and **the same** normalized first sine function for every accepted output. This uses at most 32,768 channels per label per split. The gate acts trivially on the register. It multiplies both accepted probabilities by the same probability G. It would be incorrect to assume this factorization for arbitrary coherent combinations of different sine functions.

With $w=Lu$ the normalized unit-interval first-mode amplitude is $\sqrt{\pi}(1+e^{-iw})/(\pi^2-w^2)$ with removable singularities. For $|w|\ge2\pi$, $w^2-\pi^2\ge 3w^2/4$. Thus

$$
1-G\le 2\int_{2\pi}^{\infty}\frac{4\pi}{(3w^2/4)^2}\,dw
=\frac{8\pi}{3(2\pi)^3(3/4)^2}.
$$

This certifies $G>.93995$. The numerical value is .97009405. Multiply the analytic lower bound by the [30I guarantee](comb-proof.md#uniform-bound-and-limiting-cases) at the chosen n and D to get a gated mean above .10337339. The clock size and channel count describe a mathematical design. No device with this many calibrated interactions has been demonstrated here.

For $N=65536$ independent trials and cutoff $m=5500$, use the null bound plus .003 as p and the alternative guarantee minus .003 as q. Hoeffding gives size at most $\exp(-(m-Np)^2/(2N))<.00106$ and miss probability at most $\exp(-(Nq-m+1)^2/(2N))<.000139$. The sole planned test uses all launches. [Trial data](width-cost.csv) include synthetic two-endpoint score draws at the adverse means with seed 3001101. They do not establish the bound.

## Independent checks and controls

[Code](width.py) integrates the Fourier amplitudes of sine modes in the time gate using shifted sinc functions. A separate double quadrature in energy uses the concentration kernel. It checks the full matrix, including off-diagonal terms. The largest discrepancy or normalization error is below $10^{-13}$ over [36 mode and gate settings](width-data.csv) including the withheld cases. Changing the quadrature order from 128 to 256 changes elements by less than $2\times10^{-14}$. Small negative minimum eigenvalues near machine precision are numerical roundoff. The trace is bounded by M. The derivative Gram matrix confirms the second moments. The coherent column uses coefficients $e^{.3i(j-1)}/\sqrt k$. The mixture drops their cross terms. These are checks of the **outgoing states**, separate from the analytic input score estimate.

[Width controls](width-control.csv) instead integrate directly with energies $5+e$ and $1.375-e$ at total 6.375. Increasing the window by ten while narrowing the band by ten preserves the ideal fraction. Holding the window fixed lowers the single-envelope pass probability from .97009 to .16111. A phase ramp $e^{6\pi i e/L}$ keeps the energy density fixed and lowers .97009 to .00108. [Erasure control](width-erase.csv) checks the forbidden many-to-one map by its singular value.
