# 73Y · The direction of a difference between two histories

[Index](README.md) · [Prior work and test design](ordertrace-protocol.md) · [Program](ordertrace.py) · [Data](ordertrace-data.csv) · [Angles](ordertrace-angles.csv) · [Refinement](ordertrace-refine.csv) · [Random cases](ordertrace-random.csv) · [Power](ordertrace-power.csv) · [Trials](ordertrace-trials.csv) · [Replay](README.md#replay)

Put a phase shifter just before the second divider. Compare it with the same phase shift applied just afterward. Bring the two histories together. The difference port tells us how much their outgoing waves disagree. To learn **which way that disagreement changes the reading**, turn the reference by a quarter-cycle and record the meter as well.

In two devices the difference port lights on exactly 3.349% of trials. The signed readings are $-.1830$ and $+.0670$. Knowing the distance between histories did not give its direction relative to the measurement.

![The two changes have exactly coincident difference probabilities. At the marked test setting the quarter-cycle results have different signs.](ordertrace.png)

**An important failure.** The [shared hidden sign](mixedfork.md#two-failures-of-the-response-interpretation) changes a response from .9375 to .75. It leaves both phase comparisons silent. It acts inside each half and respects the phase shift perfectly. To use a dark output as a certificate one must also check how the whole state, including any stored record, responds to the tilts. Matching the energy probabilities to first order is insufficient.

## Setup and observable

Use the four nonnegative readings of [73X](mixedfork.md). Let $A$ be the difference of the two half totals, $D,E$ the imbalances within the left and right halves, $B=D+E,\ C=D-E$. Use bounded commuting observables in the same specified unit. All operators may act on a larger space with auxiliary memory. At the common comparison surface use a pure state $\psi$ including that memory. Assume an upstream tilt prepares $\psi_r$ with $\psi_0=\psi$, followed by a downstream unitary $U_s$ with $U_0=I$ independent of $r$. Fixed propagation can be absorbed into this description **if** the port observables and controls are transported consistently. Use differentiable vectors and bounded norm derivatives here. The mixed response is $M=\partial_s\partial_r\langle B\rangle_{0,0}$.

A phase plate implements $P_\phi=\exp(i\phi A)$ on the same degrees of freedom on both sides. The apparatus must realize the indicated generator. Sending a phase through a time-dependent dispersive element can change this identification. With the controls coherent, prepare two arms in the order

$$
 f=P_\phi U_s\psi,\qquad g=U_sP_\phi\psi,\qquad
 (|0\rangle f+|1\rangle g)/\sqrt2 .
$$

No backwards propagation in time is necessary. A path selects which plate is active. Read the reference in the difference basis or in the Pauli $Y$ basis and retain every registered $B$. The difference probability and signed expectation are respectively

$$
 p_-=\|g-f\|^2/4,\qquad J(s,\phi)=\mathbb E[YB]=\operatorname{Im}\langle f|B|g\rangle .
$$

These are conventional interferometry formulas. Exchanging the arm labels reverses the sign of $J$. Leakage of arm information to a separate environment reduces the interference. Treat it as a calibration error unless it is part of the modeled state.

## The component measured by phase history

Set $y=U_s\psi$ and $d_s=(U_sA-AU_s)\psi$. Differentiating the two arms at zero phase gives

$$
 F(s)=\partial_\phi J(s,0)=\operatorname{Re}\langle By,d_s\rangle,\qquad
 \lim_{\phi\to0} 4p_-/\phi^2=\|d_s\|^2 .
$$

The norm bounds $|F(s)|$ after multiplication by $\sqrt{\langle B^2\rangle_{0,s}}$. The projection is all that enters this particular reading. Even a nonzero norm can have zero projection.

Write $K=U'_0$ with $K^\dagger=-K$. Define the tangent errors $e_r=2\psi'_0-A\psi$, $e_s=2K\psi-C\psi$ in the local coordinates of 73X. Choose parallel phase conventions at the origin to remove arbitrary common phases. The target relations with zero errors refer to balanced means, including $\langle A\rangle=\langle C\rangle=0$. At finite second tilt there is an exact identity

$$
 \partial_r\langle B\rangle_{0,s}-\langle AB\rangle_{0,s}
 = F(s)+\operatorname{Re}\langle By,U_s e_r\rangle . \tag{1}
$$

Indeed the derivative is $2\operatorname{Re}\langle By,U_s\psi'_0\rangle$. Substitute $2\psi'_0=A\psi+e_r$ and subtract the measured product. Differentiating once more gives

$$
 M-\langle ABC\rangle =
 \underbrace{\operatorname{Re}\langle B\psi,[K,A]\psi\rangle}_{F'(0)}
 +\operatorname{Re}\langle AB\psi,e_s\rangle
 +\operatorname{Re}\langle [B,K]\psi,e_r\rangle . \tag{2}
$$

For the last term, differentiating the bra contributes $-KB$ and differentiating the ket contributes $BK$. The signs are fixed by our arm order. No factorization of observed probabilities is needed. Replace each inner product by the product of norms for an error budget. In particular $[K,A]\psi=0$ and exact **full** tilt tangents suffice for the cubic comparison even in a state entangled with a memory. They need not imply statistical independence. They also do not by themselves establish the other two moment equalities or the ceiling in 73X.

If $A^2=I$ on the relevant space, $P_\phi=I\cos\phi+iA\sin\phi$. At $\pi/4$, $F(s)=2J(s,\pi/4)$ **provided** the term $\operatorname{Im}\langle AU_s\psi,B U_s A\psi\rangle$ vanishes. This holds in the real example below. More generally $F(s)=J(s,\pi/4)-J(s,-\pi/4)$ in this two-valued case. The odd difference cancels the even term. The finite rule need not hold for a general spectrum.

## Two changes that have the same distance

Use a unit in four paths indexed by signs $\sigma,\tau$ for the two successive divisions. The multiplication operators $A,B,C$ are $\sigma,\tau,\sigma\tau$. Let $f_0$ have all components $1/2$ and put $a=A f_0,\ b=B f_0,\ c=C f_0$. These four directions are orthonormal. The first tilt rotates $f_0$ toward $a$ by $r/2$. The second rotates $f_0$ toward $c$ by $s/2$ and $a$ toward $b$ by $ks/2$. Here $s$ is an exponential rotation coordinate with the same derivative at zero as the earlier sine coordinate. The finite settings are specific to this implementation.

All $k$ have exact tilt tangents at balance. The ordinary division has $k=1$. Since $K a=kb/2$ and $A K f_0=b/2$, the response is $(1+k)/2$ while the direct cubic reading is one. Writing $\alpha=s/2$ gives

$$
 F(s)=\sin((1+k)\alpha)-\sin(2\alpha),\qquad
 p_-=\sin^2\phi\,\sin^2((k-1)s/4).
$$

Thus $k=0,2$ have identical mismatch for *every* $s,\phi$ but opposite errors $-1/2,+1/2$ in the mixed derivative. At $s=\pi/3,\phi=\pi/4$ the measured signed products have opposite signs too. These are controlled changes of a coherent device. An ordinary second divider acting solely inside the two halves commutes with $A$ and gives no mismatch.

## What the memory hid

Use the fractional amounts $t=.5,1.5$ with probabilities $.75,.25$ and a fair sign $H$. In each sector use the same four directions but multiply $A,B,C$ by $t$. Set $\lambda=1/\sqrt2$ at .5 only. Give the first rotation speed $(t+H\lambda)/2$ and the second speed $(t-H\lambda)/2$ on **both** its planes. Keep the sector labels in orthogonal coherent registers, then read only the four amounts. At the origin this realizes exactly the score and mixed-response comparison in 73X. Its finite exponential curves need not equal that note's linear probability curves.

The second stage commutes with $A$ for every $s$. Therefore every phase order comparison, even with arbitrary sequences of these same plates around the second stage, gives identical histories when total phase is fixed. The tilt errors on the full state both have squared norm $\mathbb E\lambda^2=3/8$. Their signs cancel in the observed single derivatives. They do not cancel in the mixed one. It is $\mathbb E[t(t^2-\lambda^2)]=.75$ instead of $\mathbb E t^3=.9375$. In (2) the upstream error term gives the entire difference. This is a counterexample to diagnosing all memory by phase order, even with indefinitely precise data.

## Checks and decision

The [program](ordertrace.py) evolves the controlled histories with matrix exponentials. It computes joint meter and reference probabilities, changes signs and steps, and compares differences with (1) and (2) separately. For 50 held-out complex devices a one-sided estimate $J(s,h)/h$ at $h=10^{-4}$ missed the $10^{-6}$ tolerance in 48 cases. The two-sided estimate had maximum absolute error below $4.7\times10^{-9}$. The real two-valued shortcut produced errors as large as .3605 on the general devices. This failure is retained in the [random table](ordertrace-random.csv). Analytic checks use $10^{-9}$, seed 73025.

To test the specified $k=0$ change against the ordinary divider, record both binary signs and average their product. Independently calibrate the phase signs, path visibility, alignment of the two $A$ controls, absence of additional inputs and drift. Assign zero to missed trials and include their possible effect in the mean bias. For 2,048 independent launches, reject the ordinary zero expectation below $-.005-2\sqrt{\log(1000)/(2n)}=-.08713$ under a .005 absolute mean bias bound. The predicted $-.18301$ gives size at most .001 and power at least .999 by Hoeffding. The simulated means were $-.16406$ and $-.01172$. The 256-launch run and other variants are descriptive. A null result here constrains a signed coherent contribution only.

The direct comparison is to measure the mixed slope and subtract the cubic average in (2). That is cheaper in hardware when all readings and both tilts are available. The phase test distinguishes disturbance of the half totals from a failure of the full tangent calibration. The common phase operation is useful for projecting one difference between histories. The physical action scale, a mechanism for one record and an extra time dimension do not follow. The next task is to test full tangent calibration without opening the memory.
