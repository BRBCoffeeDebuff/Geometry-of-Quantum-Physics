# 28I · A phase that every pair misses

[Research plan](../RESEARCH_PLAN.md) · [Protocol and prior work](hidden-protocol.md) · [Proof](hidden-proof.md) · [Pulse search](hidden-search.csv) · [Direct checks](hidden-data.csv)

Send three excited sources, one after another, past the same two empty oscillators. Save the outgoing sources and their port labels. Now put a phase plate on the transferred part of the **last** output. Can someone with access to any two outputs discover what the plate did?

**No, at a particular choice of pulses.** Even perfect measurements of every pair on separate copies miss the phase. The complete list of transfer-string probabilities also misses it. Yet a single extra bit, used with a pair interferometer, reveals a large fringe.

![The two contributions to the exchange between the first and third registers cancel. The joint score rises above zero near a zero phase and goes negative when the sign is randomized.](hidden.png)

The reason is simple. When the middle source stayed full the first and last alternatives interfere one way. When it transferred they interfere equally strongly with the **opposite** sign. Pool both sets and the fringe vanishes. Give the second set a minus sign and the two fringes add. Every trial contributes.

## A readout that would see the difference

Keep the first and third source-column systems coherent and measure just the transfer bit of the middle one. Mix the alternatives “only the first transferred” and “only the last transferred” **among that outer pair**, matching their port labels. Assign +1 and −1 to the symmetric and antisymmetric outputs, zero to the other occupations. Reverse the sign if the middle source transferred. The predicted mean is $.563380\cos\delta$ per triple, with $\delta$ the angle of the plate. A quarter-turn of the analyzer gives the sine. The two means restore the phase modulo one turn when visibility is nonzero. Discard the middle bit and both means are zero. This is a three-register correlation measured with one pair operation and a bit. It does not by itself certify entanglement.

For that stronger test use the [28G joint analyzer](robust.md) on independently prepared triples. It coherently mixes all three placements and keeps the active labels in chronological order. Its biseparable ceiling is zero. In this apparatus it reads

$$
S(\delta)=-.3729184911+.4879014337\cos\delta .
$$

| Third plate | Largest ideal change in any pair probability | Signed fringe | Joint score | Conclusion about the modeled input |
|---|---:|---:|---:|---|
| Fixed at 0 | 0 | +.563380 | +.114983 | Genuinely three-party entangled |
| Fixed at π/2 | 0 | 0 | −.372918 | Same entanglement, visible in the sine quadrature |
| Fixed at π | 0 | −.563380 | −.860820 | Same entanglement, opposite fringe |
| Fair random sign, choice erased | 0 | 0 | −.372918 | Separable across last versus first two by explicit construction |

“Any pair” includes arbitrary joint measurements within that pair and both port labels. Each entry compares against the zero-phase reference. A negative score alone cannot establish separability. With equal prior probabilities of 0 and π, the best possible guess from one pair is a coin flip. A suitable joint measurement reaches **89.84%** correct, from the [trace distance](hidden-proof.md) .796740. This is a calculation in ordinary quantum mechanics.

## What had to change

The earlier [abstract example](boundary-proof.md) used only one or two transfers. To realize it the third pulse would need to leave zero amplitude for both no transfers and three transfers. The required frequencies are in the irrational ratio $\sqrt2$, making those two exact zeros incompatible. This failed attempt matters. The new construction keeps both additional outcomes and needs no intermediate measurement, conditional driving or prepared entanglement.

Take the resonant version of the quantized receiver with two equal links, the oscillators initially in vacuum and one excitation per source. The integrated collective angular couplings in radians are approximately

| First | Second | Third |
|---:|---:|---:|
| 2.517070292987 | $29\pi/16$ | 4.283980829510 |

Each link uses this angle divided by $\sqrt2$. The [proof](hidden-proof.md) fixes the first angle exactly from the second and brackets a zero for the third. It reduces the search to one real equation. The signs of two products of history amplitudes have to oppose one another. Three sufficiently short pulses always fail.

We tried 62 nontrivial second angles in steps of π/32 and 4,096 intervals from zero to $2\pi$ for the third. Of 234 sign-changing roots located, six had a positive peak, four above .05. The chosen angle reduces to sixteenths of π and has the highest score in that scan. This design choice trades 1.1% more total area than the shortest qualifying candidate for a larger signal. No claim of exhaustive optimization. The 97 phase settings are numerical checks. Only the zero-phase test is proposed for confirmation.

## How precise must the controls be?

[Matrix exponentials](hidden.py) on the source and oscillator occupations give a maximum state-entry discrepancy of $5.6\times10^{-16}$ against the reduced calculation for the chosen pulses. The largest pair trace distance to the random-sign state is below $6\times10^{-16}$. These numbers check the implementation. The [interval calculation](hidden-bounds.csv) proves existence independently of those small residuals.

| Independent change | Largest pair trace distance, coherent versus random sign | Coherent score |
|---|---:|---:|
| Replace the third angle by $15\pi/11$ | .00000377 | +.114989 |
| Multiply second link by .98 throughout | .021020 | +.081366 |
| Original 28G areas | .092304 | +.137323 |
| A balanced one-excitation seed instead of vacuum | .410410 | −.855563 |

[Changing one area by ±.001](hidden-errors.csv) gave at most .000595 pair distance. A conservative **simultaneous** bound follows by telescoping the unitaries. For area errors $\Delta A,\Delta B,\Delta C$ the full vector changes in norm by at most $E=|\Delta A|+\sqrt{3/2}|\Delta B|+\sqrt2|\Delta C|$ from the generator norm at each launch. The trace distance of either preparation to its ideal is at most E after any fixed readout channel. Thus pair differences are at most $2E$ and the score drifts by at most $1.25E$ from its spectral range. Area errors up to .001 each suffice for pair distance below .00728 under the other ideal assumptions. Unequal links, receiver heating and uncontrolled dephasing need separate calibration. A real mean phase visibility below .76433 loses the positive witness at this fixed orientation.

## Proposed test and cost

Prepare independent triples, resetting the oscillators **between triples**. Calibrate area, resonance, link symmetry, seed occupation and phase with independent source and receiver probes. Test the analyzer on known superpositions as well as basis states. Keep all invalid and missed records in the [28G response model](robust.md). Independent registration .92 per triple and .02 independent score-sign error give a predicted mean .101553 before an additional absolute bias allowance of .010. With scores in $[-1,1]$ including zero for an independent miss, reject biseparability for mean above $.010+\sqrt{2\log(100)/n}$. At the nominal preparation **4,520 triples** suffice by Hoeffding for size .01 and power .95. The cutoff is .055141 rounded. Use 5,001 if each area may drift by .001 and the other preparation assumptions hold. Under the conservative missing-data rule of 28G the nominal requirement rises to 12,464,270. Do not infer exact phase cancellation from passing the score test. A low score alone is inconclusive.

An independent experimental claim of approximate pair equality would be costly. For example, compare the two 9-dimensional pair density matrices for each pair, 9 populations and 72 real and imaginary off-diagonal quadratures per pair. With the latter observables normalized to return twice a matrix component, an error at most h in each difference gives Frobenius error at most $\sqrt{45}h$ and trace-distance error at most $1.5\sqrt{45}h$. Using paired independent differences in $[-2,2]$, a 99% simultaneous half-width .01 for the three trace distances by this crude method takes $\lceil8(1.5\sqrt{45}/.01)^2\log(486/.01)\rceil=87{,}410{,}169$ matched trials **per observable**, before instrumental errors. This is one conservative design, far from an optimality statement. A direct test of the two opposing fringes is much easier and narrower. The two numerical proposals are separate studies.

## What geometry explains here

One common direction for the port labels and two short vectors in the space of possible transfer times replace a 27-dimensional output matrix for this preparation. Pair measurements add two signed contributions. The lost information is their difference. A boundary record restricted to counts and complete pair states cannot predict this readout for both preparations. A boundary that retains their joint coherence can. This gives a concrete limit on a proposed holographic record. It says nothing about a gravitational bulk dual.

An exclusive list of classical transfer times would erase the same alternatives that carry the fringe. A coherent classical simulation with one mode per alternative can still reproduce these linear operations. The physical proposal assumes the oscillator spectrum, one excitation per source, the stimulated coupling and the quantum probability rule. It derives neither a universal action unit nor a physical distance that light minimizes in time. It has yet to pass the same test with the prescribed frequency sweep.

[Technical appendix](hidden-proof.md) · [Simulation](hidden.py) · [Interval proof](hidden_bounds.py) · [Phase data](hidden-phase.csv) · [Plot](hidden_plot.py) · [Reproduction record](README.md#28i--a-phase-hidden-from-every-pair)
