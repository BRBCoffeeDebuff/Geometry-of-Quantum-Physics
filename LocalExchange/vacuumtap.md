# 83Q · A weak sample of the bright beam replaces the energy check

[Index](README.md) · [Prior work and test design](vacuumtap-protocol.md) · [Program](vacuumtap.py) · [Data](vacuumtap-data.csv) · [Trials](vacuumtap-trials.csv) · [Sectors](vacuumtap-basis.csv) · [Finite](vacuumtap-finite.csv) · [Cutoff](vacuumtap-cutoff.csv) · [Wire](vacuumtap-examples.csv) · [Tap](vacuumtap-tap.csv) · [Replay](README.md#replay)

**Two settings with ordinary yes-or-no outcomes can test the source.** The change that matters is to look at both original beams on the **same** launch, on a random subset of attempts. Record whether each beam is empty. On the other attempts send the signal through the box, mix its output with the reference, and watch both exits. Look carefully for light at the exit intended to stay dark. Sample just a little of the light at the other exit.

Why sample that light? A source could alternate between completely empty launches and two carefully matched bright waves. They could cancel perfectly. The weak sample catches bright waves especially often. The right strength for that sample comes from the angle between two ways of asking whether a beam is empty.

![The test can separate entangled and separable preparations with calibrated detection. A weak or disconnected tap lets an ordinary mixture appear to pass.](vacuumtap.png)

With 100,000 launches in each setting, the proposed acceptance region would imply **at least 80.75%** of the original pair's weight in one pure state, while a separable pair meeting the same direct checks could reach **less than 78.00%**. These are calculated confidence limits under a specified local model. They need no estimate of the mean energy, entropy, photon-number cutoff or frequency of saturating bursts. They do require well-calibrated detectors, including on bright light.

This changes the access assumptions in [83P](mixedlimit.md). There the source checks used separate marginal data. Here we have local coincidence records on the two original modes. Each launch uses just one pair. There is no need to interfere different launches. The target is a finite entanglement and purity bound. The exact channel and the phases of the source remain unknown.

## Instrument and primary rule

Use one signal mode $A$ and reference mode $R$ per attempt. Independently choose between two settings on identical preparations. The channel in the second setting receives only $A$ and has private ancillary systems independent of the source. It returns $B$. It cannot read a source flag, reach $R$ or change the trial selection. Assume single-mode bosonic quantum mechanics, trusted mode matching and a calibrated passive splitter. In the matched example take $x=1/4$, $s=1/(1+x)=0.8$ and $\alpha=1-s=0.2$.

| Setting | Outcomes to record | Required counts out of 100,000 |
|---|---|---:|
| Direct on $R,A$ | Reference silent, signal clicks | At most 300 |
| Same direct setting | Reference clicks, signal silent | At most 300 |
| Same direct setting | Reference silent regardless of signal | 74,000 through 76,300 |
| Return through the channel | Click at $c=\sqrt{s}R-\sqrt\alpha B$ | At most 5 |
| Same return setting | Both $c$ and the tap on $d=\sqrt\alpha R+\sqrt s B$ silent | At least 84,300 |

Keep all attempts. Reject separability only if **all five** criteria pass. The counts define a prospective rule, chosen using design calculations. No data have been collected.

Assume independent local, number-diagonal detector responses per setting. On vacuum the false-click probability of each counter is at most $10^{-5}$. On every nonvacuum input both direct counters must click with probability at least 0.99, and the $c$ counter with probability at least 0.90. The tap must have no-click probability on $n$ photons at most $s^{n/2}$. For independent photon attenuation this requires effective efficiency at least $1-\sqrt{0.8}=0.10557281\ldots$ including the sampling splitter, losses and counter. Additional dark counts on the tap only lower the joint silence rate. The weak tap test needs its entire response envelope. A calibration at one photon alone would be inadequate without an independently justified detector law.

## A geometric proof

Use ideal vacuum projectors to define four quantities. The first three concern the original pair,

$$
p=\Pr(R=0),\qquad
\delta=\Pr(R=0,A\ne0),\qquad
\gamma=\Pr(R\ne0,A=0).
$$

Write $\epsilon=\Pr(c\ne0)$ in the other setting. The weighted probability of a dark $c$ is

$$
Q=\sum_{n\ge0}s^{n/2}\Pr(c=0,d=n).
$$

The last detector in the table is designed to help lower bound precisely this quantity.

**Claim.** Let $b=\sqrt\delta+\sqrt\epsilon$. Then

$$
\boxed{
\|\rho_{RA}\|_\infty\ \ge\
1-\left(\frac{b+\sqrt{b^2+4(1-Q)}}2\right)^2 .
}
$$

Clip the lower bound at zero. An upper bound on $b$ and a lower bound on $Q$ suffice. There is no assumed thermal spectrum or energy condition.

### 1. Pick one direction for everything left out

Purify $RA$ using $E$. The component at $R=A=0$ selects a vector in $E$, as in [83P](mixedlimit.md). Normalize that vector to $e$, choosing any unit vector if the component is zero. Write $W=I-|e\rangle\langle e|$ on $E$. Realize the device as an isometry from $A$ to $BF$ and call the resulting pure vector $\Psi$. Set $\psi=W\Psi$ and $q=\|\psi\|^2$. The weight $1-q$ along $e$ is at most the largest eigenvalue of $\rho_E$, which equals the largest eigenvalue of $\rho_{RA}$.

Let $P$ project onto vacuum in $R$ and $D$ onto vacuum in $c$, acting as identity on all unused systems. The joint vacuum in the original pair contributes nothing to $\psi$. Because the box preserves inner products and leaves $R,E$ alone,

$$
\|P\psi\|\le\sqrt\delta,\qquad
\|(I-D)\psi\|\le\sqrt\epsilon .
$$

Consequently $\|PD\psi\|\le b$ by writing $PD=P-P(I-D)$. This compares two possible projections mathematically. No sequential measurement of the same beam is required.

### 2. The angle tells us where to set the tap

In the sector of $n$ total photons of $R,B$, $P$ selects all $n$ in $B$. The projector $D$ selects all $n$ in $d$. Their unit vectors have overlap $(\sqrt{s})^n$, since each creation in $d$ contributes $\sqrt s$ to $B$. Thus for the positive operator

$$
M=\sum_{n\ge0}s^{n/2}|0,n\rangle_{cd}\langle0,n|
$$

we have $M^2=DPD$, hence $\|M\psi\|=\|PD\psi\|\le b$. The half power is important. A probability of missing all $n$ photons at the tap realizes an **amplitude** between the two projection directions. This is why the tap efficiency is $1-\sqrt s$.

As $M$ commutes with $W$ and $0\le M\le I$, Cauchy–Schwarz yields

$$
Q=\langle\Psi|M|\Psi\rangle\le 1-q+\sqrt q\, b .
$$

Solve the quadratic for $\sqrt q$ to obtain the claim. With $\delta=\epsilon=0$ one can say more. Since $s^{n/2}>0$ on every finite sector, $M\psi=0$ and $D\psi=\psi$ imply $\psi=0$. The original pair must be pure even without the tap at **exact** zero. Its finite-error replacement fails without some control of high sectors because these overlaps approach zero. This argument even works at balanced splitting with the extra joint vacuum check.

### 3. What could a separable source do?

For any separable input, $\rho_{RA}\le\rho_R\otimes I_A$, first for finite mixtures by the product inequality and then by norm closure. This is the largest-eigenvalue part of the [known spectral ordering](vacuumtap-protocol.md). The direct records nearly block-diagonalize $\rho_R$ across vacuum and nonvacuum. The off-diagonal block has norm at most

$$
\sqrt{(p-\delta)\gamma}+\sqrt{\delta(1-p-\gamma)}
\le\sqrt{h(1-h)},\qquad h=\delta+\gamma.
$$

Indeed split the purification into its $A=0$ and $A\ne0$ parts. Only terms within one such part survive the trace, and the off-diagonal norm of each is bounded by the product of the corresponding component lengths. The two diagonal blocks have norms at most $p$ and $1-p$. The largest eigenvalue of the resulting two-by-two comparison matrix is

$$
\tfrac12+\sqrt{(p-\tfrac12)^2+h(1-h)} .
$$

Maximize over the allowed interval of $p$ and use $h\le1/2$ for the increasing branch, otherwise use $1/4$ for the second term under the radical. This gives the separable ceiling.

## Calibration and statistical error

Use six one-sided Clopper–Pearson bounds with size $0.01/6$ each, two of them for the reference silent rate. The union bound needs no independence between different scores on the same attempt. Let $U(k),L(k)$ denote the upper and lower limits for $k$ successes out of 100,000. Each launch has to be independent with the same source and response. Under the stated calibration,

$$
\begin{aligned}
\delta,\gamma &\le U(300)/(0.99(1-10^{-5})),\\
(L(74000)-0.01)/0.99 &\le p\le U(76300)/(1-10^{-5}),\\
\epsilon &\le U(5)/0.90,\\
Q &\ge L(84300)-0.10\, U(5)/0.90.
\end{aligned}
$$

In the last line, a nonempty $c$ can contribute at most $0.10\epsilon$ to double silence, while the contribution with empty $c$ is at most $Q$. For the direct mismatches the specified ideal event produces the observed event with probability at least $0.99(1-10^{-5})$. Off-diagonal detector effects could invalidate these comparisons. The [worst passing counts](vacuumtap-data.csv) yield

| Quantity | Bound |
|---|---:|
| Either true mismatch | At most 0.003580 |
| True reference vacuum probability | 0.73324 through 0.76695 |
| Actual nonvacuum in $c$ | At most 0.000175 |
| Weighted mass $Q$ | At least 0.839579 |
| Largest source weight, using unrounded inputs | At least 0.807530 |
| Separable ceiling, using unrounded inputs | At most 0.779941 |

The six limits give size at most 1% **conditional on calibration**. Test the splitter and reference phase with independent coherent probes, bound false positives on vacuum, validate clicks and timing on independently characterized weak and intense pulses across supported modes, and check for blinding and recovery time. Any uncertainty in these guarantees needs an additional confidence allowance or stricter design limits. Survival of this test makes no claim about Bell locality or new physics.

## Ordinary predictions and attempts to fool the test

**Power.** For a number-matched squeezed pair with geometric ratio $x$, the [standard conjugator](darkprobe.md) leaves $c$ empty and $d$ thermal with mean $(1+x)/(1-x)$. Under independent photon sensitivities $z$ in the direct setting, effective tap efficiency $t$ and equal independent false-click probability $f$,

$$
P_{R,\rm silent}=\frac{(1-f)(1-x)}{1-x(1-z)},\quad
P_{\rm mismatch,\ each}=P_{R,\rm silent}
 -\frac{(1-f)^2(1-x)}{1-x(1-z)^2},\quad
P_{\rm both,\ return}=\frac{(1-f)^2}{1+t(1+x)/(1-x)} .
$$

At $z=0.99,t=0.106,f=10^{-5}$ the respective probabilities are 0.751872, 0.001868 and 0.849841. A binomial union bound gives at least 99.94% power for this specific ideal source, box and detector model. Raising the tap efficiency to 0.125 defeats the chosen cut on double silence. At $z=0.98$ the nominal mismatch rate is too high and the assumed sensitivity is lost. These are real limitations of this design. The sensitivity analyses are not additional discovery tests.

**A calibrated tap matters.** Prepare vacuum in both beams with probability 0.75. Otherwise prepare $A=|1\rangle$ and a coherent reference of mean $u$. Let the box read this classical flag and make the matching coherent $B$ with mean $u/x$ on the second branch, vacuum otherwise. This separable source has largest eigenvalue 0.75. Cancellation is exact. The only mismatch is $\delta=0.25e^{-u}$. With $u=8$ it is about $8.39\times10^{-5}$. An actual tap efficiency 0.005 would give double silence about 0.955, enough to produce a false claim under the wrong calibration. The required tap lowers that probability to 0.754. Disconnecting the tap entirely permits arbitrarily small mismatches at fixed impurity. This supplies a concrete failure of the finite inference from cancellation and direct agreement alone.

**A hidden classical wire matters.** Randomize the signal phase uniformly and send the phase value privately to the box. Ignoring the flag leaves the two-mode source separable and number-correlated. Undo the phase before applying the conjugator and all the honest statistics return. This violates the independent-device premise. With no wire the dephased pair through the usual conjugator has about 30.44% nonvacuum at $c$ for the primary setting.

## Independent checks and assessment

Run `python3 -B LocalExchange/vacuumtap.py` in the [recorded environment](README.md#replay), seed 8317. The [sector test](vacuumtap-basis.csv) compares exponentiated rotations to binomial amplitudes and the chosen tap weights. The [finite test](vacuumtap-finite.csv) forms random mixed sources and independent isometries, propagates their amplitudes and checks the two vector inequalities, the largest weight and the reference ceiling. The [cutoff table](vacuumtap-cutoff.csv) compares separate sums with the three closed-form probabilities through number 256 to $10^{-8}$. The [wire controls](vacuumtap-examples.csv) and [weak tap](vacuumtap-tap.csv) retain the deliberately invalid inferences. Other splitter ratios test the mathematics only.

The simplest direct alternative when simultaneous copies are available is still a pair of exchange measurements. This design exchanges that requirement for same-launch local access, trusted high-efficiency counters and a local return channel. It uses an angle between two measurement directions to choose a real attenuation. It takes the bosonic ladder and click law as inputs, leaving the origin of discrete action and irreversible individual events open.
