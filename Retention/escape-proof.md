# 31D · From local conservation and two exit alarms to a retention probability

[Reader's account](escape.md) · [Literature and design](escape-protocol.md) · [Code](escape.py)

## What is trusted

Use [31A's switched input convention](pad-proof.md#state-at-the-boundary) and the four [30Z tests](../Absorption/unit-proof.md). Express energy in $E_0=A_0\omega$. On the input tests' joint coverage event the common oscillator unit a lies in $(.80,1.25)$ and the single-excitation probability in receiver preparations exceeds $s=.62667914-.005=.62167914$. This takes an independent arm mismatch guarantee. The two incoming modes have the same frequency. All other energy stores start in their ground spaces. Permit arbitrary input number, entanglement and number coherences. The forecast will use only vacuum and one. There is no cutoff in the bound.

Require **local** energy conservation through the time of pad isolation. Each site couples to its own incoming mode with no exchange between sites. At isolation the total energy at each site is the sum of a nonnegative pad energy and the nonnegative energy of that site's other outputs. The flag occupies degenerate states, can be read as a classical register and commutes with both terms. Any energy-bearing register or clock must itself be accounted for. The balance is a spectral intertwining as in 31A. Generation of a permanent macroscopic signal is outside this model.

The two single-excitation location sectors remain orthogonal after capture, with local total energies $(a,0)$ and $(0,a)$. Denote their sum by the projection Q. One can use the entire output space with those local totals if the capture map is not onto. On the prepared state Q has probability q exceeding s. The unilluminated pad necessarily has energy zero in each sector. No hidden location or conversion of intensities into random events is needed. This uses the supplied oscillator and quantum probability law. It would be false of two classical incoming portions each carrying half a unit.

Let F mean exactly one flag, and W the wrong single flag within Q, defined by those two location projections. A local flag on vacuum has probability at most $d=.005$. Require this calibration to apply also when the other site is illuminated, with the same apparatus preparation independent of the source. The [local argument](../Absorption/lamps-proof.md) or a product of local channels ensures this for independent sites. Then $P(W)\le d q$ by bounding the empty-site flag separately in each sector. The possible coherence between sectors makes no contribution to W, which is block diagonal. No conditional independence of the two flag noises is needed for this bound.

## What one random exit measures

After isolation, combine **all** non-pad energy into two outputs by an energy-preserving transformation, leaving flags and pads unchanged. Denote total escaped energy by R and exit energies by $R_1,R_2$. Thus $R=R_1+R_2$, with nonnegative commuting terms. Energy still in the receiver outside the paid pads must also be collected or bounded. Having two optical cables is insufficient if heat, a dormant internal mode or radiation can bypass them.

Choose one exit uniformly and independently after the state has been prepared. On that exit require binary alarm effect

$$
M_j\ \ge\ \eta\,{\bf1}_{(.04,\infty)}(R_j),\qquad \eta=.90 .
$$

This operator inequality is sufficient even with coherent signals and arbitrary correlations. It holds for a scalar response function of energy with this lower bound on the specified interval. A high response just on selected test pulses or even a high compression onto a high-energy subspace by itself need not imply it. As in [31A](pad-proof.md#quantifying-a-false-indication), cross terms between subspaces can alter rates. Require no feedback to the pre-existing flag. The two energy projections commute, so

$$
\bar M=\tfrac12(M_1+M_2)\ \ge\
\tfrac{\eta}{2}{\bf1}_{(.08,\infty)}(R).
$$

The factor 1/2 is sharp when an escape is entirely in one output, an empty output never rings, and the occupied channel responds at the allowed minimum. At precisely .08 an equal split can evade both strict thresholds. This causes no ambiguity because $.10a>.08$. The proof uses no upper bound on the escape energy, no known phase and no stochastic model for choosing the occupied output.

A sign change on one input of a balanced interferometer exchanges the sum and difference fields up to signs. If the same scalar alarm sees the same complete output modes for both settings, a fair random sign can replace the fair port choice. This is just the splitter identity of [31B](gate-proof.md). Unequal weighting or mode loss need not implement an exchange. Direct random selection needs no interferometer. Monitoring both outputs and using the event that either alarms replaces $\eta/2$ by $\eta$ for commuting scalar monitors with the same guarantees.

## Joint conclusion without a trial selection

Call G the event within Q with exactly one flag and the marked pad holding at least $.90a$. Before mixing the escaped waves, W, Q, F, the pad energies and total R are commuting observables. After mixing their joint expectations are unchanged because the mixing preserves R and does not act on the pads or flags. Equivalently use the transported location projections. With a correct single flag on Q, the marked pad holds $a-R$. Therefore

$$
P(G)\ge q-P(W)-P(F^c)-P(F,\ R>.08).
$$

Here F and the subsequent alarm can be jointly measured. No joint outcome of the local location and the selected exit is being assumed. Take $Z=1$ if F is false and $Z=2A/\eta$ if F is true, where A is the binary alarm. The operator bound gives

$$
P(G)\ \ge\ (1-d)q-E[Z]\ >\ (1-d)s-E[Z].
$$

Thus $E[Z]<.120$ implies $P(G)>.49857074$. Population outside Q is allowed to contribute to the data. Its adverse contribution cannot make the nonnegative score underestimate the indicated failure events. The statement is about the population at the specified time with respect to compatible spectral projections. It does not identify the individual trials.

A direct analog escape measurement could use $P(R>.08)\le E[R]/.08$. Arbitrarily rare bright trials spoil the usefulness of that mean without an upper bound. The [bright control](escape-data.csv) has mean escape above 100 and mean score below .068. The bounded alarm avoids this particular problem. It does not certify a small total energy in all other sectors.

## What an exact conclusion would cost

In the forecast the occupied site can transfer an excitation completely to a local paid level or to an escape mode. On a successful capture in a second receiver use a paid level of .985 and an outgoing mode of .015 instead. Both sum to the same incident unit. Such maps can be defined locally by isometries within the fixed total-energy eigenspace, with orthogonal records for stochastic branches. Take the same flags, arrival-time law and subsequent output assignment, and an alarm with a flat subthreshold response. Escape of .015 and zero then have identical response. No unmeasured energy supply is needed. The [16 measured probabilities](escape-law.csv) agree exactly. The counts in the file are probabilities, with the two sites and the monitor choice distinguished.

If instead every nonempty escape necessarily carried more than .08, the alarm proof would certify the same lower bound for **exact** retention. Such a spectral gap would exclude a continuum of low-energy losses by assumption. A passive device mixing only equal-frequency oscillator ladders may have that property. A device with a second frequency, substrate vibrations or a hidden store need not. The phase rule by itself does not justify the restriction.

## Forecast, decision and checks

Use the .95 one-excitation and .05 vacuum forecast of [31A](pad-proof.md), with a = 1. Occupied and empty flag probabilities are .995 and .001, conditionally independent given the location and unaffected by retention. Retain a whole unit with probability .99 on the occupied branch, otherwise route the whole unit to one output. Take alarm rates .001 at or below .04 and .95 above. The unconditional flag law in the order silent, A alone, B alone, double is $(.0546453,.4722047,.4722047,.0009453)$. With a single energy unit in one output, the mean alarm is $(.001+.95)/2$. With no escape it is .001. Thus the conditional alarm probability for a one-excitation launch is $.99(.001)+.01(.001+.95)/2$. Multiply by the conditional single-flag rate $.995(.999)+.005(.001)$ and weight by .95. Add the vacuum contribution $.05(2)(.001)(.999)(.001)$ to obtain $P(F,A=1)$. The mean score is .06764651.

These are energy-diagonal statistics. Quantum optics adds the two location branches with no observable cross term in this forecast. An indivisible classical carrier drawn at the same location probabilities and a local response can match every one of these receiver statistics. The comparison with classical independent quadrature projections uses the additional field arm. No claim against general classical apparatuses is implied.

* Keep each receiver launch, both raw local flags, all timestamps and missing events, monitor setting and alarm. Use an independently set gate and a verified full reset before the next independent preparation. Randomize the assignment to the field and receiver arms. Test timing and local marginals for any dependence on the later choice without conditioning on detections. Inspect any such effect first as a failure of closure, settings or readout. Count unresolved outcomes adversely and bound all systematic effects beyond the ideal score within .003 absolute mean, including drift and efficiency errors not already budgeted.
* On 65,536 receiver trials reject mean at least .120 for observed mean below .100. With range $2/.90$, endpoint .117 and alternative .07064651 including adverse bias, [Hoeffding bounds](escape-test.csv) give size below .000467 and miss probability below $1.17\times10^{-10}$. A high score is inconclusive. Even the .087-loss example, which meets the retention threshold, can ring frequently.
* For each site use 16,384 vacuum trials, at most 42 local marks with .0002 probability tolerance. Per-side size below .00000414 and miss below .00000355 at the forecast. For each escape input use 8,192 calibrated pulses and at most 640 missed alarms, allowing .002 probability drift. Require a scalar monotone response with independently justified downward variation bounded within this drift budget from the lowest injected level just **above** .04 to every point of the open interval below that level but above .04. The forecast is constant there. At .098 adverse missed probability the lower binomial tail is below $2.4\times10^{-10}$. At .052 the upper tail is below $10^{-22}$. Calibrating exactly at the boundary would fail for the specified step response. A finite sample of pulses alone cannot validate a uniform lower operator bound for unknown modes. The proof still needs that premise and the physical inventory of energy channels.
* Combine 30Z, the receiver test and both pairs of calibration tests by a union bound. Total nominal size below .004284, apart from unverified apparatus assumptions and other calibration risks. Including the alternative designs 30V–Y and 31A–C as separate opportunities for rejection would give below .00636 before additional calibration risks. Numerical controls do not trigger discoveries.

[Replay](README.md#replay) runs escape.py and escape_plot.py. [Event enumeration](escape-data.csv) includes deliberately wrong settings, fixed or predictable outputs, missing channels, external work and exchanged pad energies. The target columns describe the occupied-input branch and pad amounts, even when a broken control no longer preserves total energy. TV compares the full observed law with the nominal model. With .0001 probability of a million-unit launch, other numbers are kept in the denominator. [Independent gate sampling](escape-sample.csv) at 65,536 and 262,144 trials per model uses seed 3104001. All eight score means are within simultaneous 99% Hoeffding radii. The .94 step, .087 and .113 loss and .73/.27 splitter cases are held-out diagnostics.

[Fractional division meshes](escape-mesh.csv) at 500, 5,000 and 20,000 subdivisions with 37 splits recover the same minimum response .45 above the target loss. The largest invisible grid value can differ slightly from .08 because that endpoint can miss the grid. [Matrix checks](escape-operators.csv) independently exponentiate the two-mode splitter on fixed-number sectors 1, 2, 7 and 18. Relative phase reversal exchanges the two threshold effects to $2.4\times10^{-15}$. The operator checks on arbitrary complex superpositions use seed 3104002 and tolerance $10^{-9}$. Floating-point values within $10^{-12}$ of the exact step are assigned to the lower side in that check. The analytical spectral argument covers all other modes. No device calibration has been performed.
