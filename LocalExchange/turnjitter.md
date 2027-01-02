# 75E · Two readings can expose an intermittent delay

[Index](README.md) · [Prior work and test design](turnjitter-protocol.md) · [Program](turnjitter.py) · [Data](turnjitter-data.csv) · [All step orders](turnjitter-grid.csv) · [Irregular paths](turnjitter-holdout.csv) · [Trials](turnjitter-trials.csv) · [Replay](README.md#replay)

Try to distinguish two explanations of a timing error. Perhaps the dials always lose step in exactly the same way. Or perhaps they travel together on four out of five launches and on the fifth one completely finishes before the other starts. Both can give **10% disagreement** at a random angle.

Change the analyzer in just one lab, using a new sample. If Alice always leads or ties, every repeatable forward schedule with that disagreement gives **at least 66.81%** positive products to two decimal places. The occasional long delay gives **56.37%**. This test uses only ordinary joint readings. It needs no claim that a path can be observed without disturbing it.

![Two different timing programs and the two measured probability ranges](turnjitter.png)

The vertical drop at the right takes place while Alice rests. It carries zero sampling weight. The orange region assumes ideal preparation and a reliable order of the two dials. If Bob can overtake Alice, the interpretation fails.

## What the instrument reads

Use the entangled pair and real rotations of [75D](turnschedule.md). On independent launches stop both at a uniform random **Alice angle** $x\in[0,\pi]$. Write $d=\alpha-\beta$ at the stop. Measure $Z$ in both labs and count unequal outcomes, or $X$ in Alice's and $Z$ in Bob's and count positive products. Let the probabilities be $M$ and $Q$. For the rotated pair ordinary matrix multiplication gives $\langle ZZ\rangle=\cos d$ and $\langle XZ\rangle=\sin d$. Hence

$$
 M=\frac1\pi\int_0^\pi \frac{1-\cos d}{2}\,dx,\qquad
 Q=\frac12+\frac1\pi\int_0^\pi \frac{\sin d}{2}\,dx .
$$

These are two components of the mean phasor. A classical calculation of that phasor gives the same means if the corresponding analyzer responses are supplied. Each local outcome is fair. Only the joint products contain this information. Under the additional minimal path law the mean number of Alice changes is $F=\int_0^\pi |\sin d|\,dx/2$. When Alice never trails, $Q=1/2+F/\pi$. In the observable argument this last integral is simply geometry.

## Exact region for one schedule

Let $u=|d|$, $m(u)=(1-\cos u)/2$ and $f(u)=\sin u/2$ with the division outside the sine. Define

$$
 a(h)=\frac{h-\sin h}{2\pi},\quad
 b(h)=a(h)+\frac{\pi-h}{\pi}m(h),\quad
 c(h)=\frac{1-\cos h}{2},\quad
 e(h)=c(h)+(\pi-h)f(h).
$$

For monotone, absolutely continuous half-turns with rests, even if the lead changes sides, the complete range is

$$
 0\le M\le\tfrac12,\qquad
 c(a^{-1}(M))\le F\le e(b^{-1}(M)).
$$

For a fixed lead this is a region for ordinary observations via $F=\pi(Q-1/2)$. Use the continuous inverses on $[0,\pi]$. Both $a,b$ are strictly increasing, with $b'(h)=(\pi-h)\sin h/(2\pi)$.

**Why a lag has a cost.** Let $k$ be the maximum absolute lag. The measure of $u$ weighted by $d\alpha$ has total mass $\pi$. It contains at least one copy of ordinary length measure on $[0,k]$. Indeed for any nonnegative continuous test function $g$ and a positive peak, integrate $g(d)d\alpha\ge g(d)d(\alpha-\beta)$ from the previous tie to the peak. The right integral is $\int_0^k g(v)dv$ by the chain rule. For a negative peak integrate from the peak to the next tie, using $g(-d)$. The zero case is immediate. The remaining measure has mass $\pi-k$ supported in $[0,k]$. This gives $a(k)\le M\le b(k)$ and the maximum $1/2$.

**Least movement.** Put $h=a^{-1}(M)\ge k$. The ratio $f/m=\cot(u/2)$ decreases. The extra measure above the mandatory interval must carry the same mismatch integral as the missing interval from $k$ to $h$. It does so at smaller angles and hence at no lower cost in $f$. Thus $F\ge c(h)$. Track together for angle $\pi-h$, let Alice finish alone, then let Bob catch up.

**Most movement.** Put $v=b^{-1}(M)\le k$. The function $f(u)-\cot(v)m(u)$ has derivative $\sin(v-u)/(2\sin v)$ and is maximal at $v$ for interior $v$. After the mandatory length from zero through $v$, the best possible remaining measure for this linear combination is concentrated at $v$. The resulting $M$ is exactly $b(v)$, proving the upper bound for $F$. Alice advances alone to $v$, then both move at constant lag $v$ until she finishes. The endpoints follow by continuity.

**No gaps.** For any $v\le k\le h$ ascend to a lag $z\in[0,k]$, track for $\pi-k$, finish the ascent to $k$, then catch up. Choose $m(z)=\pi(M-a(k))/(\pi-k)$, feasible by the inequalities above. This varies continuously between the extremal costs. The case $k=\pi$ needs no tracking.

## Let the schedule change between launches

For one schedule the slope of the lower boundary versus $M$ is $\pi\cot(h/2)$, decreasing. It is concave and lies above the line joining its endpoints, $F=2M$. The upper boundary has decreasing slope $\pi\cot(v)$, so mixtures cannot improve it. **For arbitrary launch mixtures the exact lower boundary falls to $2M$.** Mix perfect synchrony with a completely staged turn of weight $2M$. Mixtures of this and a fixed upper example with the same $M$ fill the interval. This assumes the random stop is independent of which entire schedule was drawn.

At $M=.1$, a fixed schedule has $F$ between .527964 and .903073 approximately. The lower example uses $h=1.626753$ radians. The mixture gives .2. A failure of the lead assumption is consequential. Use two excursions of size $a^{-1}(.05)$ with opposite leaders and match the remaining part. The same $M=.1$ now gives $Q=.5$ on a perfectly repeatable program because the signed sines cancel.

## Reproduction and rejection rule

The linked script integrates Pauli product probabilities and edge currents by matrix exponentiation and adaptive quadrature. It tests both boundaries and intermediate schedules, 24 irregular paths, and all 184,756 orders with ten steps per dial. Equal histograms are cached. The lattice is a deterministic control. Analytic examples agree within $10^{-7}$. Count independent launches only for uncertainties.

For $n=8192$ per analyzer set $s=.01+\sqrt{\log(2000)/(2n)}=.031539$ approximately. Let $M_-$ be $\hat M-s$ clipped to $[0,.5]$. Reject the repeatable, Alice-leading model if

$$
 \hat Q+s < \tfrac12+c(a^{-1}(M_-))/\pi .
$$

Precalibrate timing, the absence of overtaking, input quality, axis orientation, losses and any dependence on analyzer choice. Keep all launches and log missing reports as zero successes. The total allowed binary probability bias is .01 for each analyzer. Two independent one-sided bounds give at most .001 false rejection under the stated assumptions. In 20,000 synthetic experiments per case (seed 75005), the fixed boundary and adverse fixed cases never rejected. The mixture rejected every time, or 19,922 times with adverse biases. The lead reversal also rejected every time. The last result shows why a rejection alone cannot establish random timing.

**Assessment.** With two calibration axes the calculation tests repeatability using geometry alone given the pair response law. No jump coordinates, phase-to-action conversion or universal detector are derived. The next check should remove the assumption that one clock stays ahead.
