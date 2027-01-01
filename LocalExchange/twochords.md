# 74G · Do two circles fix one amount?

[Index](README.md) · [Prior work and test design](twochords-protocol.md) · [Program](twochords.py) · [Data](twochords-data.csv) · [Exceptions](twochords-special.csv) · [Returns](twochords-aliases.csv) · [Power](twochords-power.csv) · [Trials](twochords-trials.csv) · [Replay](README.md#replay)

**Choose what to measure only after the deposits are stored.** Toss a three-way coin. Tag the energy on the left, on the right, or on both together. Suppose the only possible positive reading in this pooled experiment is one fixed amount. If both sides were positive they would each have to contain that same amount. Their sum would be twice as big, which is impossible.

How can we learn that from averages? Attach two phase turns to any amount. Each pointer traces a circle. A particular equality of measured averages makes the second pointer's displacement a fixed rotation and magnification of the first. Now both circle conditions have to hold on **every** launch. Two distinct circles meet in at most two places. One meeting is already taken by the blank.

![The circle constraints leave the blank and one active point. At finite accuracy, extra turns at both ports allow a split pulse to approach the same measured averages.](twochords.png)

With perfectly incommensurate sensitivities, a phase pair cannot repeat exactly. This gives a conditional proof even without knowing either the largest pulse or how much action turns the pointer by a radian. But at any positive precision there can be an impostor. On the right every active pulse splits, the true total energy has stayed fixed, and only the assumed gain range is unrestricted. The two models agree to about four millionths at the last point.

## Measurements and theorem

Keep nonnegative stored energies $L,R$ at one color and one positive common gain $\beta$ in radians per energy. A choice independent of the stored sample selects $W=L,R,L+R$ with probabilities $1/3$ each. Assume exact linear addition in the tag, including equal sensitivities at the two meters. Use fresh draws for separate reference settings with this same pooled law. No moment or support bound is required. Define $X=\beta W$ and
$$
 z(s)=\mathbb E e^{isX}.
$$
Measure both components by recombination with a reference, using signs with means $\Re z$ or $\Im z$ on independent trials. Use strengths $a,b,b-a$ with $0<a<b$ and $b/a$ irrational. Let
$$
 A=2(1-\Re z(a)),\quad B=2(1-\Re z(b)),\quad
 C=z(b-a)-z(b)-\overline{z(a)}+1 .
$$
**If $AB=|C|^2$ and $\Im C\ne0$, then for some $E_*>0$ every launch is almost surely one of**
$$
 (0,0),\qquad (E_*,0),\qquad (0,E_*).
$$
In particular, the active fraction is
$$
 p=\frac32\,\frac{|1-z(a)|^2}{A}.                               \tag{1}
$$
The conclusion is about the joint distribution. It does not predict a particular outcome. The usual wave average of the relative phase gives $z$, as does the quantum trace of the controlled phase for two commuting meter readings. Existence of a joint law independent of the tag setting is essential.

### Proof

Put $F=e^{iaX}-1$ and $G=e^{ibX}-1$. Then $A=\mathbb E|F|^2$, $B=\mathbb E|G|^2$ and $C=\mathbb E(\overline F G)$. The assumed equality gives
$$
 \mathbb E|G-cF|^2=B-|C|^2/A=0,\qquad c=C/A .
$$
Consequently $u=e^{iaX}$ lies on both $|u|=1$ and $|1+c(u-1)|=1$. They are distinct since $c$ is nonreal. The point 1 belongs to both and a second point must occur because $A>0$. Each point fixes the ordered pair $(e^{iaX},e^{ibX})$. Equal phase pairs at two different real arguments would make both $a$ and $b$ times their nonzero difference integer multiples of $2\pi$. Irrationality rules this out. Hence the pooled law has support in $\{0,\beta E_*\}$. Since pooling includes each of the three choices independently with positive probability, all three statements hold simultaneously almost surely. Nonnegativity and addition exclude two occupied ports.

On an active launch two of the three choices give $E_*$. Thus $F$ takes a fixed nonzero value with probability $2p/3$, where $p$ in (1) denotes the active fraction. The squared modulus of its mean divided by its second absolute moment gives this probability. This proves (1). With an independent mean $M$ the amount is $M/p$ and the action at angular frequency $\omega$ is $M/(p\omega)$. Comparing this across colors requires the relative energy measurement of [74F](colorbalance.md). A separate difference tag must give real contrast $1-p+p\cos(s\beta E_*)$ and imaginary contrast $(P_L-P_R)\sin(s\beta E_*)$ for unconditional left and right probabilities.

### Exceptional angles and the converse

A blank-or-whole source always has zero determinant. The imaginary test requires that its two active phase points both differ from 1 and from each other. Indeed two different nonzero chords from one fixed point of a circle cannot lie on the same real line. At a full turn of the first pointer $A=0$ can also hold for many sizes. In one counterexample every active deposit splits equally with both individual turns exactly $2\pi$ at the first strength. The determinant vanishes and the imaginary test fails.

A spare strength resolves the exceptional angles in exact arithmetic. Try base strengths $1,\sqrt2,\sqrt3$, including differences for the corresponding comparisons. At any positive amount at most one of the three phase points equals 1. If one equals 1, the other two cannot coincide, and if none equals 1, all three cannot coincide. Either coincidence would give a rational relation among $1,\sqrt2,\sqrt3$, which are rationally independent by squaring an alleged relation. Thus a nontrivial whole source passes at least one pair with nonzero imaginary part. A source consisting only of blanks has all three real parts equal to 1, which already identifies it by incommensurability. These are diagnostic extensions. The registered statistical test uses just the first pair.

## Why exact identification is fragile

* With rational ratio $3/2$, adding $4\pi$ to both active port phases preserves every reading of the chosen pair and their difference. After increasing the common gain we can keep the same physical total. Both ports now receive action.
* If the source knows the choice, with probability .5 let it emit $(v,v)$ in phase units for either single tag and $(v/2,v/2)$ for the sum. Otherwise emit nothing. All active trials split. The pooled law is exactly the same as for a whole deliverer active .75 of the time. Testing the three conditional tag distributions separately would catch this particular imitation.
* With irrational ratio a finite menu still leaves **arbitrarily close** imitations. Start with active base phases $(v,0)$ or $(0,v)$ and total physical energy one. For large $h$ add $h$ to each phase and use gain $v+2h$ per energy. The total is still one, the smaller share is $h/(v+2h)$ and the difference phase is exactly unchanged. Each pooled tag exponent at strength $s$ changes by $sh$ or $2sh$. Choose $h$ so all these increments are nearly full turns.

For the last assertion, for $m$ prescribed strengths divide the unit $m$-cube into $Q^m$ equal boxes. Among the fractional parts of $j(s_1,\ldots,s_m)$ for integers $0\le j\le Q^m$, two lie in one box. Their positive index difference $d$ gives $h=2\pi d$ with phase errors at most $2\pi/Q$ on individual ports. As $Q$ increases either such $d$ are unbounded or some exact period recurs and can be multiplied. Hence no fixed finite menu gives a uniform positive separation for this unbounded-gain class. The construction also covers a finite list of general linear tags by including each coefficient. This counterexample changes an **unknown** instrument parameter across explanations. An independent upper bound on gain and a measured energy range change the problem.

At $v=3.1$ and $h=2\pi(470832)$ the smaller fraction exceeds .4999997. The largest complex change is .00000404 or less. In the table the bound $2\pi|\sqrt2 d-\operatorname{round}(\sqrt2 d)|$ uses the active fraction .75 times the average coefficient $(1+1+2)/3$. Frequencies 1 and $\sqrt2-1$ have the same or smaller turn error than $\sqrt2$. Grid searches illustrate the elementary recurrence proof.

## A one-sided finite test

The size and the gain need not be estimated. Reject the whole common-deposit model when the measured lower limit on $\sqrt{AB}$ exceeds the upper limit on $|C|$. For $n$ independent reference signs per component and a hard bias .0005 on each of six components use
$$
 r=.0005+\sqrt{2\log(12000)/n}.
$$
A union bound and Hoeffding give simultaneous coverage at least .999. Decrease each estimated diagonal by $2r$ clipping below at zero, and increase both absolute components of the estimated cross term by $3r$ before taking its length. Calibrate reference visibility, offsets, the sum operation, equal gains, losses and switching after storage. An unmodeled gain error or store changed by the tag can reject even if all pulses were whole. Exact irrational ratios are needed for the identification argument, whereas the test of zero determinant requires consistent use of the same two strengths and their difference.

At $v=3.1$, replace 35% of all launches by equal splits, retaining 25% blanks and 40% exclusive launches. The population gap rises from zero to .060074. With $2^{23}$ per component, over **50 million** launches, even twice the radius gives positive margin .03563. Thus power for this example is at least .999 under the design assumptions. All 20,000 large split experiments rejected in simulation, no large whole controls did. At 4,096 per component neither rejected. This conservative design is expensive and its non-rejection gives no uniform guarantee against the nearly equal splits above. Individual energy meters would be simpler.

Run `python3 -B LocalExchange/twochords.py` in a disposable copy. Seed 74007. Independent reference amplitudes and direct products agree within $10^{-9}$. Recurrence checks allow $10^{-7}$ in the numerical bound. [Prior work and tolerances](twochords-protocol.md) separate the established phase unwrapping and positive moment methods from this application.

**Decision.** Keep the pooled sum argument. The two-circle proof closes the exact question with a strong idealization about phase settings. Finite deterministic settings leave an arbitrarily bad gain ambiguity at positive error. A continuously randomized strength is the next test.
