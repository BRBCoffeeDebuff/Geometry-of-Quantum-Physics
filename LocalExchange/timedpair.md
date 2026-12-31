# 66Y · When a small timing clue gives a sure answer

[Index](README.md) · [Prior work and test design](timedpair-protocol.md) · [Program](timedpair.py) · [Data](timedpair-data.csv) · [Certificate](timedpair-certificate.csv) · [Scan](timedpair-scan.csv) · [Trials](timedpair-trials.csv) · [Replay](README.md#replay)

A lamp can use the arrival time of a pulse to guess which other lamp is active. Give it a hint so weak that the best guess is right only 55% of the time. How often can the three lamps arrange that just one of the active pair lights?

**72.67% with a uniform timing shift. 70% with a Gaussian timing shift.** Both hints are equally good for guessing the partner. The uniform window has a short interval where a guess is certain. Two lamps can each take advantage of a rare sure answer. A Gaussian tail supports a different tradeoff.

![Shifted windows overlap except at two edges. The two resulting bounds differ for the same total variation distance](timedpair.png)

We assume independent private delays, applied **after** recombination, with no readable copy left at the lamp. The pulse shape and other features carry no extra clue at fixed shared instructions. The [earlier noise study](../Absorption/noise.md) explains why these conditions cannot be inferred just from similar timestamp histograms.

## The three-lamp optimization

Use the three equally likely pairs of [66W](watchedtap.md). Condition on all prior randomness, independent of the chosen pair. At each active station the input law depends on its partner. Conditional on these prior variables and the pair, the two fresh observations are independent. Let $S$ be the sum over the three pairs of the probability of different answers. The score is $S/3$. The inactive output is recorded and does not enter this score.

**Reduction.** An optimum can always be attained with one lamp giving a constant answer when active. To see why, use spins $+1,-1$. Each station has two conditional mean spins, one when facing each other station. For any pair the disagreement probability is half of one minus the product of its means. If a station faces two opponents whose means against it have the same weak sign, a constant opposite answer is optimal there.

Otherwise each station faces one positive and one negative mean. The six means contain three of each sign, so either one or three edges join opposite signs. With one such edge, $S\le2$, attainable with constants. With three, the odd cycle forces at least one lamp to change sign between its two partners. The sum of its incident disagreement probabilities is at most one plus half the difference in its means in absolute value. That last half-difference is at most the total variation distance between its two observation laws. The third edge contributes at most one. Two opposite constant lamps and a best partner test by the remaining lamp attain this upper bound. The argument works with suprema by approximation and also after mixing over prior randomness.

Fix the constant lamp to say yes by flipping all labels if necessary. Write $p,q$ for the other two probabilities of yes when facing each other and $g_1(p),g_2(q)$ for the smallest possible probabilities on their encounters with the constant lamp. These are ordinary binary testing curves, allowing randomized decisions. Thus the exact maximum, choosing also which lamp is constant, is

$$
 S_{\max}=2+\max_{p,q}\{p+q-2pq-g_1(p)-g_2(q)\}.
$$

Equal-prior guessing accuracy alone gives just the largest possible vertical separation $r=\max_p[p-g(p)]$ for one test, namely total variation. Guessing succeeds with probability $(1+r)/2$.

## Three ways to give the same clue

For equal window lengths displaced by fraction $r$ of their width, clipped at one, $g(p)=\max(0,p-r)$. Use the exclusive interval first. The gain is bilinear on each rectangle cut at $r$. Checking the corners gives $\max(r,2r(1-r))$. Two independent lamps can use the exclusive slivers when they face each other, always deferring to the constant lamp otherwise. With a symmetric two-valued hint the lower curve instead connects $(0,0),((1+r)/2,(1-r)/2),(1,1)$. The corner maximum is $r$. Exhaustive enumeration of all deterministic maps on the observed categories verifies both formulas at 101 values, and also the reduction in an unequal example with score $5/6$.

For normal timestamps of equal standard deviation with means separated by $d$ standard deviations, let $\Phi$ be the standard normal distribution function and $Q=1-\Phi$. The [known testing curve](timedpair-protocol.md) is $g(p)=\Phi(\Phi^{-1}(p)-d)$, with $r(d)=2\Phi(d/2)-1$. **The gain is exactly $r(d)$ at every separation.** The rest of this section gives a proof with a rational check on a bounded region. No assumption of a threshold-shaped detector is needed to reduce a binary test to its optimal curve.

If either $p$ or $q$ is at least half, the other contributes at most zero additional gain. Equality at gain $r$ is possible with $q=0,p=\Phi(d/2)$. Otherwise put $p=Q(s),q=Q(t)$ with $0\le s\le t$ and define $f_s(d)=Q(s)-Q(s+d)$. We need

$$
 f_s(d)+f_t(d)-2Q(s)Q(t)-r(d)\le0.
$$

* For $d\ge1.5$, $r(d)>.5$ and $p+q-2pq\le.5$. At zero the result is immediate.
* For $s\ge1.2$, both increments are at most $e^{-1.2^2/2}f_0(d)<r(d)/2$ by the normal density ratio.
* For $0<d\le.03$ and $s<1.2$, a violation would require $f_t(d)>2Q(s)Q(t)>.22Q(t)$. With $\phi$ the standard normal density, $f_t(d)\le d\phi(t)\le d(t+1)Q(t)$. The second bound follows by differentiating $Q(t)-\phi(t)/(1+t)$ and taking its limit at infinity. Hence $t>.19/d$, giving $Q(t)\le e^{-.19^2/(2d^2)}<.04d^3$ (the ratio to $d^3$ is increasing up to .03). But $r(d)-f_0(d)\ge d^3\phi(d)/8>.04d^3$, by integrating $\phi(u)-\phi(u+d/2)$ over $0\le u\le d/2$. This rules out a violation.
* For $d\ge.03$ and $t\ge5$, $Q(t)$ is below $r(.03)-f_0(.03)$ and $r(d)-f_0(d)$ is increasing.

On the remaining region take $s,t$ in intervals of length .1 with left endpoints $i,j$, and $d\in[l,h]$ with $h=\min(5l/4,1.5)$ starting at .03. An upper bound on an entire box is

$$
 f_i(l)-r(l)+f_j(h)-2Q(i+.1)Q(j+.1).
$$

Indeed $f_s(d)-r(d)$ decreases with $d$ since $\phi(s+d)\le\phi(d/2)$, and $f_t(d)$ increases. Both increments decrease with the respective starting point. The [integer check](timedpair-certificate.csv) proves strictly negative upper bounds on all 9,612 boxes. It encloses $1/\sqrt{2\pi}$ by Machin's identity and alternating arctangent series. It integrates the polynomial for $e^{-u^2/2}$ through order 128 in $u^2/2$, charging one unit of $10^{-18}$ per term for rounding plus the integrated absolute next term. The next-term bound follows from Taylor's integral remainder on the negative real axis. The [independent calculation](timedpair-data.csv) integrates the normal density and optimizes the second test at each first-test grid value. That numerical diagnostic is separate from the certificate.

## Instrument and the failed control

Use a calibrated post-mixer delay uniformly distributed over 10 ns at each active station, hiding a possible 1 ns shift between partner settings. The arrival point is relative to a common time reference, on top of a fixed propagation time. Keep the full gate including the union of the windows plus pulse, jitter and recovery margins. Calibrate dark probability over that whole gate. With the 66W noise model the expected mean is .822115. In 20,000 simulated trials the optical score is .82360, the uniform-delay strategy gives .72970 and exposing the private delay gives **one**. Subtracting the exposed random draw reveals the tag perfectly. Equal measured timing histograms cannot rule out this failure.

Retain all three bits, late or missing flags and timestamps. With independent settings and launches, adverse score error at most .012, and cutoff .772, the uniform model's false rejection risk is at most $\exp[-40000(.772-.012-2.18/3)^2]$. The specified optical miss risk is at most $\exp[-40000(.82211-.012-.772)^2]$. These bounds need independent control of timing laws conditional on prior information, fields outside the timed mode and any bypass. A two-point timing model and a Gaussian of the same total variation are comparison cases only.

The geometry of two entire timing distributions matters here. A single best-match number loses decision information. None of these imposed delays explains the origin of a photon or the time a real detector takes to switch.
