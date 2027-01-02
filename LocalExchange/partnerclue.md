# 92T · How much can a partner change a detector's answer?

[Six-station guide](six-stations.md) · [Screen and test design](partnerclue-protocol.md) · [Program](partnerclue.py) · [Boundaries](partnerclue-data.csv) · [Checks](partnerclue-checks.csv) · [Sites](partnerclue-sites.csv) · [Phase](partnerclue-phase.csv) · [Power](partnerclue-power.csv)

**A detector can use an arbitrarily small phase shift as a label.** A monitor that says the pulses almost coincide gives no guarantee about what a sufficiently sensitive receiver can do. The useful number is how much the choice of the other stations can change the chance of a flash at the same detector, with the prior state held fixed.

Consider the [six slips](six-stations.md). Each time, illuminate three of six stations. Let each detector use fresh private randomness as well as anything they shared beforehand. Suppose we can bound the change in each detector's probability of a flash over its ten possible pairs of partners. For the ideal half-empty, half-two-photon example, **17.2673 percentage points is exactly enough** to imitate every active bit pattern. Any smaller uniform allowance fails. This is a worst-case change at fixed prior information. A scan of the six average flash rates can show zero change throughout.

## Why letting a strong detector go quiet matters

On 21 of every 32 launches on average, pick two strong sites uniformly in advance. Use all silent answers otherwise. When both strong sites are illuminated, both flash. When neither is illuminated, no one flashes. When just one is illuminated, let it fire with probability $1-a$, and let one designated weak partner fire independently with probability $a$. Designate by a random ranking shared before launch. The other weak partner stays quiet.

The trick is that a potential single flash can now become either two **or zero**. Both changes help match the table. Leaving the strong site always on gave an initial estimate of 20 percentage points. Allowing it to miss lowers the necessary change. [The exact construction](partnerclue-data.csv) even matches which active lamps flash.

![The old score can be beaten at five points of variation. A score that gives more weight to triples reaches the exact boundary near seventeen points.](partnerclue.png)

With a background probability of .0001 per active gate in the optical prediction the boundary is **17.2275 points**. The best gap at a 15-point allowance is only .001184 on a score of range one. The planned two-million-launch comparison **fails** its precision requirement even with perfect logs. The cutoff exceeds the expected optical score. See [the decision](#precision-and-decision).

## What could an independent check establish?

1. **A negative result for distance alone.** At each site label its ten possible partner pairs by $j=0,\ldots,9$. Add a shared, uniform cyclic offset $K$ and send phase $\epsilon[(j+K)\bmod 10]$. Local phase histograms coincide exactly. For a unit wave, even at fixed $K$ the largest amplitude distance is at most $9\epsilon$. A reader with the offset and a phase reference resolves the label for every sufficiently small positive $\epsilon$ if it has unlimited resolution. A common seed now selects a complete group-specific pattern with the optical probabilities. Tiny timing labels or tiny components in another mode work too. Even continuity with no calibrated common resolution is insufficient. On a finite set of distinct phases, continuous functions can interpolate arbitrary response probabilities.
2. **One sufficient physical assumption.** Conditional on every prior state, bound the total variation over partners of the laws of the entire local input after fresh, mutually independent private controls. If this bound is $a$, any fixed local probability rule gives a conditional response range at most $a$. For an unrestricted measurable bit test on a pair of input laws this bound is exact by the definition of total variation. For a specified detector it can be excessive. The proof below only needs a response bound and conditional independence.
3. **A one-coordinate example.** In a single populated mode with identical energy, shape, timing and reference, let the only change be phase in an arc of width $\delta$. Add a private uniform phase of width $W>0$ at each station. Take $\delta+W\le 2\pi$. The shifted intervals overlap, giving $a\le\min(1,\delta/W)$ by direct integration. A one-radian private rotation and at most .15 radian spread are an example. Direct photon counting after the split is phase insensitive. For the imitation one can encode a binary instruction by shifts $0$ or $aW$ and read the exclusive tail of length $aW$ to turn a weak site on or a strong one off. This realization allows shifts to depend on the shared state and group. A fixed optical switch may have fewer possibilities. No adjustment of path length is required.
4. **How it breaks.** If readers know the added phases they can subtract them. An untouched timing or shape label also defeats phase averaging. A publicly observed phase distribution cannot certify independence from the reader's memory. If the residual answers can remain correlated conditional on all prior causes and group, sample the target joint law directly. Every individual conditional probability can then be the same for all groups, so $a=0$ would suffice. This abandons the independent local response model.

An optical test would independently characterize the transfer of every admitted mode for every switch setting, including phase, delay and the switching transient. Establish a bound valid for the input family and shared variables, private independent mixing with no side record, and no bypass to any detector. An ensemble overlap measured with one reference pulse cannot certify those premises. The [earlier phase and power experiment](../Absorption/shuffle-proof.md) gives a different sufficient control. No hardware compliance is asserted.

## Exact count inequality

Choose a uniform triple $G$ independently of the complete prior state $\lambda$. At each active site $i$, the chance $x_{iG}$ of a mark at fixed $\lambda$ can vary over partners by at most $a$. All three bits are independent conditional on $(G,\lambda)$. Other launch histories can be included in $\lambda$. Write $P_j$ for the unconditional probability of $j$ active marks. No missing launches can be discarded.

It is enough to solve $.15\le a\le .20$ near the boundary, since greater allowances include smaller ones. Put $l=1-a$, $u=al$, and
$$
 b=\frac{1/3+u}{1-2u},\qquad
 g=\frac6{l^3}+\frac{3a}{l}-3b\left(\frac a l\right)^2 .
$$
The claim is
$$
                 P_2-bP_1-gP_3\le0. \tag{1}
$$

**Reduction.** For each site place all its active probabilities in some $[c_i,c_i+a]\subset[0,1]$. Expected payoff $(0,-b,1,-g)$ is affine in each entry separately. Push each entry to an endpoint without reducing the payoff. With the endpoint choices fixed the payoff is affine in each $c_i$ because no site occurs twice within a group. Thus we need only weak sites with probabilities in $\{0,a\}$ and strong sites with probabilities in $\{l,1\}$. This argument applies to any linear payoff on the count law. It extends [30O's two-site method](../Absorption/shuffle-proof.md) to triples.

**Four cases.** The largest conditional expected payoffs when exactly $r$ strong sites are active are
$$
 (f_0,f_1,f_2,f_3)=(0,-1/3,1,-6).
$$

* For zero strong sites the ratio of double to single probability is at most $a/l$. Indeed express the two probabilities using products of the odds $x/(1-x)$ and the common silent probability. Every pair product is at most $a/l$ times the average of its two odds. Since $b>.61$, silence is best. For two strong sites $(1,1,0)$ earns the largest possible payoff.
* For one strong site with probability $h\ge l$, one weak probability zero and the other $x$, the payoff is $-b(h+x)+(1+2b)hx$. This increases in $x$ and decreases in $h$ on the relevant rectangle. Its maximum at $(l,a,0)$ is $u-b(1-2u)=-1/3$. Turning on a second weak site after the first reaches $a$ hurts. The derivative with respect to that second probability, divided by $h$, is at most $(1+b)(l+a^2/l)-(1+g)a<0$. Here $.61<b<.73$, $g>10$, $l+a^2/l\le .90$ throughout.
* With three strong sites increasing any probability hurts. The derivative is at most $2a(1+b)-(1+g)l^2<0$ by conditioning on how many other sites fire. At $(l,l,l)$ the payoff is $-3bla^2+3l^2a-gl^3=-6$.

For $R$ strong sites among the six, average the four maxima with weights $\binom Rr\binom{6-R}{3-r}/20$. The answer is $-R(R-2)(R-3)/12\le0$ by [92Q](threeslips.md). Averaging over the prior state proves (1).

## Matching the entire table

For zero detector background the optical law is $(17,9,6,0)/32$. Its score vanishes at $b=2/3$, or $u=1/7$. Therefore
$$
                    a_*=(1-\sqrt{3/7})/2 .
$$
For $a<a_*$ strict separation follows from (1) at $a$ or, if $a<.15$, at .15. The two-strong-site strategy above has exactly one strong site in 12 of 20 groups and two in 4 of 20. Thus $P_1=12(1-2u)/20=3/7$ and $P_2=(4+12u)/20=2/7$ before mixing with silence. Multiplying by $21/32$ proves sufficiency. The prior ranking and strong labels are symmetric, so equal counts give equal probabilities for each of the eight active bit patterns in every group.

**Background on the optical side.** For independent dark probability $d$ per gate, silence at $j$ specified active gates has probability $(1-d)^j[1+(1-j/4)^2]/2$. Inclusion and exclusion gives the full law. On the alternative side allow unrestricted raw answers obeying the two premises. Imposing an extra known dark channel on both sides would be a different comparison.

For $d=.0001,.001$ the boundary is the unique zero of $P_2-bP_1-gP_3$ in $[.15,.20]$. Both coefficients increase there. Indeed $0<b'=(5/3)(1-2a)/(1-2u)^2<3$, and differentiating $g$ gives $18/l^4+3/l^2-3b'(a/l)^2-6ba/l^3>0$. The optical law has $.281<P_1<.283$, $.187<P_2<.188$ and $P_3<.00019$, which also give opposite signs at the endpoints.

To see sufficiency, use $R=0,2,3$ and the maximizing choices above, each symmetrized. Only $R=3$ yields triples, with probability $l^3/20$. Give this strategy weight $20P_3/l^3$. Match singles with the $R=2$ strategy, which contributes at least $.408$ singles per unit weight. Fill the rest with silence. Equation (1) at equality then matches doubles. All weights are nonnegative. Even if the requested triple probability is as large as .0015, the first weight is below .059, the second is positive and below .694.

In fact for each of these benchmarks and $.15\le a\le a_*(d)$, with $a_*(d)$ the corresponding root, the **minimum total variation change** is exactly
$$
             \frac{P_2-bP_1-gP_3}{1+g}.
$$
The range of the payoff proves necessity. Move this much mass from doubles to triples. The resulting triple probability is below .0015 using $b\ge .618$, $g>10$ and the bounds above. The same construction now supplies the modified law. Above the root no change is needed.

## Precision and decision

Divide (1)'s payoff by $1+g$ to obtain a score $Y$ of range one. Keep the three active bits, all six gates and timestamps, including no-hit gates and recovery failures. A missing log gets the minimum score. Calibrate detector recovery before fixing the repetition period. Check the half-vacuum, half-double weights, other occupations, empty ancillary inputs, balanced transmission, .75 efficiency and .0001 dark rate independently for the optical forecast. Independent particle routing gives the same forecast. This comparison cannot separate it from quantum mechanics.

* At $a=.15$, the [old score](partnerclue-checks.csv) already fails. At just .05 the permitted model scores .01491 against the optical .01338. With the new score the null mean is at most zero before the .0003 systematic allowance. For two million independent launches reject this restricted model only above $.0003+\sqrt{\log(200)/(2N)}=.00145090$. The optical mean is .00118394 and variance .00235001. Cantelli's inequality bounds even ideal nominal power by **.01622**. The design misses its .95 target. This is a calculated upper bound, with no empirical rejection.
* Keeping that conservative rule and both .0003 adverse shifts, Hoeffding gives sufficient size and power at 23,845,949 launches. That is a sensitivity calculation, not an optimized design. Independent calibration failures would add risk. Only the original comparison was planned. The other settings are diagnostics.

[Reproduce](README.md#replay) with `python3 -B LocalExchange/partnerclue.py`. The separate linear program mixes all eight endpoint patterns at each active strong count with weights constrained by the seven population sizes. It minimizes total variation directly without the proposed score. Its bisections agree within $3\times10^{-6}$. [All 64 type lists](partnerclue-sites.csv), all groups and direct optical routes are checked. Direct reconstruction errors are below $10^{-12}$. The [phase checks](partnerclue-phase.csv) refine bins separately. Exact discrete sums and numerical optimization, no sampling.

**Decision.** The conditional threshold is sharp. It measures a required change of response, not an amount of light or information in a real detector. The small waveform-distance premise fails and the planned conservative test has inadequate power. The optical calculation remains shorter. One unresolved step is to replace a worst-case hidden-state guarantee by an independently calibrated average that still constrains the observed record.
