# 67Y · When two settings use the same wave

[Index](README.md) · [Prior work and test design](rayshare-protocol.md) · [Program](rayshare.py) · [Data](rayshare-data.csv) · [Checks](rayshare-check.csv) · [Trials](rayshare-trials.csv) · [Blocks](rayshare-block.csv) · [Risk](rayshare-risk.csv) · [Replay](README.md#replay)

**Count directions, including a shared direction only once.** One table of optical settings distinguishes three incoming directions, 1, 2 and 3. A second leaves 1 alone and distinguishes the sum and difference of 2 and 3. A pulse aimed down 1 works in both tables. There are five directions to guess. Each can get a fifth of the preparation probability. For an equally mixed photon, that is enough to reproduce all three receiver probabilities through **60% absorption**.

That conclusion requires an important experimental choice. The switch can send each of the five directions to **the same physical receiver** in different trials. Changing the column names after the experiment does not move energy.

![Fractions incident on A for each pair of directions and the sample cost of allowing more energy in reserve](rayshare.png)

## What is being compared

Use a finite family of unitary optical mixers in $d$ dimensions. The normalized input direction that gives all the light to port $i$ of setting $s$ defines a projector $P_{si}$. A global phase has no effect. Photons in state $\sigma$ with absorption $\eta_{i|s}$ give probability $p_{i|s}=\eta_{i|s}\operatorname{tr}(\sigma P_{si})$ for a single full withdrawal and the remaining probability for a blank. Take independent launches. The result below works for any specified nonnegative probabilities with sum at most one per setting.

For the comparison, allow a divisible wave with unit incident energy, finite energy stores, arbitrary past dependence, and no incoming energy or exchange between receivers after delivery. Unresolved modes must all see the same optics. Settings are independent, with positive probabilities after commitment. The record contains the settings, payments of one unit at a time and total escaped energy, one on a blank and zero on a payment. It excludes the separate discarded energies, the hidden reserves and independent input tomography. Receivers may use the current setting and randomness to accept or discard light. A blank can discard the whole incident pulse.

For each distinct projector $P$ let $w_P=\max_{s,i:P_{si}=P}p_{i|s}$. Require that one maximizing occurrence of each can be physically sent to A with its stated probability. This can be arranged by including output permutations among the settings when the target probabilities follow the paths through the switch.

**Criterion.** Under these assumptions the divisible wave can reproduce the complete laws for all finite lengths with a fixed finite reserve if and only if
$$
 W=\sum_{P} w_P\le1 .
$$
This is a scalar comparison related to [Nguyen and Luoma, Lemma 6](rayshare-protocol.md). No conditional quantum states have been measured here.

## Why the count works even when a lamp can borrow

**Sufficient.** With probability $w_P$ send a unit pulse along $P$. On a matching port with this direction, pay with probability $p_{i|s}/w_P$ and otherwise discard. Skip zero weights. On a nonmatch discard all energy. Any leftover probability is an always-discarded preparation, which can use a mixed field giving no full arrivals. This realizes every conditional distribution. Repeat independently. No store is needed.

**Necessary.** Select one setting per distinct positive-weight ray attaining its maximum at A. They are different settings because A has one direction per setting. To handle unequal setting frequencies, flag each chosen setting with an independent coin so that each chosen setting together with its flag occurs with common probability $c>0$. All other outcomes of this procedure have flag zero. Test the event that **every** launch in a block is flagged and A withdraws $n$ units. There is no conditioning or dropped trial. Its target probability is $(cW)^n$.

A normalized committed wave has a positive trace-one coherence matrix $\rho$ obtained by summing the incident mode outer products. A receives $q_P=\operatorname{tr}(\rho P)$. On the event we need $\sum(1-q_P)\le K$ where $K$ is its initial usable reserve. Given the history and field, the one-step expectation of the flag times $e^{-u(1-q_P)}$ is bounded by $c F(u)$ where
$$
 F(u)=\sup_\rho \sum_{P:w_P>0} e^{-u(1-\operatorname{tr}(\rho P))}.
$$
For two distinct rays with absolute inner product $\gamma$, the largest eigenvalue of the sum of their projectors is $1+\gamma$ by diagonalizing their two-dimensional span. With $\gamma_*$ the largest such overlap, at most one fraction can exceed $(1+\gamma_*)/2$. For $r\ge2$ directions,
$$
 1\le F(u)\le1+(r-1)e^{-u(1-\gamma_*)/2}.
$$
When $r\le1$ the criterion always holds. Conditional iteration and the event deficit give the upper probability $e^{uK}(c F(u))^n$. If $W>1$, choose finite $u$ with $F(u)<W$ and take $n$ large. The ratio to the required probability tends to zero for every fixed finite $K$.

The proof is insensitive to a common rotation of coordinates. Near-coincidences can make the required $u$ and $n$ enormous. At exact equality of two directions use one maximum. A discontinuity in the ideal criterion says little about finite resolution.

## The five directions in numbers

For $I/3$ and common absorption, $W=5\eta/3$. The comparison at equality is the uniform mixture over the five directions. Its coherence matrix is $\operatorname{diag}(1,2,2)/5$. It would fail a separate calibration requiring $I/3$. The [mixture feasibility check](rayshare-data.csv) minimizes the mass of candidate waves covering all required probabilities, using directly computed transition intensities. It handles unequal demands, duplicate axes, two disjoint bases and a complex change of coordinates. [Complex propagation](rayshare-trials.csv) at .60 and .30 checks all settings including blanks, 200,000 draws per case, seed 67025.

Use five equiprobable settings focusing the five directions onto A in turn, so $c=1/5$ and every launch is flagged. A sharper exact value is
$$
 F(u)=1+2e^{-u/2}+2e^{-u}.
$$
The objective is convex, so it suffices to check pure inputs. Split their squared norm between direction 1 and the remaining plane. At fixed normalized planar component each fraction is affine in this split, so the maximum is at an endpoint. Direction 1 gives $1+4e^{-u}$. In the plane the two pairs are $(1\pm x)/2,(1\pm y)/2$ with $x^2+y^2\le1$ by the squared amplitude difference and twice the real cross term. The sum of the two coshes at $ux/2,uy/2$ is maximal at $(1,0)$ because $x^{2k}+y^{2k}\le1$ for every $k\ge1$. This yields the displayed larger value. [Offset angular grids](rayshare-check.csv) approach it and exact aligned inputs attain it. One hundred thousand random complex states stay below.

## What a meter would need to show

On eight launches with energy at most $A=1.002$, count a block if it passes the audits and receiver A alone withdraws at least $8h$ with $h=.998$. Keep every block. For $u=7,K=.25$ the conditional bound is
$$
 e^{u[8(1-h/A)+K/A]}(F(u)/5)^8 = .0000297534\ \text{approximately}.
$$
The comparator with .95 absorption, .001 each independent vacuum and pair probabilities, recovery and valid audits on all clean blocks gives at least $(.998\cdot.95/3)^8=.0000995092$. [Reject at 56 in one million blocks](rayshare-risk.csv). Binomial domination gives a false probability below .0000114 and miss below .00000080, conditional on those guarantees. Verify storage, optical alignment, switching after commitment, coverage of all modes, heat conversion, dark heat, source occupancy and cadence independently. The risk calculations do not cover failures of those controls. At $K=1$ this bound fails, reaching .00561.

[Two million simulated blocks](rayshare-block.csv) yielded one success for a fixed aligned wave (expectation 5.12), 198 for the photon lower comparison (expectation 199.02), and two million for a leaked setting. A pulse knowing the setting can always focus at A. That control breaks the bound as expected.

**Decision.** Counting rays simplifies the ideal question. The finite experiment costs more than [67X](aiming.md). A physical switch is a substantive hypothesis. For example, with two fixed binary analyzers the first receiver sees only two of the four directions. The argument can charge only those two to its reserve. Next test whether storage actually closes this gap.
