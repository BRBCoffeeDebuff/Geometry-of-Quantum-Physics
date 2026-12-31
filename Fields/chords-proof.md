# 26R · Whole records from equal mixtures

[Read the experiment first](chords.md) · [Literature and predeclared comparisons](chords-protocol.md)

## What is guaranteed

Fix one instrument, including its controls and stopping rule. For each pure preparation $u\in S^2$, let $F(u)$ be a probability measure on the **same measurable space** of complete records. Include a terminal binary label, A or B. The record may contain a nonarrival flag, a continuous trajectory, or a stopped prefix. Assign a terminal label on all launches, counting errors from a default label. No fair sampling. Set $n$ and $-n$ to the definite A and B inputs.

* **Preparation.** A private independent fair choice gives the average of the laws. If $a+b=c+d$ for unit vectors, require the total variation distance between $(F(a)+F(b))/2$ and $(F(c)+F(d))/2$ to be at most $\delta$. All four states can be prepared without a correlated side channel. Only specific pairs will be needed for a finite test.
* **Readout.** Write $e_A=F(n)(B)$ and $e_B=F(-n)(A)$. Assume $\bar e=(e_A+e_B)/2\le\eta\le1/2$.
* **Coordinates.** $z=n\cdot u$, $p=(1+z)/2$, $r=\sqrt{1-z^2}=2\sqrt{p(1-p)}$. The dimensionless share $p$ is a coordinate fixed by wave calibration. Calling it a probability at the start would assume what we seek. All errors below are absolute probabilities. For a signed zero-mass measure use $\|D\|=\sup_E|D(E)|$, the probability convention for total variation.

**Conditional result.** For each depth $m\ge1$ put $\Delta=13\delta/2+2^{1-m}$. Then

$$
\left\|F(u)-pF(n)-(1-p)F(-n)\right\|
\ \le\ \min\{1,\ \Delta+r\sqrt{(\eta+2\Delta)(1-\eta+2\Delta)}\}.
$$

At most $5(9m+1)$ equal-midpoint comparisons suffice per target input with budgets fixed in advance. If they hold for all pairs, let $m\to\infty$. At the poles the left side vanishes identically. No continuity of $u\mapsto F(u)$, phase blindness, input probability formula, or state update is used. With both errors zero we obtain the entire mixture law. A useful feature of the proof is its independence of record dimension.

## 1. Control an average over opposite phases

For any axis $n$ and perpendicular unit vector $w$, write $h=\sqrt{1-z^2}$ and define

$$
H_n(z,w)=\tfrac12[F(zn+hw)+F(zn-hw)],\qquad
M_n(z)=\tfrac{1+z}{2}F(n)+\tfrac{1-z}{2}F(-n).
$$

At a pole these agree. Otherwise choose $s=1$ for $z\ge0$ and $-1$ for $z<0$. Let $z'=2z-s$ and $h'=\sqrt{1-z'^2}$. Choose

$$
w'=\sqrt{\frac{|z|}{1+|z|}}\,w+\frac{n\times w}{\sqrt{1+|z|}},\qquad v=h'w'-hw .
$$

Then $|v|=h$ since $w\cdot w'=h'/(2h)$, including $z=0$ where $h'=0$. The points $zn+hw,zn+v$ have the same sum as $sn,z'n+h'w'$. Repeat with all transverse signs reversed. Average the two comparisons to place $(H_n(z,w)+H_n(z,v/h))/2$ within $\delta$ of $(F(sn)+H_n(z',w'))/2$. A third midpoint comparison puts the two $H$ terms on the left within $\delta$ of each other.

Thus the single $H_n(z,w)$ differs from the right side by at most $3\delta/2$. The same recursion for $M$ is exact. Iterate with the new height and direction. Each step halves the residual error and the terminal difference between probability measures is at most one. Hence

$$
\|H_n(z,w)-M_n(z)\|\le D=3\delta+2^{-m}.
$$

This takes at most $3m$ comparisons. The scalar, axially invariant bisection in [MacGregor, Lemma 2.5 and Theorem 2.6](https://hexagonmath.org/pdf/2612.05400v1#page=3) uses a single comparison per step. Assuming axial symmetry for the law would already remove the unknown phase effect.

## 2. Recover the phase term

Write $u=zn+rw$, $u'=zn-rw$, $V=(F(w)-F(-w))/2$. The observation about antipodes is

$$
\left\|\frac{F(u)-F(u')}{2}-\frac{H_w(r,n)-H_w(-r,n)}2\right\|\le\delta/2 .
$$

Expand the two $H$ terms. The remainder is half the difference between the antipodal averages for $u$ and $u'$, both centered at zero. This works for either sign of $z$. Apply step 1 to $H_n(z,w)$ and the two averages with axis $w$. Since $F(u)=H_n(z,w)+(F(u)-F(u'))/2$,

$$
\|F(zn\pm rw)-M_n(z)\mp rV\|\le 2D+\delta/2=\Delta .
$$

We have used at most $9m+1$ comparisons per input. This is where the second axis matters. A receiver without a definite final readout can be exactly affine and still have $V\ne0$, for example a lone bit with chance $(1+w\cdot u)/2$.

## 3. Use positivity near the poles

For an arbitrary record event $E$ replace it by its complement if necessary so that $V(E)\ge0$. Split it into disjoint events $E_A,E_B$ according to final label. Use $\bar E_A,\bar E_B$ for the corresponding parts of its complement. Take $0<\beta\le1/2$ and $b=2\sqrt{\beta(1-\beta)}$. At $p=\beta$ with transverse direction $-w$, positivity gives

$$
b V(E_A)\le \beta F(n)(E_A)+(1-\beta)F(-n)(E_A)+\Delta .
$$

At $p=1-\beta$ apply the same inequality to $E_B$ with the pole weights exchanged. At both heights use $+w$ for the respective complements, which changes the sign on the left. Adding all four inequalities gives

$$
2b V(E)\le 2[\beta(1-\bar e)+(1-\beta)\bar e]+4\Delta .
$$

Since $1-2\beta\ge0$, substitute $\eta$ for $\bar e$. The right side divided by $2b$ is minimized at $\beta=(\eta+2\Delta)/(1+4\Delta)$ by balancing the two terms proportional to $\sqrt{\beta/(1-\beta)}$ and its reciprocal. This yields the square root in the result. A zero numerator is handled by taking the limit. Including the target uses five applications of step 2. For a single event one can calibrate the relevant subevents and complements simultaneously. For the uniform claim the input comparison must cover **all** measurable events.

## What the exact result buys

Let $P_A,P_B$ be the history marginals on the two pole inputs, and let $f_A,f_B$ be densities of a chosen prefix with respect to the sum of its pole laws. If the model has a consistent family of prefixes and a final label on the same record, at zero errors the probability of eventual A given that prefix is

$$
\frac{p f_A}{p f_A+(1-p) f_B}
$$

where the denominator is positive. This is a martingale as the record grows by the tower property. It concerns a fixed experiment. It cannot identify what a different final measurement would have done, or control rare postselected errors with the same unconditional bound.

**Conventional comparison.** Assume a two-dimensional quantum instrument. For any event $E$, the effect of $E_A$ lies between zero and the sharp rank-one path effect $|A\rangle\langle A|$. It is a scalar multiple of that projector by positivity. The B term gives the other scalar. Adding gives the exact formula immediately. The [earlier compatibility results](chords-protocol.md#prior-work) also explain the sensitivity to leakage. The chord route exchanges a measurement representation for a strong operational assumption about mixing. A classical model that samples A with probability $p$ and then generates the corresponding pole record realizes exactly the same distribution. No hidden path is identified by this equality.

## Two failures that look almost identical

Choose the first bit fairly and set the second equal to it for $s=+1$, opposite for $s=-1$. Both bit marginals are fair on every input. Write $\ell$ for the final label, $x=r\cos\phi$ for the component on a fixed transverse axis and $p_A=p,p_B=1-p$.

**Ordinary misalignment.** Choose a fair sign $t$. Rotate the amplitudes by

$$
U_t=\begin{pmatrix}\sqrt{1-e}&t\sqrt e\\-t\sqrt e&\sqrt{1-e}\end{pmatrix}.
$$

Read the path. Store the result, use $s=t$ for A and $s=-t$ for B, and print the stored label last. Squaring the amplitudes gives

$$
P(\ell,s)=[(1-e)p_\ell+e(1-p_\ell)+s\sqrt{e(1-e)}\,x]/2.
$$

All midpoint tests are exact. The label margin on definite inputs has error $e$. At $x=r$ the agreement excess alone attains the total variation bound as $m\to\infty$ with $\delta=0$, $\eta=e$. At $e=0.0025$, equality of bits has probability 0.54993746 at $x=1$ versus 0.5 on the poles. A classical wave mixer plus an intensity-weighted randomized readout can simulate this comparison.

**Deliberately nonlinear response.** For $k=\sqrt{\delta(1+\delta)}\le1/2$, put

$$
P(\ell,s)=[p_\ell+s\,\mathrm{clip}(kx,-p_\ell,p_\ell)]/2 .
$$

The final label is correct on the poles and has exactly the intensity margin everywhere. The two bits separately and the final label separately obey all perfect midpoint tests. The full record can violate them. Before clipping, the signed law is affine. At most one label needs clipping, and the maximum overshoot is

$$
\max_{-1\le z\le1}\left[k\sqrt{1-z^2}-(1-|z|)/2\right]
=\sqrt{k^2+1/4}-1/2=\delta.
$$

Thus the distance to that signed law is at most $\delta/2$, and the discrepancy of any two midpoint averages is at most $\delta$. At $x=1$ the excess agreement is $k$, or 0.05006246 for $\delta=0.0025$. A bound linear in $\delta$ at zero pole error is impossible, although the constant in our upper bound may be improvable. A witness for the small errors tested uses A and the point $(\sqrt{1-z_*^2},0,z_*)$, $z_*=-1/\sqrt{1+4k^2}$. Compare with the pair at their midpoint displaced oppositely in the y direction to reach the sphere. Only the starred point clips, giving distance $\delta/4$.

## Independent checks

Run with the [pinned Python environment and sequence](README.md#reproduction) from the repository root.

~~~sh
python3 -B Fields/chords.py
python3 -B Fields/chords_plot.py
~~~

* [Response checks](chords-errors.csv) use a separate complex amplitude rotation for the conventional model. They test the two bit marginals, normalization, paired midpoints, unit radii, equatorial limits and held-out phases to $10^{-10}$. The 4,096 random comparisons (seed 261800) and the analytic witness probe the toy response independently of the proof recursion. They are diagnostics only.
* [Depth checks](chords-depth.csv) separate the maximum observed comparison discrepancy from the theorem's allowed **output** distance. With ideal budgets the depth-8 equatorial test on the nonlinear control sees no discrepancy in 296 comparisons. Its output bound is still 0.133785. At depth 16 one comparison differs by 0.0007211, invalidating that zero-error premise. Depth changes the test locations through $\beta$. These sets need not nest. The [example list of four endpoints per comparison](chords-settings.csv) uses the allowed $\delta=0.0025$ design at depth 8, a different calibration. The script regenerates all lists.
* [Counts](chords-counts.csv) are multinomial draws with seed 261801 and $N=100000$ launches per input. The one primary comparison uses a simultaneous 99% Hoeffding band for three rates and a stipulated absolute bias of 0.002 per rate. With $t_N=\sqrt{\log(600)/(2N)}+0.002$ the gap uncertainty is $2t_N$. Reject the exact conjunction if the gap exceeds $2t_N$ in magnitude. For a true excess 0.05, $4t_N<0.05$ suffices on the same coverage event, giving [29,012 per input](chords-test.csv). No other scanned parameter is a second detection claim.
* This count calculation covers the **three-rate test only**. A noisy receiver also needs independent upper limits for $\eta,\delta$ and preparation errors. For $K$ predeclared scalar calibration rates with independent trials per rate, split the family error between calibration and comparison. Use $\sqrt{\log(2K/\alpha_{\rm cal})/(2N_{\rm cal})}$ plus systematic error per calibration rate and propagate worst cases through all averages. For an eight-symbol record one may bound all subsets or sum absolute cell errors and halve. Use $\log(6/\alpha_{\rm test})$ in the three-rate formula. A finite partition of a continuous history only warrants a claim for that partition. Without a response regularity assumption, an input angle tolerance alone cannot bound an arbitrary noncontinuous law. Calibration over the actual preparation uncertainty range is essential. Nothing here establishes such laboratory calibration.
