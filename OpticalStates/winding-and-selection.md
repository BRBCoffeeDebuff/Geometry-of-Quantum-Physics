# How much geometry does a 70/30 prediction need?

[Plan](../RESEARCH_PLAN.md) · [From the wave to its record](../ONE_PULSE.md) · [Earlier question about shortest loops](curvature-and-time.md) · [Replay](README.md#replay)

Imagine a light source with two adjustable components. A classical power meter assigns 70% to one component and 30% to the other. If we prepare one excitation and count the outputs, what makes 70% the chance of seeing it at the first port? A separate question is why each successful counter registers a fixed amount.

**We can now get the first number from a geometric consistency check and an independent calibration. We still have to assume why that check works and why the calibration takes its ideal value. The second question remains open.** Here are three ways of approaching the first. They can be tested separately. No new laboratory data are claimed.

## 1. Listen for the wrong turns

Put a phase dial on each input. A linear response follows one dial or the other. A device that changes brightness nonlinearly can pass that test in one basis and quietly convert 70/30 into 84.48/15.52. Mix the waves on a balanced splitter first. Now an oscillation of phase becomes a change of brightness, which exposes the nonlinearity.

[Two mixer settings](twomix.md) suffice for an exact statement, assuming the inputs range over the full sphere. Even better, [three coherent paths](threearm.md) can collect a quarter of the unwanted harmonic weight in a single nominally dark output on average. This is a classical interferometer prediction as well. A coarse phase grid can miss the entire signal.

Where did the single turn come from? [Counting turns](turnclass.md) constrains an invertible change of rays with the same number of components to one net turn in either direction. Two turns at minimum cost would require at least three output components for two inputs. The integer is a feature of the map of phases. Giving it dimensions of action requires another physical law.

## 2. Let a surface encode a response

The project's time-space idea asks whether light can be understood through a distance between possible histories. One precise result is a [waveform action calculated by a least-energy extension](../ActionScale/boundary.md). We can use that same mathematical operation with a different boundary. The distinction matters.

| Boundary data | What is extended | What the minimum predicts |
|---|---|---|
| A light waveform indexed by time | An accumulated field in an auxiliary half-plane | Pulse action after calibration |
| A coherent response for every normalized pair of complex controls | Four real input coordinates give a unit sphere in four dimensions. Extend its output amplitudes into the ball. | [Mean harmonic cost](ballflow.md) for a prescribed common phase rule |
| A polarization response for every input ray | Two fields share a jump across the ordinary two-sphere of states | [Phase-independent cost](twosides.md) from comparing measured rays |

This is mathematical holography. Specified surface information determines a minimum in an auxiliary space. Only the first boundary is a temporal history. None of these calculations shows a photon taking a shorter path through spacetime. The optical, temporal and gravitational versions of the question have [different tests](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question).

Two attempts to make the minimum explain itself failed. A purely cubic program can remain stuck above the minimum under [projected relaxation](ballflow.md). And a [smooth invertible lens](raycost.md) on the state sphere can drive the cost toward zero by compressing almost the whole output cloud near a pole. Requiring a centered cloud prevents that collapse. With purity and exact minimum cost, all angles are then preserved.

## 3. Work with yes rates directly

Can we avoid assuming a projector for every output? Take three preparation directions separated by 120° on the state sphere. Add any fourth direction for a test. Turn each measured yes rate into a signed number by doubling it and subtracting one. Require that, for those four settings, the numbers could be dot products of unit arrows.

At a mean yes rate of 25% between neighbors, the three arrows close. Their projections on the fourth add to zero. A known result for [trine measurements](threepoints-protocol.md) explains why imposing this sum everywhere leaves only the conventional binary probability law. The connection here is the calibration that forces those sums in a table of separate binary trials. A [counterexample](threepoints.md) passes **every three-setting** geometry test and the 25% calibration while failing at other angles.

![Two binary tables agree at 120 degrees but the extra direction distinguishes them](threepoints.png)

For the 70% target alone, [three arrangements](seventyrate.md) of the fourth direction suffice for a rotational average. Multiply their zero sums by 1, 4 and −2 and add. The extra terms cancel. The target contrast is 0.4 and the yes rate is 0.7. This is a short calculation, with two important qualifications.

* Two premises involve the target. Using measurements of those premises to certify the result would reuse the very data we meant to predict.
* The bound amplifies small calibration errors. In one conservative design the extra edge calibration takes about 194 billion launches. For known equipment, the ordinary qubit prediction is simpler and more useful.

## What remains to explain

The conditional reductions isolate physical questions. Why must all comparisons fit such a geometry? Why is the triangle calibration saturated? What makes the one-copy device physically special? What fixes the unit and produces an irreversible record? No result here combines these answers into a theory of quantum physics. The [original two-deposit study](../PhaseRouting/FollowUp/README.md) concerns a continuous classical action transfer and remains distinct from a yes/no analyzer.

[Follow-up 44A](commonrate.md) requires **one** common geometry for all settings. The calibration error then enters linearly. Reversing the analyzer by swapping its two labels gives a 70% upper bound at the specified setting. These stronger physical premises must be justified separately.

## Evidence trail

Each reader page links to its screened precedents, mathematical note, executable checks and data.

| Notes | Result |
|---|---|
| [43R](oneport.md), [43S](twomix.md), [43T](threearm.md) | Why one basis can fail and how to use an interference null |
| [43U](turnclass.md), [43V](ballflow.md) | Winding, dimension and the failure of universal relaxation |
| [43W](raycost.md), [43X](twosides.md) | Balance versus topology, a known boundary operator and a noisy estimator |
| [43Y](threepoints.md), [43Z](seventyrate.md) | Binary calibration, a counterexample for triples and a finite 70/30 argument |
