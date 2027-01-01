# 81I · What a timing clue changes

[Index](README.md) · [Prior work and test design](targettime-protocol.md) · [Program](targettime.py) · [Data](targettime-data.csv) · [Quadrature](targettime-grid.csv) · [Mixed case](targettime-mixed.csv) · [Receivers](targettime-checks.csv) · [Trials](targettime-trials.csv) · [Design](targettime-risk.csv) · [Replay](README.md#replay)

**A pulse arriving a little late can carry a clue about which test is being run.** Suppose the calibration pulses all have the same pure waveform. The test pulse is shifted by one standard deviation of their arrival times. For Gaussian pulses this lowers the least possible prediction error from 14.645% to 11.405% when the calibration answers are all correct. A small frequency change can do exactly the same thing while leaving the arrival histogram unchanged.

The relevant distance for this calculation is between normalized waveforms. The laboratory can probe their overlap by interfering two independently prepared photons. A receiver does not need to measure a travel time to notice the difference. This result gives no indication that light chose a shorter path.

![The sharp prediction floor versus time and frequency shifts. A small extra mode makes the exact calibration limit unreliable at finite precision.](targettime.png)

## Assumptions

Use [81H's five private inputs and two late questions](oneblind.md). The four eigenstate probes now carry the same additional mode $\omega$, the target carries $\tau$. Each input is a product of this extra state with the stated qubit. The extra state must cover **everything else** the receiver has that depends on the preparation. There is no additional label or early setting information. Work in finite dimension, or the finite span of the waveforms used. Let $d$ be target prediction error and $e$ the mean error on matched probes. Put $l=(1-1/\sqrt2)/2$.

At exact calibration the sharp answer is

$$
 \boxed{\min_{e=0} d = l\,\operatorname{tr}(\Pi_\omega\tau),}
$$

where $\Pi_\omega$ projects on the support of $\omega$. With pure pulses the multiplier is $|\langle f|g\rangle|^2$. For a completely distinguishable target the receiver can give any answer it has recorded in advance. For the common part it still has to respect the two calibrated measurements.

### Why an arbitrary receiver cannot do better

Represent the early recording as a collection of linear maps $V_g$ from the entire input to separate output spaces, with $\sum_g V_g^\dagger V_g=I$. Here $g$ lists both guesses. This loses no generality. Take $V_g=\sqrt{E_g}$ for the early effects in [81H](oneblind.md), and normalize each later joint effect by the inverse on its range. The final measurements may depend on $g$.

Let $L$ be the probe mode support tensored with the qubit. Each of the four calibration signs is certain on its eigenstate tensored with **every** vector in the mode support. This follows by decomposing $\omega$ in its positive eigenvalues and using positivity of the error effects. On each early branch, images of the two opposite eigenspaces for a question are therefore perfectly distinguishable, hence orthogonal. Indeed a binary effect with probability one on one vector and zero on another has those vectors as eigenvectors at different eigenvalues.

It follows that $V_g^\dagger V_g$ compressed to $L$ commutes with both spin axes. Writing it in blocks in the first basis and using the nonzero off-diagonal of the other gives $M_g\otimes I$. By polar decomposition, on $V_g L$ the late effects are the original two projectors tensored with a multiplicity space, up to an isometry. This subspace is invariant and there are no cross terms with its complement. For either list of two guessed signs, the mean of the two wrong projectors has least eigenvalue $l$, since the sum of the two signed axes has length $\sqrt2$.

On each branch the contribution to $d$ is thus at least $l$ times the weight projected into $V_g L$. The direct sum of these subspaces contains the isometric image of $L$ under $V=\bigoplus_g V_g$. Total projected weight is at least $\operatorname{tr}(\Pi_\omega\tau)$. This also handles coherent superpositions between the common and extra components. To attain the bound, first test membership in the mode support. Inside measure the chosen qubit axis and guess minus in advance. Outside always output the recorded sign. If desired, one can randomize the recorded signs outside to give the nominal target rates as well.

### A failed extrapolation

Add a weak second mode to the probes, $\omega=(1-\epsilon)|0\rangle\langle0|+\epsilon|1\rangle\langle1|$, and use only $|1\rangle$ on the target. Any $0<\epsilon<1$ forces $d\ge l$ under perfect calibration. At zero the bound drops to zero. Now allow a small calibration error. In mode zero measure the proper axes. In mode one measure $-Z$ regardless of the question and guess minus. Then
$$
 e=\epsilon l,\qquad d=0.
$$
This makes an arbitrarily small calibration error compatible with an entirely predictable target. Simply inserting a nearly perfect experimental result in the support formula is unsafe.

## A bound with finite errors

Write $F=\|\sqrt\omega\sqrt\tau\|_1^2$ for squared fidelity and $O=\operatorname{tr}(\omega\tau)\le F$. We have the conservative relation
$$
 \boxed{(\sqrt d+\sqrt e)^2\ge l F/2,\qquad d+e\ge l O/4.}
$$
It is weaker than [81H](oneblind.md) for identical modes. It needs no lower bound on a positive eigenvalue.

**Proof.** Purify both modes with the same inert reference, choosing the inner product $\sqrt F$ by the polar decomposition of $\sqrt\omega\sqrt\tau$. The receiver acts trivially on the reference. Write $W_g$ for the branch map on a qubit with this fixed purified probe mode, $\psi_g$ for the unnormalized branch vector from the purified target, and $t_g=W_g^\dagger\psi_g$. Hence $\sum_g W_g^\dagger W_g=I_2$, $\sum_g\|\psi_g\|^2=1$ and $\sum_g t_g=\sqrt F\,|s\rangle$.

For question $j$ let $a_{gj}$ be its normalized eigenvector **opposite** to the guess. Let $C_{gj}$ be the late effect for that opposite answer on the branch. Put $b_{gj}=W_g a_{gj}$, $d_{gj}=\langle\psi_g,C_{gj}\psi_g\rangle$, and $r_{gj}=\langle b_{gj},(I-C_{gj}) b_{gj}\rangle$. The first is a prediction error contribution, the second a calibration error contribution. Thus $\sum d_{gj}=2d$ and $\sum r_{gj}\le4e$. Splitting the inner product by $C_{gj}$ and $I-C_{gj}$ gives
$$
 |\langle a_{gj},t_g\rangle|
 \le \|W_g\|_{\rm op}\sqrt{d_{gj}}+\|\psi_g\|\sqrt{r_{gj}} .
$$
Take the Euclidean norm over $j$. The two opposite projectors sum to at least $2l I$. Sum over $g$ and use Cauchy–Schwarz with $\sum_g\|W_g\|_{\rm op}^2\le2$. This gives $\sqrt{2l F}\le2\sqrt d+2\sqrt e$, as claimed.

## A clock and a waveform

Write $x=t/\sigma$, $a=\Delta t/\sigma$ and $\nu=\Delta\omega\,\sigma$, where $\sigma$ is the standard deviation of the **intensity** envelope. Use amplitudes proportional to $e^{-x^2/4}$ and $e^{-(x-a)^2/4+i\nu x}$. Completing the square gives
$$
 O=e^{-a^2/4-\nu^2}.
$$
Separate photons with matched polarization incident on a lossless balanced coupler give coincidence probability $C=(1-O)/2$. For pure modes the coincidence amplitude is the antisymmetric product divided by two, and averaging products gives the mixed-state formula for independent inputs. Keep every trial. This is ordinary [two-photon interference](targettime-protocol.md).

| Delay $a$ | Offset $\nu$ | Arrival histogram distance | Coincidences | Exact minimum $d$ |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | .14645 |
| 1 | 0 | .38294 | .11060 | .11405 |
| 0 | .5 | 0 | .11060 | .11405 |
| 0 | 1 | 0 | .31606 | .05387 |

Distance in the table is total variation. This comparison separates a movement on a laboratory clock from a change in phase across an otherwise identical pulse. Any claim that the arrival-time distribution alone measures the relevant geometry fails on the third row.

## Reproduction and prospective rule

Run `python3 LocalExchange/targettime.py` in the [pinned environment](README.md#replay), seed 81009. The numerical exchange amplitude and overlap use 24 to 768 time points. The finest errors are below $10^{-9}$. A conditional simulation with 360,000 launches per row uses a mode projection followed by a spinor measurement. All frequencies pass .004 tolerance. Independent checks use 768 random early measurements, pure and mixed states, and spectral optimization of the final decisions. These are simulated consistency checks only.

For a prospective test pair one full [81H launch](oneblind.md) with one independent two-photon calibration. Let $Y$ be the binary failure score from that launch, with mean $(e+d)/3$, and $J$ the calibration coincidence bit. The single preselected score is
$$
 Z=Y+lJ/6,\qquad E Z\ge l/12=.012204\ldots .
$$
The overlap cancels. A perfect controller with a separate leaked label and measured optical overlap at least .90 would instead give $E Z\le l/120=.0012204\ldots$. That controller violates the assumed input description. Use 300,000 independent pairs, threshold .0067121 and total adverse systematic allowance .002 score units. The range is $[0,1+l/6]$. One-sided Hoeffding risks are below .00094 conditional on those tolerances. For testing the lower bound score unresolved relevant signs and ambiguous coincidence trials high, for testing the controller score them low. Reject the respective model below or above the cut, with an inconclusive region for unresolved records.

Calibrate single-photon purity, polarization erasure for the overlap test, splitter ratio, detection efficiency, dark events, multiphoton contamination, recovery and timing window independently. Use number resolution or charge ambiguous assignments adversely. For example, allow .001 for the main score and .001 for the weighted coincidence term, the latter permitting at most .0409 absolute bias in the coincidence fraction. Misses rapidly reduce power. If the auxiliary calibration ignores a label available to the receiver, or if the two calibration photons are correlated, the cancellation need not hold. No such tolerances have been demonstrated here.

**Decision.** Pulse overlap predicts a change in the accessibility of a sign. It has an operational calibration that a single travel-time histogram lacks. It neither quantizes the pulse nor determines an outcome. The remaining source assumption is that the four calibration states have a common extra mode.
