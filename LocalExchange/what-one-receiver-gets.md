# How much heat can a wave concentrate?

[One pulse](../ONE_PULSE.md) · [Research plan](../RESEARCH_PLAN.md) · [Previous guide](what-interference-costs.md) · [Studies and replay](README.md)

Give a musician 31 speakers and a fixed microphone. By adjusting the timing of the sound from each speaker, the musician can make the waves reinforce one another at the microphone. Now change those timings at random **after** the signals have been sent. Focusing becomes harder.

Our calculation uses light and reads every output. We even let the wave take credit for whichever receiver gets the hottest **after** the random change. With suitable optics, the average share that a divisible wave can put in its brightest output is still small. In conventional quantum mechanics a single photon can change its destination under the same optics. When fully absorbed, it deposits all its energy in one place.

**This is a conditional test of what the wave carries.** We used mathematics and simulations. No device in this project has measured the effect.

## A single launch

Suppose a receiver reads .99 energy units. Its error is at most .02 and it could have saved .50 from earlier launches. It needs at least .47 from this launch. Use the highest reading, subtract the error allowance, cap at one, deduct the possible reserve, and take zero if the answer is negative. Count every launch. Include every energy exit, every quiet receiver and all changes of reserves in the total audit.

Two honest accounting rules matter here.

* Energy has to be usable at the receiver where the heating occurs. A battery behind the display could pay for a mark even if almost no light arrived.
* Count [all the heat and outgoing energy](alltheheat.md), including any light we fail to absorb. A two-unit classical pulse can imitate a perfect one-unit report by throwing away a unit on every trial.

The scale could come from an electrical heater. Multiplying every quantity by the same factor changes no physical conclusion. The experiment does not explain the value of Planck's constant.

## Two calculations for the same device

In a [31-mode design](brightest.md), there are 32 ways to combine the incoming waves. A wave focused perfectly for one choice splits equally under any of the other 31. The hardest case is a wave that compromises among many choices. A known geometric inequality limits its mean brightest fraction to **.20334 or less**. The input can change with every launch. It must be committed before the next choice.

Compare independent pulses with 99.8% one photon, .1% empty and .1% photon pairs. Each photon carries one reference unit, so on average a launch carries one. Suppose we absorb **half** the photons. Ignore any contribution from pairs. Accounting twice for the .02 thermometer tolerance, a complete absorption earns at least .46. The mean credit must therefore be at least

$$
 .998\times .50\times .46=.22954 .
$$

That leaves a difference of at least **.02620** per launch in this design. At 40% absorption the conservative comparison no longer separates the models. A simulation with explicit errors and losses lost the difference too.

![What changing the number of modes or the fraction absorbed does to the prediction](brightest.png)

For a more compact apparatus, [31 patterns of phases](phasemixer.md) and one fixed mixer can give a slightly weaker guarantee. [Random quarter-turns](quartermix.md) can also work. Both variants allow a wave ceiling of .210 under their calibration rules. That leaves .01954 before additional errors. The phase settings and the number of receivers have a substantial physical cost. If only one input is independently known to be occupied, one fixed uniform splitter would already limit the wave to $1/31$ at any port.

## A control worth trying first

A common phase shift cannot move the bright spot. Distinct phase choices can. How do we tell whether we are truly imposing independent shifts?

Imagine creating two patterns of plus and minus signs, one for the cosine component and one for the sine component. Each pattern is secretly tuned to focus at a randomly chosen output. The two component signs together choose one of four phases. We found a way to do this so that **any three** phase controls look perfectly independent. All the energy still goes to just two outputs, sometimes one.

[The construction and exhaustive checks](quartermix.md#why-a-check-of-triples-fails) give the precise example. Four-way independence suffices for the bound because squaring an intensity involves four wave factors. The example shows why checking triples alone is insufficient. It does not imply that all successful mixers require this form of randomness. Equal turns by thirds also work. The geometry gives a useful calculation without requiring four privileged phases, synchronized clocks or a new physical direction.

## What we learned from the meters

| Question | Answer and cost |
|---|---|
| Can the outputs determine the available energy? | [Yes, with a full audit.](alltheheat.md) A short-range meter must signal overflows. |
| Can we use continuous heat instead of assuming complete payments? | [Yes.](reserve.md) In one simulated record, a divisible wave would require a receiver capable of keeping at least .803 units. A meter correct only on average can imitate that result. |
| Can a second thermometer help? | [Yes, if its errors remain controlled after selection.](tworeaders.md) Copying a noisy reading fails. Even the vacuum can give a false positive if negative readings are rounded up. |
| Can each lamp use just one thermometer? | [Yes, with a calibration across the pair.](opposite.md) Ignoring two low readings caused a false positive. Zero covariance missed a harmful error. |
| Can we dispense with those noise assumptions? | [The many-output test](brightest.md) tolerates arbitrary correlations under a hard error bound. That trades statistical assumptions for precision, optical hardware and limits on stored energy. |

**Statistical scope.** Notes 67L–67R register seven primary comparisons. The sum of their conditional false-rejection bounds is below .00101 under the respective nulls and stated calibrations. This union bound counts the capacity inversion once. It excludes exploratory variants, earlier studies and all calibration failures. It is no substitute for a prospective laboratory design. All simulations, seeds 67012–67018, are spot checks of the mathematical comparisons.

**Where this leaves the larger goal.** The geometry of phases predicts a limit on concentrating wave energy. The standard photon calculation is shorter for full absorptions. It assumes an excitation and its interaction with matter. We still lack a geometric derivation of those ingredients, an individual outcome and its lasting record. A [boundary representation](what-a-boundary-predicts.md) helps with wave timing. It supplies no missing energy rule here. The next test is whether repeated arrivals at one receiver can reveal a deficit even when it can save a whole payment or more.
