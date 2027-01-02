# What can two counters tell us about one pair?

[Research record](README.md#research-record) · [Replay](README.md#replay) · [One pulse](../ONE_PULSE.md) · [Research plan](../RESEARCH_PLAN.md)

**Two counters can put a number on the contribution from a pair of entangled photons if we know how the counters respond.** Change that response and a classical wave can reproduce all twelve settings of the proposed experiment. One additional power setting separates the particular models we built.

These are calculations and simulations. The percentages below are predictions. We have no laboratory results.

## The puzzle

Imagine sending light down two paths to Alice and two to Bob. A mixer lets each choose one of three questions.

1. Which path received the light?
2. What happens when the two paths are added or subtracted?
3. What happens if one path is delayed by a quarter of a cycle before adding or subtracting?

An on/off detector watches one selected output in each laboratory. Repeating each question with all four choices of the two watched ports gives twelve settings. Count the number of pumps that give no signal, a signal at Alice only, one at Bob only, or a signal at both. Keep failed transfers too.

For the matched source, the two laboratories add the alternatives with conjugate phases. For the third question this exchanges Bob's two labels. In the weak benchmark the chance both counters fire is **4.612%** for corresponding outputs and **0.342%** for crossed outputs. The individual rates stay fixed.

What can we infer about the light that arrived before these choices?

## Six directions and a number

A two-component wave can be compared to six reference directions, one for each output of the three questions. They form the corners of an octahedron in the space of relative amplitudes and phase. This is the same sphere that appeared in [our calibration study](what-the-mixer-sees.md).

The six directions have a useful balance. For three photons, the probability that all three reach the watched output depends on the state and the chosen direction. Sum that probability over the six directions and it is always 1.5, for any three-photon state in the two modes. There is no contradiction in a sum above one because we combine different experiments. Requiring every additional photon to go there can only decrease each probability. This is the [short proof](octahedron.md) that controls arbitrarily high photon numbers.

Now assume the usual quantum description of those modes and binary counters. At known efficiencies of 80% and 75%, the weaker counter fixes a penalty of $5-2(0.75)=3.5$. A lower bound on the incoming Bell projection is

$$
\frac{2(0.04612464-3.5\times0.00341574)}{0.80\times0.75}=0.1139 \quad\text{to four decimals.}
$$

The projection is the weight on a particular entangled state with exactly one photon at each end. It is an average over all pumps. No individual trial is tagged. The [full calculation](two-counters.md) gives 12.70% from the source model, and at least 11.39% using the ideal frequency data without specifying that model. In a proposed 200,000-pump comparison, allowing for counting and calibration uncertainty reduces the illustrative lower confidence bound to **4.89%**. A brighter source can defeat the certificate altogether.

## The counterexample

Imagine instead that the source occasionally sends ordinary waves with one of eight possible polarizations. The eight points are the corners of a cube. Each of the six analyzer directions therefore sees just two nonzero power levels. A suitably steep detector turns the higher level into a much greater chance of firing.

The [explicit construction](response.md) matches every probability at the twelve settings. It uses a shared random preparation independent of the settings and a local response that grows like power raised to 2.504 before saturation. It reproduces the silent trials too. It fails a direct calibration of a conventional counter. A separate sorting argument excludes the entire class in which firing probability increases with intensity while firing probability per unit intensity stays constant or falls.

![The two fitted predictions across a sweep of transmission, with half power marked](response.png)

An accessible check is to halve the intensity on Alice's side and leave Bob alone. The two calculations predict **3.11% and 1.07%** for Alice's own count rate. A local calibration can matter as much as a coincidence measurement. This comparison only tests the specified response laws. Neither model predicts a change in Bob's local rate.

## Why a whole phase scan did not settle it

| Question | What the calculation establishes |
|---|---|
| Can a joint measurement recover a phase invisible in one lab? | [60P](paired.md) gives the best two mixing angles for two fixed sources with identical single-lab records. |
| Is the information reliable? | [60Q](fading.md) gives the best possible error exponent for a calibrated common phase distribution. Higher harmonics disappear rapidly. |
| What if the phase varies with photon number? | [60R](weights.md) exhibits entangled and separable states with the very same balanced fringe. [60S](mismatch.md) recovers a bound using two dials and a separate number comparison. |
| Can we dispense with number resolution? | [60T](handed.md) bounds negativity with signed threshold counts. [60U](octahedron.md) isolates different photon sectors. [60V](two-counters.md) needs just one counter per lab. |
| Can we dispense with a detector law? | [60W](response.md) shows exactly where a classical response assumption enters and what happens if we relax it. |

## Progress toward a geometric theory

**Time and distance.** A [distance between possible time histories](../OpticalStates/distance-and-delay.md) and the [shortest contact time](what-a-contact-fixes.md) tell us about propagation and transfer. The present analysis holds timing fixed. Neither the distance nor arrival order selected the detector law.

**Holography.** Think of the data at the two laboratory boundaries as a record available for reconstruction. The same local data can hide different joint phases. Even identical joint records over a fixed list of settings can arise from different physical models. The example limits that finite record. It makes no claim against a more complete boundary theory or about gravitational holography.

**Simplicity.** The geometric proof reduces infinitely many occupation sectors to a third moment and two small spins. The standard calculation uses the very same quantum mechanics. It already predicts the squeezed source with one brightness, two efficiencies and two dark probabilities, given the modes and axes. The classical imitation adds a distribution on eight directions, a duty fraction, two gain constants and a power exponent, plus the same two dark probabilities. It loses the held-out attenuation prediction unless its response is changed. Neither description derives the individual outcome, the unit of action or the persistence of a detector record.

**Next decisive question.** Can an independently chosen set of attenuation settings exclude *every* monotone intensity response in the classical boundary model? The [active plan](../RESEARCH_PLAN.md) starts with that question. A further fit at one conveniently chosen intensity would have little explanatory value.
