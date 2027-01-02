# 76C · The other part of the detector can borrow energy

[Index](README.md) · [Prior work and test design](samebath-protocol.md) · [Program](samebath.py) · [Data](samebath-data.csv) · [Meter law](samebath-deposits.csv) · [Trials](samebath-trials.csv) · [Replay](README.md#replay)

A pulse brings two units of energy. It is completely absorbed. The meter and one extra part are the only places the energy can go. When we check that extra part after the experiment it has **exactly the same state as before**. Can we conclude the meter always received two units?

**No.** The extra part can lend one unit on some runs and borrow one on others. In this example the meter receives **one, two or three** with equal probabilities. The extra part has the same chance of being excited at the end as at the start. A joint reading reveals a correlation.

![The local meter fluctuates even with perfect recovery of the other part. At a second preparation temperature the exchange is exposed.](samebath.png)

Change the temperature of the extra part before the next series. Run exactly the same receiver. For the model below two carefully chosen averages suffice to tell if energy ever moves into or out of that part. The test needs neither an inverse operation nor a second copy of a written detector.

## Three meanings of return

Assume sharp incident energy $E$, a sharp empty meter, no energy in outgoing light on successful absorption, and one auxiliary system with energy $H\ge0$. All additional changes, including that of the mark and controls, must be covered by the measured energy balance. Suppose the operation conserves the sum of these bare energies. Write $i,j$ for initial and final auxiliary microstates with energies $e_i,e_j$. For diagonal initial preparations the transfer law on absorption is

$$
 Q=E+e_i-e_j.
$$

This follows from the allowed energy blocks and holds for a quantum measurement of the specified populations, without asserting preexisting trajectories in an arbitrary coherent state.

1. **Same auxiliary state alone.** Start the auxiliary in energies 0,1 with probabilities $2/3,1/3$. For input 0 write $(Q,j)=(2,0)$ or $(1,1)$ in a balanced superposition. For input 1 write $(3,0)$. The two outputs are orthogonal and have the original total energies. Tracing out the meter leaves the original diagonal auxiliary state. The meter has mean 2 and variance $2/3$. The joint energy distribution is at total variation distance $4/9$ from the product of its marginals. This is the familiar freedom of [correlated catalysts](samebath-protocol.md).
2. **Same marginal and independent final energies.** If absorption is certain, the final auxiliary energy has its original law and is independent of the final meter energy, the deposit is exactly $E$. For $s>0$ the Laplace transform of total energy is both $e^{-sE}\mathbb E e^{-sH}$ and $\mathbb E e^{-sQ}\,\mathbb E e^{-sH}$. The positive common factor cancels. Uniqueness suffices, or compare $s$ and $2s$ to get zero variance of $e^{-sQ}$. Product recovery of the whole state is stronger than required. Independence only among selected successful runs does not guarantee the required initial energy law there.
3. **Same energy distribution for two thermal inputs.** This already forces no energy transfer under a common map. It even suffices to check one particular scalar combination below. No assumption of final independence is needed.

The coherent example admits a time-independent contact. Let $u_i$ be the live input columns and $v_i$ their exhausted outputs. These orthonormal families live in orthogonal sectors. In program units the constant generator is $H_{\rm bare}+i\sum_i(|v_i\rangle\langle u_i|-|u_i\rangle\langle v_i|)$. The two terms commute. At time $\pi/2$ each column maps to its partner up to the bare phase. This is a timed inspection of an autonomous oscillation. Waiting longer can undo the write. The convention converting energy to phase in the simulation is assumed.

## Two forward series

Use full thermal preparations at inverse temperatures $\beta$ and $\beta+h$ with $h>0$, probabilities $\pi_i$ and $\sigma_i$, and finite partition sums. Set $X_i=e^{-h e_i}$ and $k=\sum_i\pi_i X_i$, so $\sigma_i=\pi_i X_i/k$. The auxiliary must be prepared independently, and all the rest of the device including the input must be identical. The transition kernel $T_{ji}$ counts **every** run, summing all meter outcomes and failures. For quantum evolution it is a sum of squared amplitudes on the joint outputs. In a classical experiment it is the ordinary transition matrix. Within degeneracies use a common orthonormal basis or sum the whole energy projection.

Let $\Delta_{\rm warm}$ and $\Delta_{\rm cold}$ be final minus initial means. Then

$$
 \boxed{ W=\Delta_{\rm warm}\langle X^2\rangle
       -2k\,\Delta_{\rm cold}\langle X\rangle
       =\sum_{ij}\pi_i T_{ji}(X_j-X_i)^2.}
$$

Expand the square. In the cross term substitute $\pi_i X_i=k\sigma_i$ and use $\sum_j T_{ji}=1$. The identity needs neither reversibility nor detailed balance. Since the exponential is injective, $W=0$ if and only if no populated transition changes energy. Both settings have full support. This is a scalar way to check the familiar stationary-law condition. In the fully balanced absorption model it forces the meter to receive $E$ on each successful write. It constrains no transfer among degenerate levels. An observed positive $W$ need not come from a successful write when failures are possible.

For the example $h=\beta=\log 2$ in reciprocal units of the auxiliary gap. At the colder setting the excited probability changes from $1/5$ to $2/5$. Here $k=5/6$ and $W=1/6$. For a two-level auxiliary, $W$ is precisely one quarter of the warm probability of changing energy. For general energies, when $e_i\le L$ and $|e_j-e_i|\ge d>0$, the square is at least $e^{-2hL}(1-e^{-hd})^2$. Thus the unconditional warm probability of a successful deposit wrong by at least $d$ is at most

$$
 \Pr_\pi(e_i>L)+\frac{e^{2hL} W}{(1-e^{-hd})^2}.
$$

Divide by a positive lower bound on the mark probability for a conditional bound. The high-energy tail and uncertainty on $W$ must be included. Near-degenerate jumps and rare hot levels limit the inference.

## Failed alternatives

* Checking just the **mean heat twice** fails. At levels 0 through 3 choose a mean signed step vector $(1/8,-7/8,7/4,-1)/2$. Move one step in the indicated direction with probability equal to the magnitude, otherwise stay. The weighted mean vanishes at both Gibbs ratios $1/2,1/4$ since the generating polynomial is $(1-x)(x-1/2)(x-1/4)/2$. Yet 30% of warm writes have the wrong amount and $W=.03984375$.
* Changing the probability of going up from the ground from $1/2$ to $1/4$ when cooled produces an apparent zero while warm transfers persist. Temperature-dependent controls or residual correlations invalidate the common kernel.
* If a missing output carries one unit, a stationary auxiliary can pass both checks while the meter gets only one. With zero coupling both checks pass and no mark appears. A changed sharp input of three permits a certain deposit of three. The rule follows the input scale.
* Leaving the clock frequency fixed and assigning a different calibrated energy to each input already changes the proposed conversion. The balance test concerns the specified mechanical energy, and never measures the coefficient relating that energy to a generator. A uniform rescaling of energies and inverse rescaling of inverse temperatures leaves every thermal weight unchanged. No absolute action unit has been derived.

## Reproduction and precision

The program builds the live and exhausted sectors, exponentiates the constant generator, checks its energy blocks, traces down to the auxiliary and compares the two scalar means with direct transition sums. Complex rotations within added degeneracies, partial contact and the controls above pass $10^{-9}$. In the [data](samebath-data.csv), mean and variance refer to marked meter readings, wrong is **unconditional**, disturbance is the trace distance of the auxiliary state, and correlated measures total variation from the product on marked energy pairs.

Use $n=2^{16}$ independent launches per preparation, counting all trials. In this two-level example warm and cold final excited fractions suffice. Independently calibrate their baselines, energy gap, temperature, normalization, mark and failure response and common dynamics within a combined .002 absolute score bias. The two terms have ranges $3/4$ and $5/6$. Reject zero exchange for an observed score above

$$
 .002+\sqrt{((3/4)^2+(5/6)^2)\log(1000)/(2n)}=.0101390 .
$$

The one-sided Hoeffding risk is at most .001 for this primary comparison. Seed 76003, 20,000 synthetic repeats. Both the branching contact and a fivefold reduction of its exchange probabilities were detected every time, including the adverse shift. The idle auxiliary gave zero rejections. The switching and unobserved-leak controls also gave zero, for different reasons. The interpretation as a fixed deposit requires independent confirmation of complete absorption and no uncounted energy source. These are proposed laboratory controls, not experimental evidence.

**What remains.** The energy of the incident signal was assumed sharp. Even under this premise one marginal reset can conceal borrowing. If the same finite store is reused for many pulses without any external reset, can fluctuations stay invisible in the sequence of deposits?
