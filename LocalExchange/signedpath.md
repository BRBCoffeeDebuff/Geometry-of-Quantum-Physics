# 74A · A forward reference for a stored change

[Index](README.md) · [Prior work and test design](signedpath-protocol.md) · [Program](signedpath.py) · [Data](signedpath-data.csv) · [Noise](signedpath-noise.csv) · [Random channels](signedpath-random.csv) · [Angles](signedpath-angles.csv) · [Refinement](signedpath-refine.csv) · [Power](signedpath-power.csv) · [Trials](signedpath-trials.csv) · [Replay](README.md#replay)

The same stored turn can change a later meter or go completely unused. [Reversing the first stage](echoangle.md) gave identical results in those cases. Here we can distinguish them by running forward.

**Give the second stage two kinds of input.** On some trials turn the first divider as usual, choosing the direction by a coin toss. On the others, leave the first control alone. Make a reference signal by adding or subtracting a copy of the wave weighted by its first imbalance. Keep the sign and multiply it by the final reading. This second experiment measures what the intended turn would have done at the meter.

The two equal-echo devices give contrasts of zero and .26092 in the examples. Mixing the paths farther downstream can also change the final reading. The forward reference follows the same mixing and gives zero contrast in that control.

![Two first-stage controls with the same echo differ at the meter when the store is active. The right graph compares the minimum squared label with an independent optimization.](signedpath.png)

A copy here means an **arm of one interferometer**. A coherent implementation splits the amplitude. There is no second copy of an unknown quantum state. The test needs a calibrated operation on the accessible paths, independent fresh trials, and the same downstream device on both types of trial. No inverse of a hidden register is required. A nonzero contrast establishes failure of a particular calibration. A changed gain can cause it too.

## What the forward reference measures

At the comparison surface let $A$ be the first imbalance with $\|A\|=L>0$. Let $\rho$ be the balanced state there, possibly entangled with a memory. Write $A$ for the observable extended by identity on that memory. Use the same channel $\Phi_s$ from this surface to the last meter $B$ on each run. Memory dependence is allowed through the full state. Define the linear functional $b_s(X)=\operatorname{tr}(B\Phi_s(X))$. The reference we want is
$$
 J_s=b_s\big((A\rho+\rho A)/2\big).
$$

For an actual first tilt giving $\rho_r$, the difference of its slope and $J_s$ is
$$
 b_s(\rho'_0)-J_s=b_s\big(\rho'_0-(A\rho+\rho A)/2\big).
$$
Thus we see precisely the part of the departure that reaches this meter. With pure input and a unitary second stage this is $\operatorname{Re}\langle B U_s\psi,U_s e_r\rangle$ in [73Y, Eq. (1)](ordertrace.md#the-component-measured-by-phase-history). Measuring $AB$ at the exit would replace this test by a different one if the second stage changes $A$. In the rerouting example the reference gives .5, while the exit product gives .86603.

**Finite comparison.** Suppose $A^2=I$ and its mean is zero. The intended first tilt has amplitudes $(\cos(h/2)I\pm\sin(h/2)A)\psi$ at opposite offsets. These have unit norm. Subtracting the two density matrices gives $\sin h\,(A\rho+\rho A)$, also valid for the corresponding mixed-state filters. For any actual family compare

$$
 D_h(s)=\frac{b_s(\rho_h)-b_s(\rho_{-h})}{2\sin h}-J_s .
$$

The intended law gives zero exactly, even for fixed $h$. A nonzero value identifies the part of this *finite* difference reaching $B$. It tends to the slope discrepancy as $h\to0$. Without a model of the control one finite difference cannot certify a derivative. The active example gives .26092 at $h=\pi/4$ and .29735 in the limit at $s=\pi/3$. These are distinct hypotheses.

## Exact signed update for any bounded spectrum

Use the three transfer operators
$$
 K_\pm=(I\pm A/L)/2,\qquad
 K_0=(I-A^2/L^2)^{1/2}/\sqrt{2}.
$$
Their squared operators sum to identity. Assign labels $w=+L,-L,0$ respectively. The unnormalized updates satisfy
$$
 \sum_j w_j K_j\rho K_j^\dagger=(A\rho+\rho A)/2 .
$$

Thus $\mathbb E[wB]=J_s$ when the downstream apparatus has no extra access to the flag. The difference cancels the two squared terms in the expansion. Every zero is retained. This is an exact correlation protocol, a subject with extensive [prior work](signedpath-protocol.md). For $A^2=L^2 I$ it is just a two-outcome projective measurement. For general spectra a fully resolving projective measurement can destroy needed coherences. For instance with eigenvalues 0 and 1, an equal real superposition and a final Pauli $X$ readout, the reference gives $1/2$ but full initial resolution gives zero.

A physical dilation first places amplitudes $I/\sqrt2,A/(\sqrt2 L),(I-A^2/L^2)^{1/2}/\sqrt2$ on three arms and then mixes the first two equally. This is an isometry. Its construction requires access to a coherent function of $A$. An ordinary absorbing energy meter followed by a software weight does not implement it. The label has units of the imbalance and $wB$ units of its product with the final reading. The examples use dimensionless calibrated units.

## Least possible label noise at the smallest cap

Assume finite dimension, both $+L$ and $-L$ eigenvalues, and a finite instrument on the signal. Require the signed update above for **all inputs and all later tests**. Among all such instruments the smallest possible bound on $|w|$ is $L$. At that bound the three-arm instrument attains, simultaneously on every input,

$$
 \mathbb E w^2\ \ge\ \frac{L^2+\operatorname{tr}(\rho A^2)}{2}. \tag{1}
$$

This is an operator lower bound on the second moment of the label. The mean of $w$ is fixed, so it minimizes its variance too. It also applies directly to the second moment of $wB$ for a binary $B=\pm1$. There is no such assertion for an arbitrary correlated final amplitude.

**Proof.** On a unit eigenvector $u$ at $+L$, the mean must be $L$ by taking the trace. This forces the cap and, at that cap, forces the label $+L$ with certainty. Furthermore the conditional output is $|u\rangle\langle u|$ since the signed update there is $L|u\rangle\langle u|$. Refine each instrument outcome into Kraus operators $M_i$ with its original label. On the positive group $M_i u=c_i u$ with $\sum |c_i|^2=1$. The other groups annihilate $u$.

Apply the signed map to $|v\rangle\langle u|$ for arbitrary $v$, using linearity from density matrices. It gives
$$
 \sum_{i:w_i=L}\overline{c_i}\,M_i v=(I+A/L)v/2.
$$
Cauchy–Schwarz therefore forces the probability of the positive label on $v$ to be at least $\|(I+A/L)v/2\|^2$. The negative eigenvector similarly forces the negative group probability to be at least $\|(I-A/L)v/2\|^2$. Multiply both by $L^2$ and add. Other labels can only contribute nonnegative terms. This proves (1) on all pure vectors and hence all states. The displayed instrument attains both inequalities.

The cap matters. Set $L=1$, take any $k>0$ and use $(kI\pm A)/\sqrt{2(1+k^2)}$ with labels $\pm(1+k^2)/(2k)$ and the remaining operator $\sqrt{(I-A^2)/(1+k^2)}$ with label zero. The signed map is unchanged. At $k=1/2$ the cap is 1.25 and the second moment on a zero eigenvector falls from .5 to .3125. The cost at the spectrum ends rises to 1.5625. Dropping the hard bound invalidates the proposed universal minimum.

## Checks and decision

The [program](signedpath.py) compares direct matrix updates, coherent addition and projective early readout on 70 random models with a three-dimensional spectator and a discarded output. A separate linear program allows diagonal instruments on spectra $(-1,x,1)$ with five possible weights. Their Gram matrices must be positive. Relaxing positivity to tests on pairs of coordinates gives lower bounds on cost in this class. At 33 values of $x$ the fine relaxation already reaches (1). Coarser tests sometimes fall short. The general proof above does not rely on diagonality or these grids. Identities to $10^{-9}$, central slopes to $10^{-6}$, seed 74001.

For the binary path experiment, one independent pair of launches gives the score $\eta B_{\rm turn}/\sin h-w B_{\rm ref}$ with fair sign $\eta$ on the actual turn. Fix $h=\pi/4,\ s=\pi/3$ and $L=1$. Allow at most .006 total mean bias from separately calibrated first tilt, amplitudes, phase, losses and drift. Treat missed launches as zero and propagate their effect. Isolate the flag from the downstream device. Reject the zero contrast for a mean above $.006+2(1+1/\sin h)\sqrt{\log(1000)/(2n)}$. The 16,384-pair cutoff is .07611, giving one-sided size at most .001 and power at least .999 against .26092. Simulated values were .26337 when storage mattered, .00670 when it did not and .01281 with rerouting alone. The smaller comparison and other controls are descriptive.

**Decision.** Conditional forward measurement with a sharp bound on label noise. This tests the action of a stored change on a particular future meter. A zero can miss unused storage and any contribution orthogonal to that measurement. When the second stage preserves $A$, reading the exit product directly is simpler. No discrete amount of action follows from the discrete labels of a designed instrument. The larger question is whether one finite phase comparison can constrain the amount without a model of several consecutive controls.
