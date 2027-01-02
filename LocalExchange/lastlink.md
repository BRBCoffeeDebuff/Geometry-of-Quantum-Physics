# 86A · A full store can still feed the detector

[Index](README.md) · [Prior work and test design](lastlink-protocol.md) · [Program](lastlink.py) · [Data](lastlink-data.csv) · [Flow](lastlink-flow.csv) · [Step checks](lastlink-trials.csv) · [Replay](README.md#replay)

Imagine an incoming wave, a charged store and an empty detector pad. The wave disappears, the pad fills and the store stays exactly half full. Could the store have supplied everything entering the pad?

**Yes, if the source replaces what the store gives up as fast as it leaves.** The store has zero net debit. Every mode has the same amplitude and phase in a second experiment where the store is disconnected. A phase change half way through separates the two. Both experiments are possible with ordinary linear waves.

![Identical mode energies throughout the sweep and different responses to the phase of the store](lastlink.png)

A phase-sensitive hologram can record what the field did on this preparation. To infer a particular current from those data we need a coupling model or extra preparations. Measuring the controls themselves would also supply new information.

## Accounting and construction

Take source $S$, charged store $B$, pad $D$ in that order. In a frame rotating at a common angular frequency $\omega$, let $a$ start as $(1,1,0)/\sqrt2$. With initial action $N$, the bare energies are $\omega N|a_i|^2$. Use a dimensionless angle $t$ from 0 to $F=\pi/2$. One angular unit per unit time is understood. For any other common clock multiply the following generator by the angular rate. This also permits switching off smoothly at the ends.

$$
i a'=H_\lambda a,\qquad H_\lambda=iA_\lambda,\quad
A_\lambda=\begin{pmatrix}
0&-\lambda\sin t&\lambda-1\\
\lambda\sin t&0&-\lambda\cos t\\
1-\lambda&\lambda\cos t&0
\end{pmatrix}.
$$

Skew symmetry preserves the norm. Direct substitution and uniqueness give $a=(\cos t,1,\sin t)/\sqrt2$ at **every** $\lambda$. The case $\lambda=1$ is Chen and Muga's Protocol 1 with $\epsilon=\pi/4$ up to fixed basis phases. The case $\lambda=0$ couples only source to pad. All bare energies balance. Both $\langle H\rangle$ and $\langle H'\rangle$ vanish for this real wave. The latter is the explicit drive power in these units. Hardware power and work to prepare, repeat or read the experiment require separate accounting.

The eigenvalues are $0,\pm\sqrt{\lambda^2+(1-\lambda)^2}$. At 0 and 1 even instantaneous coupling spectroscopy **on this state** gives the same weights $(1/4,1/2,1/4)$ in increasing eigenvalue order, by zero mean and $\|H a\|^2=1/2$. This does not include measuring eigenvectors or applying the unknown map to other inputs.

For the stipulated pairwise links, expand the derivative of $|a_i|^2$ as a sum of antisymmetric currents $J_{i\leftarrow k}=2\operatorname{Re}(a_i^* A_{ik}a_k)$. In fractions of initial action per unit angle,

$$
J_{B\leftarrow S}=J_{D\leftarrow B}=\lambda\sin t\cos t,\qquad
J_{D\leftarrow S}=(1-\lambda)\sin t\cos t.
$$

Each integrates to half its coefficient. At $\lambda=1.25$ the direct contribution is negative. These are signed energy transfers after multiplication by $\omega N$, with the specified decomposition into modes and couplings. A single excitation has the same probability currents. Assigning it a definite itinerary would need a further rule.

## An intervention and its limits

Write $R(t)=\exp(t A_0)$. Conjugating $A_1(0)$ by $R(t)$ gives $A_1(t)$. In that rotating frame the generator is the constant $\lambda(A_1(0)-A_0)$, a rotation fixing the initial vector with angular speed $\sqrt2|\lambda|$. After a phase shift $\phi$ on $B$ at time $u$, the frame vector is $(1,e^{i\phi},0)/\sqrt2$. Its symmetric component is fixed and its antisymmetric component rotates toward the third axis. Project the result onto the first axis in this frame at $F$ to get

$$
q_D=\tfrac12[1-\sin^2(\phi/2)\sin^2(\sqrt2\lambda(F-u))].
$$

A halfway sign change gives **0.5000 vs 0.09858** for direct vs replenished. The held-out quarter turn at one third gives 0.5000 vs 0.25201. Starting with the store empty, leaving the source unchanged, gives 0.5000 vs 0.01943 in the original units. Zero input or zero coupling gives zero. Doubling both input amplitudes makes the baseline pad energy four times larger. Neither model fixes a unit.

The exact rotating-frame solution agrees with DOP853 within $2\times10^{-12}$ on the tested final vectors. The frozen midpoint rotation initially missed the $10^{-7}$ target at 2,048 total steps ($1.08\times10^{-7}$ worst error). At 4,096 the error fell to $2.70\times10^{-8}$. The step table retains both. Baseline currents use Simpson integration on 401 samples, within $10^{-10}$ of the integrals. The three base columns in the data always refer to the unperturbed run. Deterministic, no sampling uncertainty.

**Bench comparison.** Measure integrated powers in three calibrated resonant modes on fresh pulses, compare phase to a common reference, then reverse the store sign with the same input. Calibrate the prepared ratio and phase, modulator leakage, timing and loss independently using bypasses and known injections. Require their combined worst error in final pad fraction below 0.04. For an alternative repeated single-excitation realization under the same linear transformation, classify above 0.30 as direct and below as through the store, leaving equality undecided. With 160 independent binary trials and at least 0.16 margin the wrong tail is at most $\exp(-2\cdot160\cdot0.16^2)<0.00028$ per candidate. Count missing records adversely or leave the result open. Only this flip is primary. Reject a candidate on its wrong side, allowing both to fail separate calibrated power checks. A continuous wave needs instrumental uncertainty bounds in place of counting error.

This separates two implementations. It identifies neither a microscopic irreversible record nor a universal difference from quantum optics. The source is the sole **net** supplier in both. Next ask which additional choice, if any, makes a minimum-distance rule pick one current.
