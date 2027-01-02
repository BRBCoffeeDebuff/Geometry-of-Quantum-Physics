# 92K · Add the two error rates

[Index](README.md) · [Prior work and test design](freshplus-protocol.md) · [Program](freshplus.py) · [Data](freshplus-data.csv) · [Boundaries](freshplus-edges.csv) · [Controls](freshplus-controls.csv) · [Power](freshplus-power.csv) · [Replay](README.md#replay)

**The trick is to ask the receiver the same question about a pulse whose phase we know.** Send a single photon in two matched paths. Sometimes secretly replace it by a fresh photon with equal, positive amplitudes. Leave the receiver's memory alone. Toss a second, independent coin to exchange the paths or leave them alone. Finally either reverse the second path or leave it alone. The receiver must guess that last fair choice. All switches are private.

Suppose the error rate is 3.94% on the original and 1% on the replacement. Even allowing all the receiver's memory to be correlated with the original, **at most 4.94% of the original pulse can occupy the minus port** of an ideal balanced mixer. Its signed fringe contrast in this basis is at least $1-2(.0494)=.9012$. These are simulated probabilities.

The exchange alone [failed](pathmirror.md). Replacement alone works less well at these same rates. Together they turn a question about an unknown measuring instrument into addition of two error rates.

![The exchange strengthens the worst case at equal scores. Missing records can still defeat a finite experiment.](freshplus.png)

## A sharp count of mistakes

Let $X$ exchange paths and $Z$ reverse the second. The eigenstates of $X$ are plus and minus. Write $x=\operatorname{tr}(X\rho_Q)=2\operatorname{Re}(\rho_Q)_{01}$ for the original path contrast, $d=2P-1$ for the signal decision contrast and $a=2Q-1$ for the replacement contrast. $P,Q$ are the respective success probabilities. The absolute coherence $2|(\rho_Q)_{01}|$ is at least $|x|$. Neither the phase nor the modulus is in general fully determined by one real projection.

The joint input is an arbitrary path qubit and memory. The private exchange averages it with its conjugate by $X$. In the plus and minus basis the diagonal blocks $\tau_+,\tau_-$ survive and the off-diagonal blocks cancel. We can reason as if the input has a classical sign $S$ with mean $x$. The reader retains the corresponding possibly quantum memory. On calibration trials its marginal memory is still $\tau_++\tau_-$. No switch record, environment or additional optical degree of freedom can reveal which test was used.

For either value of $S$, let $R$ be the sign indicating whether the reader would correctly decode a fresh fair reversal on a plus input given that memory. Its conditional distribution is a legitimate binary experiment. A minus input just interchanges the two equally likely questions, reversing the mean signed score. Consequently
$$
 \mathbb E S=x,\qquad \mathbb E R=a,\qquad \mathbb E(SR)=d.
$$
This is a representation of the three means. It does not require simultaneous outcomes for incompatible measurements. The four joint probabilities $(1+s x+r a+sr d)/4$ for $s,r=\pm1$ are nonnegative exactly when
$$
 \boxed{|a+d|-1\le x\le 1-|a-d|.}
$$
Equivalently, each incident minus must contribute an error to one of the two comparisons. For sharpness prepare sign $S$ and store $R$ as a classical instruction to report or invert the mixer output, with those four probabilities. This realizes every point in the interval including endpoints. No stronger inference about $x$ follows from these rates. A receiver with no memory and a fixed visibility would give $d=ax$ after exchange. Dividing by $a$ without that restriction is unsafe.

## Why replacement alone costs more

Let $A$ be the reader's mean signed answer operator, a Hermitian contraction. Only its odd part $H=(A-ZAZ)/2$ enters the two contrasts. In the path basis $H$ has off-diagonal blocks $W,W^\dagger$ and zero diagonal. Purify the initial state as $\psi=(u,v)$, extending the readout by identity. Then $d=\langle\psi,H\psi\rangle$ and
$$
 a=\operatorname{Re}\big(\langle u,Wu\rangle+\langle v,Wv\rangle\big)
   =\operatorname{Re}\langle X\psi,H\psi\rangle.
$$
The real inner products of the three vectors $\psi,X\psi,H\psi$ are $x,d,a$. The last length is at most one. Extend it to unit length with an extra orthogonal coordinate. Projecting the first two perpendicular to the third and applying Cauchy–Schwarz gives the exact interval
$$
 ad-\sqrt{(1-a^2)(1-d^2)}\ \le x\le\
 ad+\sqrt{(1-a^2)(1-d^2)} .
$$
Both endpoints occur with equatorial input at angle $\theta=\arccos a\ \pm\arccos d$ and analyzer at $\phi=\arccos a$. Mix that experiment equally with both angles negated, using a classical tag to set the analyzer. The imaginary marginal coherence vanishes, the real part gives $x=\cos\theta$, and the contrasts are $\cos\phi$ and $\cos(\theta-\phi)$. Mixing endpoint strategies fills the interval. At the example rates the lower bound is only .82535. An extreme case has $\theta=\pi/2,\phi=\pi/4$. Both contrasts are $1/\sqrt2$ with zero marginal coherence. The private swap drops the signal contrast to zero in that case. It need not improve the observed accuracy.

## Independent checks and scope

Run **python3 -B LocalExchange/freshplus.py**, seed 92011, in the [pinned environment](README.md#replay). [400 direct matrix tests](freshplus-data.csv) include memory dimensions through nine. [289 pairs of rates](freshplus-edges.csv) compare the two boundaries to explicit optical states and independent linear optimization of the four probabilities within $10^{-9}$. [Controls](freshplus-controls.csv) include throwing away the tag. If a switch leaks, a tagged source can invert selectively on signal trials and decode directly on replacements. Both scores can equal one with $x=0$.

The [registered comparison](freshplus-protocol.md) uses 50,000 independent launches per arm. Assign ambiguous optical answers fairly and missing logs as failures. Take one-sided .9975 binomial lower limits on each success less .001 in adverse calibrated bias. Reject $x\le .88$ only if $2(P_L+Q_L)-3>.88$. Risk is at most .005 conditional on those budgets. Include mode matching, replacement fidelity, swap balance, phase accuracy, timing, switch isolation, gate recovery and drift. Qualify these independently, allocating risk for estimated bounds. An actual single photon with fringe contrast .94 and symmetric visibility .98 gives the example rates. Classical wave intensities with the same response and a sampling rule also give them.

In [12,000 simulations per loss setting](freshplus-power.csv) the primary lower limit averaged .88957 with intact logs. Every intact run passed. Only 74.4% passed at .2% missing, with Monte Carlo standard error .40 percentage points. The plain design would never have cleared the target in these runs. All are forecasts.

**Decision.** The sharp swapped comparison uses two observed probabilities and elementary signs. It works with arbitrary correlations in the initial memory, but assumes access to a matched single photon in two path modes and a reliable replacement. The comparison does not explain how photons or countable records arise.
