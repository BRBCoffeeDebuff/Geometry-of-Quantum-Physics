# 48O · Did exactly one photon go in?

[Protocol](onein-protocol.md) · [Derivation](onein-proof.md) · [Tests and counterexamples](onein-check.md) · [Previous phase experiment](slotphase.md)

An interferometer overlaps a pulse with a delayed copy. We can reach just one exit. Split that light equally between two simple detectors. They can tell us whether they fired during the pulse. There is no need for either to count to two.

**Why the obvious correction fails.** Every lone photon has an even chance of reaching the splitter when we randomize the phase at each time. But two photons can carry a shared correlation. For one pair the chance of both reaching the splitter falls from $1/4$ to $3/16$. Interpreting the resulting shortage of double clicks as evidence for singles can give a false positive.

![Two preparations producing the same rates, one without any singles](onein.png)

Solid segments mix singles and the indicated pair. Dashed segments mix vacuum and that pair. With 90% efficient counters the orange point means **59.85% any click and 6.075% both**. It could come from a source emitting a correlated pair 80% of the time and otherwise nothing. A second source emits an ordinary same-slot pair 60% of the time and a single the rest. Both give exactly the same click records when times are discarded. They agree even on the total number distribution reaching that exit, for every phase pattern.

**What we can still say.** Let $q$ be the fraction of all launches with at least one click and $r$ the fraction with both. At 90% efficiency a safe lower bound for the true single probability, before allowing for sampling error, is

$$\max\{0,(2/.9)(q-9.85185185\ldots\,r)\}.$$

For $q=.41248125$ and $r=.000759375$ the result is .90. Even arbitrarily bright contamination cannot trick this calibrated test. [A finite experiment](onein-check.md) would claim only above .80 under its specified errors. No counts have been collected.

The apparatus and counting law come from ordinary quantum optics. A direct test at the input is simpler if accessible. The time geometry matters because our view is restricted to a single exit. We still need an account of why a photon has a fixed action.

**Next question.** Is it enough to remember when the two detectors fired?
