# 63F · A finite probe can keep the mark within the cap

[Index](README.md) · [Prior work and test design](shelf-protocol.md) · [Program](shelf.py) · [Data](shelf-data.csv) · [Inversions](shelf-swaps.csv) · [Peak checks](shelf-checks.csv) · [History](shelf-series.csv) · [Replay](README.md#replay)

The last rotation of the [three-state attempt](peak.md) briefly erased the detector's mark with probability above 70%. There is a way to avoid that failure. Give the probe **one more state at the same energy**. Rearrange the three marked directions while the mark is certainly up. Allow only a selected component of weight one quarter to visit the unmarked state. No fraction of that component can exceed its total weight.

For the two specified frequencies the ideal finite pulses below give perfect contrast, exact final restoration and at most 25% risk at every time. The time is **7.50268** including every pulse, compared with the zero-duration gate schedule's 4.75400. This is a sufficient construction. We have no proof that the extra direction is necessary.

![The unmarked fraction stays below the cap during each pulse. The overhead in orange shrinks as pulse strength and step count rise together](shelf.png)

## Four accessible directions

Use three states $|1,j\rangle$, $j=0,1,2$, with the bit set and probe in a degenerate ground space, and $|0,e\rangle$ with the bit down and probe at the midpoint energy $h$. Leave all other states uncoupled. Use $\hbar=1$ and measure time in units $1/\Delta$ for frequency separation $\Delta$. Subtract the set bit energy. The unmarked state has residual frequency $\delta=(h-d)/\Delta=\pm1/2$. The common interaction never needs to know this sign.

1. In the marked block apply the common three-dimensional rotation of [63E](peak.md#how-to-approach-the-limit), treating its old down direction as the new marked direction 2. With norm bound $M$, any such rotation fits in $\pi/M$ by choosing Hermitian eigenangles in $[-\pi,\pi]$.
2. Swap direction 2 with the empty unmarked state. Wait. Apply the **same** swap again. Set the wait so that the effective phase duration is exactly that of the intended free step.
3. Repeat, then do the final readout rotation wholly inside the marked block.

The common rotations compile the same pair of possible states with fixed coefficients before each run. The initial pair is identical. After the first phase the algorithm uses their predicted overlap to choose one unitary for both alternatives, without reading the mark or learning the sign. The only time the mark can be absent is inside step 2. The total norm squared in that pair is then $\eta$ under either alternative.

## Phase accounting for a known inversion

In the pair use $H_\pm=\delta P\pm G X$ with $P=|0,e\rangle\langle0,e|$. Use the [known opposite-sign pulses](shelf-protocol.md). For $G\ge1/4$ put
$$
R=\sqrt{G^2+1/16},\quad
\tau=\pi/R,\quad
t_1=\frac{\arccos[-1/(16G^2)]}{2R},\qquad t_2=\tau-t_1.
$$
Apply $+G$ for $t_1$ then $-G$ for $t_2$. To verify the swap, remove $\delta I/2$ within the pair. The remaining Hamiltonians are $\pm G X-\delta Z/2$. The imaginary diagonal term in the product of the two exponentials is proportional to $\sin(R\tau)=0$. Its real diagonal term is
$$
-\cos^2(Rt_1)+\frac{G^2-1/16}{R^2}\sin^2(Rt_1)=0.
$$
The resulting determinant-one matrix is off diagonal, so its square is $-I$. Restoring the scalar, two identical swaps give $-e^{-i\delta\tau}I$. The intervening wait $l$ multiplies the originally marked amplitude by $e^{-i\delta l}$. Thus an ideal phase step of length $h_j$ needs $l=h_j-\tau\ge0$. The remaining common minus sign is included in the next compiled rotation. Neglecting the phase from the swaps lowers the primary contrast from 1 to **0.88716**.

There is also an exact area identity. At corresponding times during the two swaps, the down probabilities add to $\eta$. The two normalized inputs are opposite basis vectors and the common prefix of the swap has a normalized down row. Thus the two swaps together contribute $\eta\tau$ and the wait contributes $\eta l$. The cost is $\eta h_j$, unchanged from the ideal phase step. This counts occupation on the original launches, with no conditioning on outcomes.

## What was spent

Let $S_n$ be the ideal duration from 63E with $n$ steering steps after the first arc. Total duration is
$$
S=S_n+(n+1)\tau+(n+2)\pi/M .
$$
For fixed $0<\eta<1/2$, the step lengths after the first arc are of order $1/n$. Taking $G$ and $M$ proportional to $n^2$ with sufficiently large constants makes every wait nonnegative and the added duration vanish. The peak guarantee stays exact for each finite member. This proves that 63E's infimum still holds over the union of finite strength classes. It does not attain the infimum at a specified fixed strength. At half weight a single free arc of length $\pi$ is enough and requires no steering steps.

Each completed phase step is block diagonal between marked and unmarked, including for a hypothetical input in the fourth direction. The within-mark rotations mix only equal energies. The final full propagator therefore commutes with the bare Hamiltonian for either sign. This is **endpoint** conservation. The generator during a swap has commutator norm $G|\delta|$ in scaled units. The instantaneous bare-energy shift from a prepared mark is $(h-d)p(t)$ in ordinary units with $\hbar=1$, at most 0.125 in magnitude in the primary case. Summing jumps of the interaction expectation gives zero net mean switching work in the ideal cycle. External drives with abrupt changes, phase control, probe preparation, separation of the bit and resetting the readout are still supplied. Costs of building and running those controls have not been derived.

## Verification and a demanding measurement

Run **python3 -B shelf.py** here. A new implementation extends common isometries by singular value decomposition and exponentiates the actual four-level Hamiltonian including its energy offset. On the primary design DOP853 independently agrees to $10^{-8}$. [Inversion checks](shelf-swaps.csv) use 32 additional strengths at seed 630601. Exact eigenbasis integrals check the area. The cap proof uses decoupled subspaces throughout. [Sample refinement](shelf-checks.csv) is an additional check. With $G=16,M=32,\eta=1/4,n=8$, the integral is 1.188501, the uniform-time rate 0.158410 and final absence zero. A probe gap error of 0.05 gives a sampled peak of 0.27875 on the high alternative even though its final positive rate is only 0.00517. A 1% drive error spoils exact restoration. Timing and control errors must be calibrated independently for both signs.

* For each known gap compare uniform-time absence, final absence and the final positive reading (1 for low, 0 for high). Use 20,000 independent trials per rate. Reject any calibrated prediction differing by more than $0.002+\sqrt{\log(12000)/40000}=0.01733$ rounded up. Include preparation, missed trials and readout errors in the 0.002 bias. The family sampling risk is at most 0.001.
* A separate peak test illustrates the experimental price of avoiding any detailed pulse model. With certified cross-sector rate at most 16, use 15,008 equally spaced times for each gap, spacing below 0.0005. For 600,000 independent trials per point use the simultaneous sampling allowance $\sqrt{\log(60032/0.001)/1200000}<0.003864$. Add 0.002 bias and 0.004 interpolation allowance from [63E](peak.md). Certify a peak below 0.27 only if the largest observed rate plus these allowances is below 0.27. This conservative example needs **18,009,600,000 launches**. It is a precision calculation, not a recommendation. Split the error budget if combining the two families.

A mode array can check the population curves with intensity measurements and separate error estimates. Achieving the contrast under the model does not explain which outcome occurs on an individual quantum launch. The peak limit came from a restriction on states. The finite implementation adds active timing, an extra probe level and control strength. It motivates trying to generate the phase with a passing wave and a fixed contact.
