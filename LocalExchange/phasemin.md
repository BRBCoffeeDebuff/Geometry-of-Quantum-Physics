# 74D · What changes when we turn the phase dial?

[Index](README.md) · [Prior work and test design](phasemin-protocol.md) · [Program](phasemin.py) · [Data](phasemin-data.csv) · [Checks](phasemin-checks.csv) · [Grid](phasemin-lp.csv) · [Scan](phasemin-scan.csv) · [Power](phasemin-power.csv) · [Trials](phasemin-trials.csv) · [Replay](README.md#replay)

**Imagine recording a flash before choosing how strongly to turn a dial that reads it.** The flash cannot know our later choice in this test. We ask for the least action that could have produced the dial's average position. At one setting the cheapest explanation is exactly the flash we made. Turn the dial less strongly and a cheaper explanation appears. The original record has stayed the same.

![An average phase in the triangle uses three angles at minimum cost. Elsewhere the optimal angle varies. For one unchanged source the minimum inferred separately at each setting touches the real mean just once.](phasemin.png)

Take an external amount $a$. A quarter of launches are blank. The rest deliver $a$ to one port with conditional odds 70/30. The mean is always $0.75a$. The readings below use the same preparation. The last three columns describe the cheapest compatible preparation for **that row alone**.

| Phase for one unit | In-phase | Quarter-cycle | Minimum mean in units of $a$ | Size when active in units of $a$ | Blank fraction |
|---|---:|---:|---:|---:|---:|
| 2.33112… | −.26687 | .21738 | .75000 | 1 | .25000 |
| 1.8 | .07960 | .29215 | .70567 | 1.29507 | .45511 |
| .6 | .86900 | .16939 | .38403 | 2.19424 | .82498 |

At 1.8 the alternative delivers its larger amount to the left on 47.404% of all launches and to the right on 7.085%. Its smaller mean saves $0.04433a$. At .6 the cheapest source sends **everything active to the left**. Trying to explain the amount by saving action can even change the inferred destination.

**Decision.** Retain the geometry as a way to put a lower bound on a mean from one interference measurement. Reject separate minimization at every freely chosen strength for an unchanged source that sometimes gives nothing and sometimes gives to each side. A physically distinguished coupling or a simultaneous constraint would be a different hypothesis.

## The full disk

Let $J_1,J_2\ge0$ have finite mean and let $\kappa>0$ be known in radians per action. Measure the signed phase against a fixed reference, as in [74B](onecontrast.md). Put

$$
 z=x+iy=\mathbb E e^{iu},\quad u=\kappa(J_1-J_2),\quad
 C(z)=\inf\{\kappa\mathbb E(J_1+J_2):\mathbb E e^{iu}=z\}.
$$

The infimum runs over all laws, including arbitrary blank and split fractions. Fixing the complex point is stronger than specifying visibility $|z|$. The mean is reserved for an independent check. Every point of the closed unit disk is feasible.

Write $\theta=2.33112237\ldots$ for the nonzero root of $\tan(\theta/2)=\theta$ in $(0,\pi)$, $d=\cos\theta$, $b=\sin\theta$, $c=1-d=\theta b$. Strict convexity of $\tan(t/2)-t$ there and its negative initial derivative give uniqueness. A phase $+v$ means $v/\kappa$ to port 1 and zero to port 2, and $-v$ reverses them. A zero phase means blank in a minimum. Here are **all** minimizing laws.

1. **Triangle** $d\le x\le1,\quad |y|\le(1-x)/\theta$. Put $p=(1-x)/c$. Then
   $$C=\theta p,\qquad P(\pm\theta)=\tfrac12(p\pm y/b),\qquad P(0)=1-p.$$
   Weights include zero on edges. At $z=1$ only the blank remains.
2. **Left segment** $-1\le x<d$. Take $v=\arccos x$. Then $C=v$. Only phases $\pm v$ occur, with probabilities $(1\pm y/\sin v)/2$ when $x>-1$. At $x=-1$ either sign of $\pi$ gives the same point and every mixture works.
3. **Upper and lower segments** $x\ge d,\quad |y|>(1-x)/\theta$. Set $v=2\arctan((1-x)/|y|)$ and $p=(1-x)/(1-\cos v)$. Then $0<v<\theta$ and
   $$C=pv,\qquad P(\operatorname{sgn}(y)v)=p,\qquad P(0)=1-p.$$
   The disk condition gives $p=((1-x)^2+y^2)/(2(1-x))\le1$.

In particular there is one size on active trials in each optimum, but it need not be the same across data. The angle is constant over the triangle. It varies in both kinds of segment.

### Proof by supporting planes

First remove any action deposited on both sides by subtracting the lesser amount from both. The phase is unchanged and the saving is twice the lesser amount. Next replace each phase by its representative in $[-\pi,\pi]$ of least absolute value and send the corresponding action to just one side. This preserves $z$ and strictly improves the cost wherever $|u|>\pi$. Thus a minimum requires exclusive delivery and no extra turns almost surely. We need the least $\mathbb E|u|$ on the principal arc. All displayed mixtures reproduce $z$ by direct substitution. It remains to exclude competitors.

* In the triangle use the [Chau inequality](onecontrast.md) $\theta(1-\cos u)/c\le |u|$. Equality requires $0,\pm\theta$. Averaging gives the claimed bound, and solving the two mean equations and normalization gives exactly the listed weights.
* On the left put $g(t)=\arccos t$. The tangent $v-(t-x)/\sin v$ is below $g$ on $[-1,0]$ by strict convexity. At $t=1$ the line is strictly below zero because $\tan(v/2)>v$ for $v>\theta$. Concavity of $g$ on $[0,1]$ keeps the line strictly below there. With $t=\cos u$ this proves the result, with equality only at $t=x$. At $x=-1$ the disk already forces $\cos u=-1$ almost surely.
* Reflect if needed so $y>0$. The line from 1 through $z$ hits the circle again at $e^{iv}$. Use
  $$
  A=\frac{\sin v-v\cos v}{1-\cos v},\qquad
  B=v\cot(v/2)-1,\qquad
  A(1-\cos u)+B\sin u\le |u|.
  $$
  Indeed $A>0$ by differentiation of its numerator and $0<B<1$ by $v/2<\tan(v/2)<v$. On $[0,\pi]$ let $h$ be right side minus left side. We have $h(0)=h(v)=h'(v)=0$ and $h''(v)=(v-\sin v)/(1-\cos v)>0$. The derivative $1-A\sin u-B\cos u$ starts and ends positive and has at most two roots, since a line meets the unit circle in at most two points. Hence there is one earlier maximum, and only $0,v$ give zero. For $-\pi<u<0$ the slack strictly increases over its reflected value. At $-\pi$ it is positive as at $\pi$. Averaging proves the lower bound with precisely the asserted contacts.

These proofs cover the seams by assigning them to the triangle. No regularity, density or pre-existing action spacing is needed. The [literature checkpoint](phasemin-protocol.md) identifies the known cosine and shifted-cosine support arguments.

### Why varying the probe is decisive

Suppose a fixed law has positive blank probability and positive probability of action at each port. If it minimizes even once, the only possible case is the interior of the triangle. Therefore the nonzero amount $a$ is common and must obey $\kappa a=\theta$. Two distinct positive strengths cannot both satisfy this. Extra full turns cannot rescue it because of the strict saving above. Conversely a law with just one active port and blanks **can** minimize for a range of strengths, for example $0<\kappa a<\theta$. A blanket impossibility claim for all sources would be false.

This also pinpoints the circularity. Within the triangle the two measured coordinates already encode the two independent weights under the minimum rule. A real reading alone fixes their sum there and leaves the destination ratio free. The constant angle has no units. Replacing the two actions by $\lambda J_i$ and $\kappa$ by $\kappa/\lambda$ changes no phase data. A known strength supplies the physical ruler. The optimization gives no dynamics selecting a particular trial, no derivation of a gain law and no reason a source must attain the bound.

## A possible measurement and a control

Compare many preparations using the same source. Measure the mean action independently, for example calorimetrically at a known narrow angular frequency $\omega$ via $J=E/\omega$. Give a stored difference a phase tag with a random setting selected after storage. At each quadrature read a binary reference sign on fresh launches. Count blanks in the denominator. The comparison assumes the tag is linear in the same action that the calorimeters measure. Test each sign and polarity with known injections, cross-check reference drift on blanks and check storage loss versus strength. A tag evaluated in software from those very calorimeters tests the mathematics alone.

A classical mixture of fixed pulses gives $z=.25+.525e^{ik}+.225e^{-ik}$ with $k=\kappa a$. A quantum mixture diagonal in the same two commuting action meters with the same masses gives the identical trace of the controlled phase exponential. Both give sign probabilities $(1+x)/2,(1+y)/2$ for the respective positive readings. Neither description needs to minimize anything. This comparison tests a proposed inference and a possible instrument rule. It is silent about photon coincidences and assumes no extra time coordinate or future condition.

### Fixed test and precision

The single registered challenge uses $k=1.8$. The contact setting is a control. Assume independent trials, exact strength and absolute calibration bounds $\epsilon=.002$ on each contrast and on the mean in units of $a$. For $n$ signs per component let
$$
 r=\epsilon+\sqrt{2\log(4000)/n}.
$$
Hoeffding and a union bound give simultaneous coverage at least .999 for the two true components. Require $\hat x-r\ge d$, $\hat x+r\le1$ and $|\hat y|+r\le(1-\hat x-r)/\theta$. Reject separate minimization there only if
$$
 k(\hat\mu-\epsilon)>\theta(1-\hat x+r)/c .
$$
Here $\hat\mu$ is the calibrated mean divided by $a$. At 65,536 signs **per component** the radius is .017910. Even with the covered errors in their worst directions, using $2r$ and $2\epsilon$ from truth to outer limits, the wedge margin is .05149 and the dimensionless cost margin is .02317. Thus power for this source is at least .999 under the assumptions. If strength has a known interval, use its lower end on the left and reassess power. Calibration of the mean to the stated error is an additional resource. Without a hard bound allocate confidence to it separately.

Exact binomial sums at zero biases and 20,000 simulated experiments per row agree to the registered tolerance. Every large challenge rejected and none of the large controls did. At 512 per component neither rejected in simulation. These are generated signs, with no laboratory evidence. Failure to reject leaves open all compatible sources. Rejection rules out the specific minimum at this setting conditional on the meter model, including unchanged storage.

### Numerical audit

The independent linear programs use only equally spaced angles, the two coordinates, normalization and absolute costs. For 99 interior targets the largest excesses on grids of 64, 128, 256, 512 and 1,024 intervals were .003158, .000801, .000330, .0000724 and .0000224. Some rim points would be infeasible on an inscribed polygon, so 501 rim points were checked against the exact principal arc instead. The program also checks reflection, contacts, arbitrary two-port laws, simultaneous deposits, full turns and both supporting planes. Phase sizes are undefined for zero activity. Floating errors at the level of $10^{-15}$ in the tables are rounding.

Run `python3 -B LocalExchange/phasemin.py` from the root in a disposable copy. Seed 74004. [Protocol](phasemin-protocol.md) specifies tolerances and sample sizes. The remaining question is whether a **single law constrained by several readings together** can recover a physical scale without assuming one favorable setting.
