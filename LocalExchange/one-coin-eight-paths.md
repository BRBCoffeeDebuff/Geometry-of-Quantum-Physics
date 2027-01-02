# What one switch can know

[End-to-end plan](../RESEARCH_PLAN.md#what-a-complete-explanation-still-owes-us) · [Previous guide](can-bursts-hide.md) · [Record and replay](README.md#research-record)

A pulse is spread over eight paths. If it is a divisible wave, can it deliver a whole unit to one receiver **and** still have the ability to interfere as if it were evenly spread?

An outcome on its own cannot answer that. Try asking one of two questions at random, after the source has done its work.

* **One launch in five on average.** Connect the paths to separate receivers. Score a point if one receiver records a paid mark. To count as a payment, it has to spend at least one unit locally. It may already hold half a unit.
* **The other launches.** Ask the waves to meet. Pick one output as the target and send each path a plus or minus instruction. Score a point if at most 1.18 units are measured at the target and at most .04 in all other outputs together. A valid vacuum reading passes. A missing reading fails.

Why include the upper limit at the target? An arbitrarily bright wave could otherwise fund one receiver easily and still cancel everywhere else. Why count vacuum? Refusing to count it could select away the cases where we lost the photon. All scheduled launches stay in the score.

## A switch that knows too much

The easiest picture is a mixer that acts exactly as expected on each incoming wave. Then [one projection](pathcheck.md) is enough to test the distribution of action. But one mixer passed all 512 individual input checks in our simulation while a special combination of those inputs sailed straight through. Testing one input shape at a time had missed the most important one.

[Choosing the target randomly](randomsum.md) helps. There is a further catch. A two-position switch can change the wave shape in a way that quietly tells the mixer something about the target. We built [an exact example](masklocal-data.csv) that can fund a mark and pass all eight original checks.

Look at the left half of the sign table. Path 1 sees plus for even targets and minus for odd targets. **What if we reverse the entire row half of the time?**

![Two sign tables and the fraction of light checks a specially prepared wave can pass](masklocal.png)

Now each switch gets plus or minus equally often for every target. Give each switch just its own instruction. An ideal wave still goes to the same output because all relative signs stay the same. But the switch in the counterexample can no longer tell even from odd. Its eight wins out of eight become eight out of sixteen.

## Why twelve is the limit

Suppose one path could deliver at least the missing half unit. For either instruction on that path, take the wave it sends forward and consider where it would go **by itself**. Its fractions at the eight outputs add up to one.

When all the paths are present, [the projection calculation](masklocal.md#proof-in-two-steps) shows that a successful check needs the target to receive more than one seventh of that particular wave when sent alone. This includes the proposed measurement and loss allowances. Seven such fractions would already add up to more than one. At most six targets can work for each instruction, hence **at most twelve out of sixteen**. A [specially constructed mixer](randomsum-example.csv) reaches twelve within the allowed reading errors.

Even a wave that can always pay directly can therefore score at most $1/5+(4/5)(12/16)=4/5$. A wave that can never pay can also reach $4/5$ by passing every interference check. With the proposed error allowance the ceiling rises to **83%**.

## The ordinary quantum calculation

A single photon has equal amplitudes in the eight paths. The sign pattern is a row of an orthogonal matrix after normalization. Applying that matrix sends the photon to the chosen output, since different rows have zero inner product. Reversing the row changes only the overall sign. Direct detection can instead absorb one photon at a single receiver.

Allow .60 transmission and .79 direct efficiency. After the proposed errors the conservative score is **86.48%**. [77Y](masklocal.md) specifies a decision of **4,232 successes in 5,000 scheduled launches**. This is a proposed comparison. There are no physical results. It would test the funding of a mark under explicit calibrated conditions.

A switch that silently absorbs all the incoming light can make the interference reading zero and defeat the test. An outside power supply, communication between switches, or pooled reserves can also break the inference. The first laboratory task is to account for these channels and the actual action spent per mark.

## Where this leaves the larger idea

* The geometry explains why a random overall phase leaves the interference unchanged and how the outputs constrain one path. The quantum prediction itself is shorter than the case for this continuous payment mechanism.
* The [distance between wave histories](../OpticalStates/one-signal.md) and [boundary description of action](what-one-delay-fixes.md) address other parts of the research program. This calculation does not show a shortcut through time or supply a physical holographic encoding.
* A physical rule for spending one universal unit, selecting one outcome and making its record irreversible remains open. Treating the unit as an input to this test keeps that gap visible.

[77W · Fixed target](pathcheck.md) · [77X · Random target](randomsum.md) · [77Y · Random common sign](masklocal.md) · [What one pulse still needs](../ONE_PULSE.md)
