# How far can one source and three readers take us?

[Plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Previous guide](what-a-blank-tells-us.md) · [Reproduction](#reproduction)

**We can now check a source and the transfer of its phase with the same readers. A gap remains between a minimum for a wave and one permanent mark of fixed action.** The tests below use ordinary quantum optics. They are proofs and simulations with specified assumptions.

## Follow one pulse

Imagine writing the electric field of a pulse as a line along the edge of a sheet. First integrate the signed field over time. Then fill the sheet with the smoothest surface, minimizing its total squared slope. For a [specified class of traveling waves](../ActionScale/boundary.md) the minimum measures the pulse's action, the sum of energy divided by angular frequency across its components. The sheet also supplies a quarter-turn of the wave. The time on the edge is measured. The depth of the sheet describes smoothing. It does not establish a shortcut through spacetime.

Now double the wave everywhere. The same construction works and the action quadruples. The sheet has no preferred step size. Our [holography question](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question) is whether a physical rule for joining such regions could add something that a mathematical filling alone lacks. There is already a [failed attempt using reflection](seam.md). It gives a positive kernel with the wrong distance.

## Two arrangements to try

On each fresh launch, choose one of these arrangements after the source has prepared the pulse.

1. **Divide it into three equal parts.** Let each reader report yes or no. Keep a score of zero for one yes, one for silence or a double, and four for a triple. Call the average $e$.
2. **Divide it in two and bring it back together.** One arm passes through the device. The other keeps the phase reference. Count the bright and dark reports separately. A double is included in both, and every launch stays in the denominator. The simplest score is the bright fraction minus the dark fraction.

The first arrangement checks what the source was sending. The second checks whether the device preserved the relation between the paths. Here is a worked example with exact population rates, before finite sample or calibration allowances.

| Measured | What follows under the assumptions |
|---|---|
| Three-way error 0.01 | At least 94% of the inputs have exactly one photon. |
| The same error plus a bright-minus-dark difference of 0.99 | The transfer fidelity on the split one-photon test is at least 92.05%. |
| The same error, bright 99%, dark 0.001% | Retaining both rates and giving a heavy penalty to a dark report gives at least 97.32% fidelity. |

Fidelity here is the probability of passing a comparison with the original joint state when one half of a split photon goes through the device. This checks phase preservation, even when a measurement of transmitted intensity would miss an error. It cannot reveal what material or surface held the state on its way through.

We assumed one occupied mode, unused inputs in vacuum, a phase-averaged preparation, known splitters, a protected bypass, a fixed quantum channel and stable matched local number responses, with independent reader noise for the three-way experiment. No externally measured efficiency curve or one-photon input fraction was used. The shortest conventional prediction for a perfect one-photon identity with quiet counters of efficiency $\eta$ is $e=1-\eta$, $B=\eta$, $D=0$. The longer argument answers what imperfect observations guarantee when the response curve is unknown.

## Where it breaks

Exact thirds matter. If one port gets slightly more light, a sufficiently intense source and the same threshold in each reader can give one report almost every time. A [mean-energy constraint or an extra weak monitor](realbalance.md) repairs the inference under explicit calibration assumptions. Trusting a weak monitor at low power alone fails. A reader that changes behavior between arrangements can also disguise an exact phase reversal.

For a different comparison, think of a classical field divided continuously by a random mixer. A local reader sees only its share. The [best common local rule](continuousports.md) lights above three sevenths of the total and still has error one seventh. A global controller that sees all the shares can always select one. This distinction matters for the project's minimum-adjustment race. A global choice needs a physical account of how distant outputs coordinate and how much the chosen site receives.

## Which parts actually became simpler?

| Question | Result and remaining price |
|---|---|
| Can a hidden record of the input survive a perfect phase comparison? | [Four field means and a blank](darkcarry.md) exclude this under quantum assumptions. A rare bright output defeats replacing a mean by the fraction of nonempty gates. |
| How much of each wave must we record? | [One sign](onesignmode.md) can replace the whole field with calibrated phase control. A [bypass](splitbit.md) supplies a smaller reference. An [unequal penalty](darkweight.md) uses weak readers better. |
| Must we model every photon response? | [A common response](freeclick.md) suffices with a protected reference and known low-number behavior. The large dark penalty requires high precision. |
| Must the source be known first? | [A random three-way split](threereaders.md) tests the first occupation. [The joint test](onecurve.md) checks source and transfer together. [Fixed equal division](fixedthree.md) simplifies the optical controls and improves the bound. |
| What remains unexplained? | The mathematical boundary has a continuous scale. The optical bound already uses photon numbers and quantum probabilities. It offers no new prediction against that theory, no origin of a universal action unit and no mechanism selecting an irreversible individual record. |

## Decision and next step

**Proof.** Conditional source and transfer bounds with explicit counterexamples. **Simplicity.** The arrangement is simpler to specify. The full argument still needs quantum optics plus calibration and isolation premises. **Evidence.** No physical trials or measured deviation from quantum mechanics.

Return to the time surface. Compare the same boundary after joining two adjacent regions by minimizing over their shared values and by integrating over fluctuations. Begin with [the reflection failure](seam-proof.md) and the [action normalization](../ActionScale/boundary-proof.md). Screen the corresponding composition laws before extending them. Keep the mean wave, clock, energy calibration and frequency response fixed. If two fluctuation scales give the same composition and all those readings, record precisely what extra observable or physical premise is needed to select one. A normalized fluctuation law would still need an independent account of a record.

## Reproduction

Each linked study includes its literature checkpoint, mathematical argument, code, data, controls and limitations. Under the [pinned environment](README.md#replay), run from the repository root.

~~~sh
python3 -B OpticalStates/verify_onecurve.py
~~~

On 31 December 2026 UTC the clean replay reproduced all ten tables and ten figures byte for byte. The starting local revision for Notes 56E–56N was 0e213c8 and the last result was 120ef11.
