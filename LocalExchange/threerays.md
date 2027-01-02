# 88T · One phase angle fixes a three-path probability law

[Index](README.md) · [Prior work and test design](threerays-protocol.md) · [Program](threerays.py) · [Data](threerays-data.csv) · [Finite constraints](threerays-bounds.csv) · [Broken controls](threerays-trials.csv) · [Replay](README.md#replay)

**One phase angle is enough to connect an arbitrary three-way split to an equal one.** In the example below, one analyzer has path intensities 70%, 25% and 5%. The other has three equal intensities. Viewed through a three-port Fourier mixer they have exactly the same three intensities. That simple coincidence severely limits a proposed law for detector probabilities.

![Two analyzers with different path intensities and matching Fourier intensities](threerays.png)

Suppose a distant experimenter can choose whether to prepare path labels or Fourier labels from a shared pair. The local observer never sees the distant tag. Her two totals must agree for each analyzer or the remote choice could send a message. If each tagged response depends on the angle to its assigned ray alone, then the Fourier totals are the same on the two analyzers in the picture. The path totals must therefore be the same too. We can make this comparison for **every** split.

Once the total stays fixed, the contribution from any part must add exactly when we split that part in two. Doubling a share doubles its contribution. This gives the usual squared-amplitude rule and forces the previously unknown remote probabilities to be equal.

This is a conditional reconstruction. We use ordinary probabilities, complex ray geometry, two sets of assigned directions, a strong symmetry of the receiver and exact endpoint behavior. We do not obtain quantum mechanics from no signalling alone. The immediate comparison is the project's [earlier four-direction proof](../Fields/axes-proof.md). Three paths allow a shorter argument and the maximally entangled source, at the cost of an extra mode.

## Precise assumptions

Use the two frames $I$ and $F$ with $F_{jk}=\exp(2\pi i jk/3)/\sqrt3$, indices $0,1,2$. Alice's choice $a$ assigns one of these frames and her tag $j$ assigns its column $u_{aj}$ to Bob. These are the rays obtained by contracting $\sum_j |j,j\rangle/\sqrt3$ with Alice's conjugate frame. Use the assignment as geometry. No probability for the tags is entered.

Bob chooses any unit analyzer $b$ up to overall phase, and gets a binary answer $Y$. Let $D$ be an accessible earlier local record. Take a fixed event $D\in E$, allowing the whole space. Write $t_j=|\langle u_{aj},b\rangle|^2$.

1. The joint mass $w_{aj}$ of tag $j$ and $D\in E$ does not depend on $b$. The total $\mu=\sum_j w_{aj}$ is independent of $a$.
2. For each tag separately, $\Pr_a(j,D\in E,Y=1\mid b)=g_{aj}(t_j)$. Require $0\le g_{aj}\le w_{aj}$, $g_{aj}(0)=0$ and $g_{aj}(1)=w_{aj}$. The six functions may differ. Neither continuity nor monotonicity is required. The symmetry premise excludes using the phases or detailed division of the component orthogonal to the assigned ray.
3. No signalling for Bob's joint record gives
$$
 \sum_j g_{Ij}(|b_j|^2)=\sum_j g_{Fj}(|(F^\dagger b)_j|^2)
$$
for every $b$. No postselection on Alice's success or on Bob's time, intensity or detection is allowed. This is an ideal every-trial binary model.

**Conclusion.** For either frame and every tag,
$$
 w_{aj}=\mu/3,\qquad g_{aj}(t)=\mu t/3.
$$
With all earlier-record events included, this fixes the entire joint law of $(j,D,Y)$. In a threshold model $Y=1\{U<t\}$ whose joint law with $(j,D)$ can depend on the frame but is independent of Bob's analyzer, it forces $U$ uniform and independent of $(j,D)$ in each frame. It says nothing about unobserved variables that have no effect on the recorded events.

## One angle and three coordinates

Take any triple $x_j\ge0$ summing to one. Put $v_j=\sqrt{x_j}$, choosing all phases zero, and $s=\sum_j v_j$. The Fourier intensities are
$$
 \left(\frac{s^2}{3},\ \frac{1-s^2/3}{2},\ \frac{1-s^2/3}{2}\right).
$$
The last two agree because the input is real. Since $1\le s^2\le3$, choose
$$
 w=(1,e^{i\theta},e^{i\theta})/\sqrt3,\qquad \cos\theta=(3s^2-5)/4 .
$$
This cosine is in $[-1/2,1]$. The first Fourier intensity of $w$ is $(5+4\cos\theta)/9=s^2/3$. Its last two are equal as well. Their **ordered** triples coincide, so even three different functions on the Fourier side give the same sum. The no-signalling identity at $v$ and $w$ yields
$$
 \sum_j g_{Ij}(x_j)=\sum_j g_{Ij}(1/3)=C.
$$
Taking $b=Fv,Fw$ proves the same assertion with the frames exchanged because $F$ and $F^\dagger$ just exchange the last two Fourier coordinates in this construction.

Each vertex now gives $w_{aj}=C$, so $3C=\mu$. Compare $(t,0,1-t)$ and $(0,t,1-t)$ and permute coordinates. The zero endpoints give equality of the three functions in a frame, call the common function $g$. Comparing $(x,y,1-x-y)$ with $(x+y,0,1-x-y)$ gives $g(x+y)=g(x)+g(y)$. Positivity makes $g$ nondecreasing, so rational subdivision and squeezing give $g(t)=Ct$ on the whole interval. This includes $C=0$. No division by an unknown tag weight was needed.

**Shortest conventional calculation.** The amplitude for Alice's tag and Bob's yes is $\langle b,u_{aj}\rangle/\sqrt3$. Its squared modulus gives the result directly for the whole-space event. An independent earlier record supplies the factor $\mu$. That derivation presupposes the probability rule. The geometric argument identifies conditions under which probabilities must take the same form. It leaves the preparation, the meaning of a ray, the occurrence of a single record and its physical action unexplained.

## Where the argument breaks

* With two paths and two orthogonal frames of two tags each, use equal tag weights and the conditional probability $h(t)=t^2/(t^2+(1-t)^2)$. Since $h(t)+h(1-t)=1$, all totals are $1/2$. Yet $h(.7)=.84483\ldots$. A third coordinate makes the addition test possible.
* Remove no signalling on three paths and use this same formula. At $b=(1,0,0)$ the path total is $1/3$ and the Fourier total is $h(1/3)=1/5$. That would reveal the distant basis. Reject this attempted extension.
* Keep no signalling and the endpoints but remove the angle restriction. In the path frame start at the usual joint masses $x_j/3$ with $x_j=|b_j|^2$. Add $x_0x_1\operatorname{Im}(\bar b_0 b_1)/3$ to tag zero and subtract it from tag one. The correction is bounded by $x_0x_1/3$ and hence stays within both probability intervals. The total is unchanged, the endpoints hold, and changing a relative phase at fixed intensities changes the tagged probabilities. Keep the Fourier law unchanged. This gives a consistent probability table under the weakened premises, without claiming a local physical realization.

## Reproduction and a possible disproof

Run **python3 -B LocalExchange/threerays.py**. Seed 88303. Direct pair contractions and phase constructions, including corners, edges and near-empty paths, were checked for 10,992 orientations. The largest intensity discrepancy was below $1.3\times10^{-15}$. A separate [linear program](threerays-bounds.csv) allowed an arbitrary common opposite-frame total for each constructed pair. It gave unique tag masses on the denominator 3, 6 and 12 grids. The last matrix had 186 rows and rank 130 on 130 variables. The [broken variants](threerays-trials.csv) retain the nonlinear law and the phase-sensitive correction. These are numerical checks on the argument.

A **local** test can target the vulnerable angle premise. Use Alice's path setting, and Bob's two rays $(1,\pm i,0)/\sqrt2$ with fresh private sign. Compare the unconditional joint frequency of Alice tag 0 and Bob yes on **all** heralds after the logs are joined. The ordinary ideal result is $1/6$ for each sign. The last control predicts $1/6\pm1/24$, a difference $1/12$. Bob's own marginal stays constant. With independently verified combined transmission .60 and no other contamination the difference would be .05. Use 10,000 independent launches per sign and reject equality if the absolute difference exceeds .01921 plus certified bias, two-sided Hoeffding level .05 for that one primary comparison. Verify equal path weights, isolation of the phase choice, efficiency, full recovery and accidental coincidences. Record all tag losses, wrong ports, extra photons and arrival times. Bound any effect of a failed preparation by its fraction in each arm. Test remote-setting dependence on full local logs separately before interpreting a joint effect. A violation challenges the specified symmetry or apparatus. A null only constrains this control and the calibrated settings.

The exact argument requires all local angles and precise equalities. Its value as an experiment depends on what it implies at finite accuracy.
