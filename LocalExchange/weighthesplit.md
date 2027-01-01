# 81U · Two readings can test the angular optimum

[Index](README.md) · [Prior work and test design](weighthesplit-protocol.md) · [Program](weighthesplit.py) · [Data](weighthesplit-data.csv) · [Cost checks](weighthesplit-check.csv) · [Grid bias](weighthesplit-grid.csv) · [Trials](weighthesplit-trials.csv) · [Replay](README.md#replay)

The [last result](smallstore.md) requires a delicate equality about how fast entire probability distributions change. Estimating that speed from detector data is hard. Here is one consequence you can test from **two numbers on each launch**, without estimating any derivative.

Choose a candidate action step $a$ by independent calibration. Draw the **splitter fraction** uniformly from zero to one. Record both pad deposits, including zeros, in units of that step. Call the answers $x,y$, set $s=x+y$ and average this score over launches,

$$
 \boxed{H(x,y)=\frac{6xy+s(1-s)}{(s+2)(s+3)}.}
$$

The proposed angular optimum at this step requires a zero average. With a single whole payment the score is just half the product of the two readings. Sharing increases it. With several whole units, sharing can be perfectly ordinary. The term $s(1-s)$ compensates on average for exactly that effect.

![Two whole units have a zero average score despite frequent sharing, while substituting paired half-units increases the score](weighthesplit.png)

**One example.** In 30% of launches replace the whole unit by two halves that take independent paths. Each pad still has the right mean at every setting. The mean score rises from zero to .0125. In 200,000 simulated launches we measured .012382 with a conservative 99% interval [.006923,.017841]. A change to only 10% gave an interval including zero with the same conservative rule. These are simulations.

**One way to fool it.** Always pay one pad the full amount, but choose the first with probability $p^2$ instead of $p$. The score is zero every time. The separate [routing comparison](pastangle.md) matters. A zero average cannot verify the proposed optimum.

## Why it works

Use the regularity and dark endpoints of [81T](smallstore.md), one sweep or a uniform mixture of its sweeps, with the varied slot known. In this note $s$ is the dimensionless **observed total**, which may fluctuate. At equality [44E, Eq. 2](../OpticalStates/divider-proof.md) makes the likelihood of a fixed record proportional to $p^x(1-p)^y$. With a uniform setting, the conditional distribution of the setting given the record is therefore beta with parameters $(x+1,y+1)$. This simply reverses a conditional probability in the experiment. It requires no backward influence in time.

The conditional mean of $p(1-p)$ is $(x+1)(y+1)/[(s+2)(s+3)]$. The unconditional mean is $1/6$. The score is six times the former minus one, which proves the zero prediction. This proof requires neither a known source amount nor a small store once the tilt holds.

For ordinary independent equal units at given integer $s$, $\mathbb E[xy\mid p]=s(s-1)p(1-p)$ gives the same answer immediately. A 50/50 mixture of one and two units chosen independently of the setting passes too. The score therefore cannot resolve the inventory ambiguity. For the pair of halves the only nonzero score is $1/8$ when the halves separate, which happens with probability $2p(1-p)$. Its average is $1/24$. A noiseless classical division $(p,1-p)$ gives $1/12$. Such moving point masses do not have the square-root regularity required to interpret a finite speed deficit.

## A bound when the angular equality is imperfect

Let $q=1-p$, $f=\sqrt{dP_p/d\nu}$ for the record law, and $\mathbb E$ include the uniform settings. With the physical costs of [81T](smallstore.md) define the dimensionless gap

$$
 \Delta=C+D/a^2-2\mu/a=\int_0^1\|r_p\|^2\,dp,\qquad
 r_p=2\sqrt{pq}\,\partial_p f-\frac{x-ps}{\sqrt{pq}}f .
$$

Average the integral over slots if there are several. Under the same regularity, including finite costs, the following bounds hold with $h=(p-(y+1)/(s+2))/(s+3)$,

$$
 |\mathbb E H|^2\le K\Delta,\qquad
 K=\mathbb E[36pq h^2]\le(9-6\sqrt2)^2.
$$

**Proof.** The [beta Stein operator](weighthesplit-protocol.md) gives the elementary polynomial identity

$$
 pq\,\partial_p h+(1+x-(s+2)p)h
 =pq-\frac{(x+1)(y+1)}{(s+2)(s+3)} .
$$

The left side equals $(pq h)' + (x-ps)h$ with the observed record held fixed. Integrate against $f^2$. The boundary term vanishes since $h$ is uniformly bounded. Integration by parts gives $\mathbb E H=6\int\langle r_p,\sqrt{pq}\,h f\rangle\,dp$. This remains valid at zero-probability outcomes since no division by $f$ was made. Apply Cauchy–Schwarz. For the last bound, $6\sqrt{pq}|h|\le3(s+1)/[(s+2)(s+3)]$, maximized at $s=\sqrt2-1$. This proves the claim without estimating the derivative of an observed frequency. The meaning of $\Delta$ as the difference of the three costs requires the endpoint conditions.

For the primary mixture independent finite differences and quadrature give $\Delta\simeq.06713$ while $(\mathbb E H)^2/K\simeq.003866$. The bound is conservative. For the wrong routing law the actual gap is about .22741 while the lower bound vanishes.

### Consequence for a resolved split

Define a split by $s\ge b>0$ and each pad receiving at least a fraction $\eta$ of $s$, with $0<\eta\le1/2$. Put $U=(s+2)(s+3)$. Then

$$
 \Pr(\text{split})\le
 \frac{(b+2)(b+3)}{6\eta(1-\eta)b^2}
 \left(\sqrt{K\Delta}+\mathbb E\frac{s(s-1)}{U}\right).
$$

This follows by bounding $6xy/U$ from below on the event and by zero elsewhere. The coefficient uses monotonicity of $s^2/U$. Clip the upper bound at one. At a fixed total of one and $\eta=1/4$, the right side is $(32/3)\sqrt{K\Delta}$. This implication needs an independent **upper** bound on the gap. The score alone provides only a lower bound. Without a resolved lower size $b$ the estimate is uninformative. For an imperfect test, bound the total correction in the adverse direction as well.

## Predeclared experimental comparison

Use separately reset trials, calibrated in action by dividing the energy at a common angular frequency by that frequency. If a train is used, choose one slot uniformly per independent train, vary its splitter fraction and keep the other settings at target. The payment unit must be chosen independently of the scoring data. If the splitter is labelled by angle, set $\theta=\arcsin\sqrt p$ for uniform $p$. **Uniform angle would give a false failure.** With two ideal whole units it produces a mean of $-.025$ instead of zero.

Since $0\le xy\le s^2/4$, the score is between $-1$ and $1/2$ for all readings. For $n$ independent launches use the two-sided .01 margin $r=1.5\sqrt{\log(200)/(2n)}$, about .00546 at the primary size. Resolve both deposits, check leakage and relative gains, and retain blank, saturated and missing trials. Evaluate the score over the calibrated amount and step intervals with conservative interval arithmetic. Unknown scores take the full range. Reject exact efficiency at the nominated step only if the interval for the mean enlarged by $r$ and all systematic allowances excludes zero. If the source of the random fraction is within total variation $\delta$ of uniform with the same conditional apparatus law, charge $1.5\delta$. An arbitrary discrete grid has total variation one from continuous uniform and needs a separate integration justification. Allocate risk with the calibration if its limits are statistical.

A uniform 1% gain excess alone gives about $-.000837$ for single units. Symmetric total jitter between .8 and 1.2 with exclusive payment and ordinary routing gives about $-.001410$. These effects constrain the apparatus interpretation. A thresholded single click is insufficient. A finite set of scalar checks cannot establish all the angular hypotheses. No change from quantum mechanics follows.

Run `python3 -B LocalExchange/weighthesplit.py` using the [replay environment](README.md#replay). The tables separate integration and derivative refinement, setting-grid bias and direct simulations. The next step is to test the origin of the angular efficiency condition, which the geometric calculation has so far assumed.
