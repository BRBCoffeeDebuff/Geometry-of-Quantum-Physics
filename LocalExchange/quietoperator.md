# 71X · When interference hides a meter error

[Index](README.md) · [Prior work and test design](quietoperator-protocol.md) · [Program](quietoperator.py) · [Data](quietoperator-data.csv) · [Angle scan](quietoperator-curve.csv) · [Trials](quietoperator-trials.csv) · [Replay](README.md#replay)

**The meter can be wrong even when the comparison reads exactly zero.** A wave with a definite phase between two energies can interfere inside the meter. Attenuating the wave on the way in changes this interference. A slightly tilted meter can even make our proposed square negative. We can remove the offending interference by varying the delay between source and meter, provided the delays really scramble phases between different energies.

![The coherent curve has two zeros and dips below zero. The stationary curve has just one zero in this range.](quietoperator.png)

The negative result concerns [the generalization of 71W](subsets.md) to coherent inputs. The independent list calculation remains valid on its stated domain. No detector needs to adapt to the switch for this failure.

## What the three readings measure

Let $\rho$ be the common input after any common loss. Fix $H_0\ge0$ with units of energy, $A=e^{-sH_0}$ and $D=\sqrt A$ with $s$ in inverse energy. On optical modes $H_0=J_0\sum_i\omega_i N_i$. Suppose a quiet event in setting $q$ maps the state to $D^q\rho D^q$, **without normalization**. A vacuum projection on the reflected ports of a splitter with amplitude transmission $e^{-qsJ_0\omega_i/2}$ does exactly this. This assumes quantum amplitudes, mode control and a trusted instrument. Matching the probability of silence alone need not implement that state change.

Let the same positive operator valued measure $M(dy)$ report $y\ge0$ in all settings. Set $b(y)=e^{-sy}$, $B=\int b\,dM$, $C=\int b^2\,dM$. There is no assumption of additive response or diagonality. From the three unconditional means, with the randomization and centering in 71W,

$$
R=4\mathbb E Z=\operatorname{Tr}\rho(C-2DBD+A^2).
$$

A common independent dark veto multiplies the right side by its survival probability, taken as one below. Standard noise-operator theory instead gives the following nonnegative quantity for the transformed reading.

$$
F=\operatorname{Tr}\rho\left[C-B^2+(B-A)^2\right]
=\|(\widehat b W-WA)\sqrt{\rho}\|_{\rm HS}^2.
$$

Here $W$ is an isometry into a measurement dilation and $\widehat b$ multiplies the outcome by its transformed value. Expand the square with $B=W^\dagger\widehat b W$, $C=W^\dagger\widehat b^2 W$. This is a distance in a space of operators, using the sum of squared matrix entries in orthonormal bases. It has no spacetime interpretation. Subtracting gives

$$
R-F=\operatorname{Tr}\rho[D,[D,B]].
$$

It vanishes if $\rho$ or $B$ commutes with $H_0$. For stationary probes with discrete energies, one may first read energy without changing the unconditioned input. The ordinary mean square of the ensuing two readings in exponential coordinates is exactly $F$. For arbitrary coherent probes a noise-operator square alone has known limitations, discussed in [the literature screen](quietoperator-protocol.md).

## Two exact failures

Take $A=\operatorname{diag}(1,1/4)$, $\psi=(1,1)/\sqrt2$. Rotate the two sharp meter eigenvectors by $\theta$ with the first vector $(\cos\theta,\sin\theta)$ and keep their reading labels fixed. Setting $t=\tan\theta$, direct multiplication gives

$$
F=\frac{9t^2}{16(1+t^2)},\qquad
R=\frac{9t^2+3t}{16(1+t^2)}.
$$

* At $t=-1/3$ the score is exactly zero and $F=0.05625$. Preparing either reference level separately would give a wrong label with probability 10%.
* At $t=-1/6$ the mean score is $-0.00380068$. A classical mean square cannot give this answer.

A measurement mixing vacuum with one photon needs a phase reference. The effect survives without mixing different numbers. Use a single photon in two modes with energies in ratio $1:3$, $A=\operatorname{diag}(1/2,1/8)$. This scales both $R$ and $F$ by $1/4$. A random common optical phase acts identically on the two components, leaving the false zero unchanged. A driven frequency mixer can supply the relative reference.

## What fixes it and what zero would certify

An equal mixture of the two levels removes the linear term in $t$. For the two-color test, take a base angular frequency $\Omega$ and delays $2\pi j/(k\Omega)$ for $0\le j<k$. The off-diagonal entry acquires a sum of roots of unity with index two. Both $k=4$ and $32$ cancel it. The score becomes $0.003515625$ at the false zero. A grid that aliases a relevant difference, degenerate frequencies, uncertain clocks and continuous spectra require separate treatment. No dephasing inside an exactly degenerate subspace is needed.

For a stationary **faithful** input on a specified space, zero implies $\widehat b W=WA$ there, since $\sqrt{\rho}$ has dense range and both sides are bounded. Polynomial approximation and the spectral theorem give $W^\dagger 1_S(\widehat b)W=1_S(A)$ for every Borel set $S$. Inverting the exponential fixes the energy probabilities for **every** input on the space. This argument assumes a common meter and, for a restricted probe space, invariance under $A$. It does not determine the state left behind. With only the lowest level occupied a meter always reporting the lowest level also passes. The support assumption is essential.

## Numerical and experimental status

The program propagates amplitudes, counts failed filters separately and compares a direct distribution, a dilation norm and operator traces to $10^{-10}$. It includes unsharp effects and degeneracy. Multinomial sampling at both sizes passed the registered diagnostic with seed 71024. At two million launches the negative case gave −0.003406 with standard error 0.000332. The smaller 20,000-launch estimate even had the wrong sign. Sampling precision matters.

Under absolute mean bias .0003, a threshold below −.0019 gives a one-sided false rejection bound $3.58\times10^{-5}$ for all nonnegative means and a miss bound $3.55\times10^{-5}$ for this one alternative by Hoeffding. No secondary tests are used for that decision. Calibrate on reference levels and superpositions with both real and imaginary relative amplitudes. Measure the quiet branch trace and complex coherence, including dark and missed events, independently of the meter under test. A total variation uncertainty $\epsilon$ in the joint setting and record probabilities costs at most $\epsilon$ in mean. The tight bias budget is hypothetical. These simulations and the ordinary quantum calculation disprove universal positivity. They give no evidence for a new law of light.
