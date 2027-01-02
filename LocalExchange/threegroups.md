# 64Q · Why checking every pair can miss a four-mode response

[Index](README.md) · [Prior work and test design](threegroups-protocol.md) · [Program](threegroups.py) · [Data](threegroups-data.csv) · [Controls](threegroups-check.csv) · [Schedule](threegroups-masks.csv) · [Coverage](threegroups-sizes.csv) · [Trials](threegroups-trials.csv) · [Replay](README.md#replay)

Label four modes 00, 01, 10 and 11. One phase mask picks out the first digit and another picks out the second. They distinguish every pair. Will the [two-mode proof](fourphases.md) force a single quadratic detector law on the four modes?

**No.** A detector can look perfectly ordinary whenever one mode is missing, pass all the tests on the two digits even with all four modes present, yet change its interference response when a third mask is added.

There is a remedy with a simple picture. Use several ways of assigning three colors to the modes. Make sure that every triple is painted in three different colors at least once. For each painting test one color against the rest, then a second color against the rest. The third one is left over. Here colors are group labels applied by a programmable phase device.

![The first two phase masks miss the four-mode term. A third one reveals it. The grid shows part of a three-color schedule for a larger apparatus.](threegroups.png)

## Which assumptions move to the bigger device?

Keep [64P's exact summed balance, continuity, common phase blindness and blank](fourphases.md#state-the-physical-identity-first) for the same nonnegative mean $F$ on all complex input vectors, now of dimension $m$. For one cut into two sets of modes, the phase operation is constant on each side. Apply both alignments at one and two traversals, using the same phase difference as in 64P.

Hold fixed any two field vectors $x,y$ supported on opposite sides. The function $(a,b)\mapsto F(ax+by)$ obeys every condition of 64P. It is therefore a positive quadratic form in $a,b$. This holds even if $x$ or $y$ is itself a complicated superposition. In particular $F(\lambda z)=|\lambda|^2 F(z)$ for any input. Conversely, quadraticity on each such two-dimensional span implies that cut's optical balances.

## An explicit failure on four corners

Take $z=(a,b,c,d)$ in binary order and set
$$
 F(z)=\tfrac12\|z\|^2+
 \Re(\bar a d)\frac{|bc|^2}{|ad|^2+|bc|^2}.
$$
Use zero for the added term when the denominator is zero. It is continuous because the magnitude of that term is bounded by $|ad|$. Also $0\le F\le\|z\|^2$. Every proper coordinate subspace sees only the first term. A quadratic form agreeing on all pairs would be half the identity everywhere, but the extra term is $1/8$ for $a=b=c=d=1/2$.

For either binary digit the products $ad$ and $bc$ each involve one coordinate on each side. Rescaling the two sides by any two nonzero complex factors leaves the fraction unchanged. The remaining cross term is quadratic in the two factors, and continuity covers zero. Thus every required mixer test on those digits passes. This is a higher-order response of the detector to the whole field. It need not be a legal one-particle measurement in ordinary quantum mechanics.

## A sufficient schedule and proof

For $m\ge3$, require a collection of partitions into three groups such that every triple is separated in some partition. Test the two cuts just described per partition. Each pair is separated somewhere, so its response determines a common candidate Hermitian matrix $Q$ by the diagonal entries and the real and imaginary cross terms on that pair. Diagonal entries are consistent because the response is the same function on every input.

Suppose $G(z)=F(z)-z^\dagger Qz$ is not zero. Choose a vector of **smallest support** with $G\ne0$. It has at least three active modes. Choose a painting that separates three of them. The vector decomposes into three nonzero parts $A,B,C$ in the three colors, with the first two singly tested. On the cut between $A$ and $B+C$ the residual is quadratic in the two group amplitudes. Both of its pure diagonal terms vanish by minimality. Thus for real $t>0$,
$$
 G(tA+B+C)=t\,G(A+B+C).
$$
Apply the second cut in the same way with the first group already scaled. This gives
$$
 t^2 G(A+B+C)=G(tA+tB+C)=t^2 G(A+B+C/t).
$$
Let $t$ grow. Continuity gives $G(A+B+C)=G(A+B)=0$, a contradiction. Hence $F(z)=z^\dagger Qz$ and $Q$ is positive since $F\ge0$. The proof uses no prior assumption of vanishing higher path interference.

If modes are assigned independently and uniformly to three groups, a fixed triple has three different colors with probability $2/9$. After $h$ independent assignments the chance some triple escaped is at most $\binom m3(7/9)^h$. This gives $O(\log m)$ assignments for a sufficient schedule. Conversely at least $\lceil\log_2 m\rceil$ binary cuts are necessary in this scheme. Two modes never separated by a cut can have a nonlinear degree-two response on their common group alone, for example $\max(|z_i|^2,|z_j|^2)$, that passes the tests. The bounds concern the number of different masks. The existence of [efficient three-color schedules](threegroups-protocol.md) is prior combinatorics. This argument gives no exact minimum.

The ordinary calculation starts with an arbitrary positive matrix and verifies all cuts by the same cancellation. If the family of event means is normalized to $\|z\|^2$, it gives probabilities on normalized inputs. If event means merely add to a variable total, the theorem imposes no such normalization. For pulse modes another operational assumption must connect those coordinates to the wave action.

## Controlled comparison

Run **python3 -B threegroups.py**. Seed 64017. The program constructs [40 groupings of 128 modes](threegroups-masks.csv) and independently checks the coverage of all 341,376 triples. Each appears between one and 21 times. There are 80 distinct binary cuts, hence 320 phase configurations before varying any input preparations. [Sizes](threegroups-sizes.csv) give other examples. These checks do not substitute for exact balance on arbitrary fields.

For the square example prepare equal magnitudes with phase $-\delta$ on the last mode and zero elsewhere, at unit total. Align the first mode and advance the other three by $2\delta$, $\cos\delta=1/3$. The open added term is $\cos\delta/8=1/24$. After recombination only the plus exit can contribute. There the $ad$ amplitude product has magnitude $\cos\delta/4$, and the fraction is $\cos^2\delta/(1+\cos^2\delta)=1/10$. The difference is **−1/30**. All quadratic models give zero difference for this test.

The [phase scan](threegroups-data.csv) and [random checks](threegroups-check.csv) use explicit couplers. On all predicted equalities errors are below $10^{-10}$. With 60,000 launches per setting, [simulated positive fractions](threegroups-trials.csv) were .54087 and .50808. The branch simulation weights each exit by its norm squared and then uses its positive fraction. Count every launch including misses. Given total adverse bias no larger than .003, reject exact balance for an absolute change above .017. The two-sided bounded-score risk is at most $2e^{-60000(.014)^2}<.000016$. Under this particular alternative the miss risk is below $.000024$. Independent checks must cover mask cross-talk, extra traversals, response drift, readout errors and unequal power losses. The error budgets are proposed, not measured.

This gives a small family of optical identities with a large mathematical consequence. It still costs an exact continuum of preparations. Approximate data require their own argument.
