# 67B · How fast the pulse can fade

[Index](README.md) · [Prior work and test design](decaytrain-protocol.md) · [Program](decaytrain.py) · [Data](decaytrain-data.csv) · [Certificates](decaytrain-check.csv) · [Trials](decaytrain-trials.csv) · [Replay](README.md#replay)

Imagine trying to hide the first part of a pulse from a reader who can see **every** detail, including the angle of the wave. In [67A](beforetail.md) the trick was to send equal pulses and change the angles when the second path first arrives. The cost was a final pulse that arrived too late. We can shrink it. Each new pulse must still be strong enough to hide which setting was used in the previous one. The best shape spends exactly that much.

For three slots, put about **62.07%, 26.56% and 11.37%** of the incident action in successive slots. Change the first splitter and the tap too. Our noisy prediction goes from **68.66% to 72.40%** pair disagreement. The ceiling of **66.67%** applies only when the tested wave histories really are identical and the local answers are fixed by the deadline.

![The optimized eight-slot train fades by a constant factor. Disagreement improves for short trains.](decaytrain.png)

**Physical scope, updated after [67C](erasepath.md).** This argument uses envelopes with exact time boundaries. Distinct square-integrable complex waves with frequencies bounded below cannot agree exactly on an open interval. The analytic amplitude need not itself be a causal detector input. Applying this result to a real receiver requires a separate account of what that receiver can read.

## Where the limit comes from

Use one photon in the incident mode and the same three equally likely choices AB, AC and BC. Use the same nonnegative slot amplitudes $\sqrt{w_j}$ for all choices with $\sum_{j=1}^n w_j=1$ and $w_0=0$. The prompt fraction is $a$. The tap takes $z$ of the input in AC and BC and nothing in AB, with $0\le z\le1-a$. Its field is identical in its two tests. The surviving portion of the tapped arm reaches the balanced mixer one slot late. Change phases only downstream of the tap. At early slot $j$ define the magnitudes

$$
 P=\sqrt{a w_j},\qquad T=\sqrt{(1-a)w_{j-1}},\qquad V=\sqrt{(1-a-z)w_{j-1}}.
$$

In AB the two squared output magnitudes add to $P^2+T^2$. In the tapped settings each repeated output can reach at most $(P+V)/\sqrt2$ in magnitude. Thus $P^2+T^2\le(P+V)^2$ is necessary. It is also sufficient. Set the two AB arms a quarter cycle apart. Both targets now have magnitude $\sqrt{P^2+T^2}/\sqrt2$, which is at least $|P-V|/\sqrt2$. In AC choose the relative angle to reach the target magnitude and rotate both waves together to obtain A's required complex phase. Do the same in BC for B, reversing the sign of the second arm. This works slot by slot including slot one, where there is only prompt light.

With $z>0$ and $a(1-a-z)>0$ the condition reduces to

$$
 w_j\ge s w_{j-1},\qquad s=k^2,\qquad k=\frac{z}{2\sqrt{a(1-a-z)}}.
$$

If the previous weight vanishes there is no constraint. No phase law can beat the inequality within this apparatus. For example, keeping $a=1/4$ and $z=1/2$ forces $s=1$. One cannot make the last pulse smaller than average by shaping alone with those splitters.

## What the detector counts

Write $x,y$ for the repeated early weights at A and B. In AB exactly $(1-a)w_n$ misses the deadline, so $x+y=1-(1-a)w_n$. The early weight at C in its two tests is $z$. For an ideal single photon the two designated lamps cannot both click. The mean of their disagreement probabilities is

$$
 S=\frac{(x+y)+(x+z)+(y+z)}3=\frac{2(1+F)}3,\qquad F=z-(1-a)w_n.
$$

Here $F$ is the gain in the sum of the three weights. Zero tap gives no positive gain. If $a(1-a-z)=0$ with $z>0$, matching forces all earlier weights to vanish and $F\le0$. A single slot also gives $F\le0$.

For fixed interior settings, working backwards from the last slot gives $w_{n-i}\le s^{-i}w_n$. Summing proves

$$
 w_n\ge r(s)=\frac{s^{n-1}}{\sum_{i=0}^{n-1}s^i}.
$$

Equality requires a geometric progression of **powers**. This gives the unique optimum profile at fixed settings. Fields decay by $\sqrt s$ when $s<1$.

## Optimizing the splitter and tap

Put $t=\sqrt{(1-a-z)/a}$. Then $a=1/(1+2kt+t^2)$, $z=2kta$, and

$$
 F=\frac{2k(1-r)t-rt^2}{1+2kt+t^2}.
$$

A proposed nonnegative gain $b$ can be exceeded for some positive $t$ precisely when

$$
 1-r>b,\qquad s(1-r-b)^2>b(b+r).
$$

Indeed the quadratic $(b+r)t^2-2k(1-r-b)t+b$ must be negative somewhere on the positive axis. Its double root at the optimum gives $t=\sqrt{F/(F+r)}$ and

$$
 F_*(s)=\frac{2s(1-r)^2}{2s(1-r)+r+\sqrt{r^2+4s(1-r)}} .
$$

For a *prescribed* positive profile use its actual $r=w_n$. The feasibility test improves as $s$ increases at fixed $r$, so the best $s$ for that profile is the minimum successive power ratio. This gives the retuned controls for both the flat pulse and the sine amplitude profile $w_j=2\sin^2(\pi j/(n+1))/(n+1)$. The sine profile is good for a different objective. At eight slots its falling edge violates the optimized ratio constraint. Even with its own best settings its ideal score is .88663, against .93889 for a retuned flat pulse and .95815 for the geometric train.

### Check the global bound

The numerical search suggests $s$ to seven decimal places. The certificate checks a rational lower value $v$ just below the resulting gain using the strict quadratic test. For $s\ge1/v$ one has $1-r\le1/s$ by the geometric sum, so no better gain is possible. Divide the remaining interval into cells $[u,h]$. Because $r$ increases with $s$, test the favorable pair $s=h,r=r(u)$ against $b=v+1/50000$. If this fails, that whole cell is excluded. Otherwise bisect and repeat. All comparisons in this certificate use rational arithmetic. It does not require a unique maximum.

| Slots | Certified interval for best ideal score, rounded out | Predicted noisy score |
|---:|---:|---:|
| 2 | .80759379 to .80760713 | .66566 |
| 3 | .87917998 to .87919332 | .72396 |
| 5, held out | .93111802 to .93113136 | .76619 |
| 8 | .95815308 to .95816642 | .78815 |
| 32, held out | .98989523 to .98990857 | .81392 |

The [checks](decaytrain-check.csv) include a separate linear program over the $n$ weights and propagation of the complex fields through a matrix mixer. The tail agrees to $10^{-8}$ and repeated amplitude discrepancies are below $10^{-15}$ for the optimized examples. The certificate concerns the ideal score. It does not optimize a noisy receiver or a time-varying splitter.

## What to measure

At $n=3$, set $a=.34959527$, $z=.39272080$ and $s=.428011$ using the full prescription above. Calibrate slot powers and phase alignment independently. Latch all three early flags and retain a fourth flag for light arriving later. The order in [the trial table](decaytrain-trials.csv) is ABCL. Use the [same noisy count model](beforetail.md) with probabilities .03, .96 and .01 for zero, one and two photons, efficiency .85, and dark probability .0001 per early lamp. The analytic calculation uses silence probabilities. The simulation routes each photon separately and merges the flags.

In 30,000 simulated launches the optimized settings gave 21,935 points (.73117), versus 20,509 (.68363) for the original uniform settings. Only the optimized comparison is primary. With independent launches, independent uniform settings, at most .01 absolute adverse bias and a cutoff **above .70**, the one-sided false rejection bound is $\exp[-60000(.70-.01-2/3)^2]<6.6\,10^{-15}$. The miss bound is $\exp[-60000(.723962-.01-.70)^2]<8.4\,10^{-6}$. The original uniform prediction .686634 is already below the cutoff. Even with a favorable .01 shift its probability of crossing is bounded by .507. At two slots even the optimized ideal design has a noisy prediction below the local ceiling.

The simpler conventional calculation propagates a prepared photon and adds the probabilities for its accepted arrival bins. The optimization explains the price of making the wave inputs indistinguishable for a particular local alternative. It gives no rule for producing one photon or making one irreversible record. An unmeasured transient or a leaked setting can invalidate the local ceiling even if the observed powers agree. Next ask how much light a passive filter would have to discard to remove such differences.
