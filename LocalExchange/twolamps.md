# 67V · Two lamps and an exact efficiency threshold

[Index](README.md) · [Prior work and test design](twolamps-protocol.md) · [Program](twolamps.py) · [Data](twolamps-data.csv) · [Checks](twolamps-check.csv) · [Trials](twolamps-trials.csv) · [Risk](twolamps-risk.csv) · [Controls](twolamps-controls.csv) · [Resources](twolamps-cost.csv) · [Replay](README.md#replay)

**Two receivers are enough in principle.** Give each incoming pair a surprise relative phase, chosen uniformly from eight equally spaced angles. A source hoping to focus a unit of wave energy into one receiver can guess one angle. The opposite angle also works, sending all the energy to the other receiver. That gives two chances out of eight.

With exact accounting a divisible wave can reproduce the specified entire photon record through **25% absorption**. Above 25% any fixed local reserve eventually fails to explain some probabilities. The decisive events can be extraordinarily rare. This is a statement about probability laws. A finite lucky sequence on its own proves nothing.

![The probability of heating one lamp throughout a block. Calibration errors limit how far increasing the number of angles helps.](twolamps.png)

## Exactly which record?

Take two incoming arms and a balanced sum and difference mixer. After the pulse has been committed, choose one of $m$ equally spaced relative phases independently of the field and past, with $m$ even. Each receiver can retain at most $K<\infty$ usable units. A wave has at most one unit per launch. No transfers, outside income or reuse of heat. Irreversible withdrawals must be paid by the end of the observed interval. Unused light can be discarded. Record the choices, both withdrawals, and **total** input and escaped energy. The dump does not reveal how much escaped from each separate output. No independent input tomography beyond the stated preparation constraints is assumed.

The comparator sends one photon with equally populated incoherent arms, state $I/2$. The mixer leaves that state unchanged. Uniform independent absorption $\eta$ gives the records $(1,0),(0,1),(0,0)$ with probabilities $\eta/2,\eta/2,1-\eta$, independently on each launch and at every setting. A missed photon escapes with one unit. The same records can be added over predetermined blocks.

**Result.** A single model in the stated divisible-wave class can reproduce these laws for all finite lengths if and only if $\eta\le2/m$. The number is the [known steering efficiency boundary](twolamps-protocol.md) for $m/2$ distinct projective measurements. Here it comes from physical energy delivery in one laboratory with arbitrary finite memory. There is no remote state or claim of priority for the steering bound.

## A wave that succeeds at low efficiency

Draw one of the $m$ phases uniformly and send equal amplitudes with the relative input phase that would focus into A for that choice. The ensemble covariance is $I/2$. At the matching angle all the energy arrives at A. At the opposite angle it arrives at B. All other angles give two strictly partial arrivals. Let a lamp absorb only a full local unit, then only with independent probability $m\eta/2$. Dump all unused energy. The response can be fixed with a threshold in the gap between the largest incomplete arrival and one. No reserve is needed.

Each recipient is paid with probability $\eta/2$ at each setting and the total waste is correct. Fresh independent draws give the entire sequence law, including equality at the threshold. This is an existence proof within a permissive response model. It would fail a calibration that separately measures the two discarded fractions, requires linear absorption on all inputs or certifies a pure input direction.

## Why any finite reserve fails above threshold

Let $A$ denote the launch energy ceiling and $h$ the required heat per full absorption. First leave them general. With complex incoming fields $a,b$ the fraction at the first lamp has the form
$$
 q=\frac{1+V\cos(\theta+\phi)}2,\qquad
 V=\frac{2|\langle a,b\rangle|}{\|a\|^2+\|b\|^2}\le1 .
$$
The second fraction is $1-q$. The formula includes unresolved modes with matched optics. At zero energy assign hypothetical fractions of one half. On any audited block of $n$ launches, heating the same lamp by at least $nh$ requires $\sum_j(1-q_j)\le n\delta$, where
$$
 \delta=1-h/A+K/(nA).
$$
Use the fraction at that lamp. The event is observable from its block heat alone. No conditioning on successful audit is required because failed blocks score zero.

For $u\ge0$ put
$$
 F_m(u)=\frac1m\sum_{j=0}^{m-1}\exp[-u\sin^2(\pi j/m)].
$$
Then $\mathbb E[e^{-u(1-q)}\mid\text{committed fields, past}]\le F_m(u)$. To see this, expand $\exp[(uV/4)e^{i(\theta+\phi)}]\exp[(uV/4)e^{-i(\theta+\phi)}]$. Averaging the grid removes all terms except exponent differences divisible by $m$. The remaining coefficients before the phases are nonnegative and increase with $V$. The largest sum occurs at $V=1,\phi=0$. Multiplying by $e^{-u/2}$ gives the claim. A shift of $\pi$ covers the other lamp.

Iterating conditional expectations, then using Markov's inequality and a union bound, gives
$$
 p_{\rm wave}\le 2[e^{u\delta}F_m(u)]^n .
$$
For exact $A=h=1$, $F_m(u)\to1/m$ as $u\to\infty$. If $\eta>2/m$, fix a finite $u$ with $F_m(u)<\eta/2$. The ratio of the upper bound to the photon probability $2(\eta/2)^n$ is then at most
$$
 e^{uK}\left[\frac{F_m(u)}{\eta/2}\right]^n\longrightarrow0 .
$$
The reserve enters just once. Adaptation after every preceding result, including a run of unexpected successes, cannot change the exponential comparison. This proves necessity without taking the reserve to be zero. For any $\eta>0$ an even $m>2/\eta$ suffices in the ideal model. No fixed length covers unbounded $K$.

With errors a sufficient condition is $\inf_{u\ge0} e^{u(1-h/A)}F_m(u)<\eta/2$. It need not be necessary. Controls with incorrectly calibrated angles or visibility need their own uniform upper bound on the conditional exponential moment.

## What it costs

Use $m=8,n=12,K=1,A=1.002,h=.998$, and $\eta=.95$. Read both receiver totals after each block. Require at least 11.976 units at one lamp and passing upper energy audits. Keep all blank and invalid blocks in the denominator. The bound with $u=6.4316$ is below .00004439. The ideal photon probability is .00026385. Even retaining only the favorable contribution of blocks with all twelve single photons, for independent vacuum and pair probabilities .001 each, gives a lower probability .00025758. All other blocks still count. We assume full recovery, independently uniform absorption and intact heat guarantees on the specified blocks.

[Primary rule](twolamps-risk.csv) for 500,000 blocks or six million launches. Reject at 65 successes. Binomial domination gives wave risk below $1.4\,10^{-13}$ and photon miss below $2.0\,10^{-10}$ before calibration failures. These are conditional on the model. Verify at the operating cadence the capacity, other power, upper energy per launch and heat accuracy, including very hot repeated deposits and any saturation. The per-launch tolerances are 0.2%. If a possible heat or phase fault can score a false success, its block rate must be accounted for on the scale of tens of parts per million. Recalibrate the risk before using a looser bound.

[Simulation](twolamps-trials.csv), seed 67022, gave 144 full photon blocks, 141 when conservatively dropping credit for blocks with irregular occupation, two for a fixed optimized input angle with full starting reserves, and 500,000 with the current setting leaked. [Independent checks](twolamps-check.csv) compare direct propagation, angle grids, count recursion and small enumerations. The fixed wave example gives probability .00000682. The bound allows arbitrary adaptive competitors.

* At $K=2$ the same twelve launches give a wave upper bound .00502. At 2% energy errors it is .000425. Both lose this guarantee.
* At 50% absorption with eight ideal phase choices, 36 launches suffice for a factor of ten in the rate bound. It takes **about $10^{21}$ blocks** on average to see one full photon run. At 10% absorption with 32 choices the [corresponding estimate](twolamps-cost.csv) exceeds $10^{1071}$ blocks. These are mathematical examples, unsuitable as proposed experiments.
* [Correlated emission](twolamps-controls.csv) can preserve the single-gate mean and change the full-run probability. One vacuum at a random position in every block kills all twelve-hit runs. Even a response that suppresses only the last hit of an otherwise perfect run would show average efficiency above 99.99% under ideal illumination. Average efficiency alone gives no such power guarantee.
* If lamps can write unpaid reports, a coin shared in advance can produce the fair labels and misses directly. A powered flash or threshold crossing alone does not establish any heat transfer.

**Decision.** Keep the sharp ideal boundary and the distinction between apparatus size and waiting time. The geometry bounds which pulses can be concentrated and how often a store could conceal a shortage. It still supplies no physical reason for irreversible unit payments. Can a statistic using ordinary sequences, including most of the partial ones, replace the rare all-or-nothing block?
