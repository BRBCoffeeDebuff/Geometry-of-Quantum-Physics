# 17 · Could the limiting curve have hidden islands?

At a short sweep time, both almost-matched pitches and some very different pitches produce a split. Looking only near the match misses part of the effect. At long times, [Note 14](edge.md) zooms in on progressively closer pitches. We can now say exactly how many regions survive in that limiting picture. **There is one interval for each tested pulse shape.** This conclusion uses bounds between samples, all the way out to infinite detuning. It does not assert a particular finite time beyond which every extra region has disappeared.

## What this fixes

Let the larger normalized deposit be $M$, with the same lossless binary model, equal links and fixed $0<p<1$. Write $n=4$ for the original quadratic taper and $n=2$ for the linear control. With $A=.16\pi^n/.7$, define $k=(d_1-d_2)T^{n/(n+1)}/A^{1/(n+1)}$. The entire limiting region with $M\le.75$ is $[-k_*,k_*]$. Hence

$$\lim_{T\to\infty}T^{n/(n+1)}\Pr(M\le.75)=8p(1-p)A^{1/(n+1)}k_*.$$

The same limit holds with the additional requirement that both deposits reach .20. The probability is over uniform shares. These intervals bound deterministic model constants, with no laboratory uncertainty in them.

Link | Positive boundary, certified | Probability coefficient for 70/30, outward rounded
---|---:|---:
Quadratic | 1.37125 to 1.37175 | 4.2849 to 4.2866
Linear | .83310 to .83360 | 1.8356 to 1.8368

For example at 70/30 the leading term for the original pulse is about $4.286/T^{4/5}$. At 131072 that gives roughly .03452% against the two-crossing width .03446% in the full sweep. The small difference exceeds the numerical uncertainty in the leading term. A limiting coefficient gives no finite-time error bar. At 32 even the topology of the set differs, as [the original crossings](crossings.csv) show.

The earlier estimate assumed a single pair of crossings for its numerical proxy. That assumption has been removed for the leading coefficient. No new physical law has entered. [Search, comparison and failure criteria](followup-plan.md) · [Bounds](root-bounds.csv) · [All cells](root-cells.csv) · [Independent checks](root-checks.csv)

## Proof with reproducible arithmetic

Use the Note 14 limiting two-state equation. In ordinary Bloch coordinates let $r=(2\Re(\bar B D),2\Im(\bar B D),|B|^2-|D|^2)$ and $h=(-k,0,y^n)$. Then $r'=h\times r$ with $y$ decreasing from infinity to zero. Set $f(k)=-r_x(0)$. The larger port is $(1+|f|)/2$. Changing the sign of $k$ rotates $r$ by $\pi$ around the third axis, so $f$ is odd. At $k=0$ the bright state is exact. It suffices to cover $k>0$.

### Infinite tails

Let $g=h/|h|$, $v=-h\times g'/|h|^2$. Since $h\times v=g'$, the trial $g+v$ has residual $v'$. The vector $v$ lies along a fixed direction with magnitude

$$V(y)=\frac{nk\,y^{n-1}}{(k^2+y^{2n})^{3/2}}.$$

This vanishes at both ends and has just one maximum (differentiate its logarithm). At infinity the prescribed ray tends to $g$. Orthogonal propagation gives $\|r(y)-g(y)\|\le V(y)+\int_y^\infty |V'|$. At zero this is at most $2n k^{-(n+1)/n}$ by setting $y=k^{1/n}z$ and bounding $z^{n-1}/(1+z^{2n})^{3/2}\le1$. For $k\ge8$ the error is strictly below 1 in both cases. Since $g(0)=(-1,0,0)$ and both vectors are unit, $2-2f<1$. Thus the full outer tail is excluded.

On $0\le k\le8$ truncate at $R=4$ for $n=4$ or $R=10$ for $n=2$. Here $R^n\ge8$, so $V$ decreases for $y\ge R$. Launch the finite solution at $g(R)$ and call the result $f_R$. The cutoff error is at most $E(k)=2nk/R^{2n+1}$. To control the slope too, set $e=r-g$. Then $e'=h\times e-g'$. Differentiating with respect to $k$ adds forcing $h_k\times e-\partial_k g'$. On the tail $\|e\|\le2nk/y^{2n+1}$. The direction angle $\arctan(k/y^n)$ gives $\|\partial_k g'\|\le n/y^{n+1}+nk/y^{2n+1}$. Integrating bounds $\|\partial_k e(R)\|$ by $R^{-n}+3k/(2R^{2n})$. This differentiation can first be done on a finite tail with terminal condition $e(L)=0$. The same bound on $e$ holds there by the residual argument including $V(L)$. The differentiated integrals converge uniformly on compact $k$ intervals by these integrable majorants and uniform convergence of the original trajectories on finite intervals. Propagating over the last length $R$ adds at most $R E(k)$ to the derivative error. Thus

$$|f'-f_R'|\le R^{-n}+(2n+3/2)k/R^{2n}.$$

### Between detuning samples

For the finite solution, the initial first and second derivatives with respect to $k$ have norms at most $R^{-n}$ and $3R^{-2n}$ by differentiating the direction angle. The generator is linear in $k$ with derivative norm 1. Variation of constants first bounds the derivative at elapsed length $s$ by $R^{-n}+s$. Integrating twice that bound gives $|f_R''|\le H=(R+2R^{-n})^2$.

On a cell $[l,u]$ the chord through the computed endpoint values has maximum error at most

$$\max(\epsilon_l,\epsilon_u)+H(u-l)^2/8+E(u),$$

where $\epsilon$ bounds endpoint integration error. Subdivide until the chord and its error band stay inside $(-.5,.5)$ or above .5. The two open root brackets are handled separately. At each bracket $[a,b]$, the two endpoint bands lie on opposite sides of .5. A lower bound for $f'$ throughout is the computed secant slope minus $(\epsilon_a+\epsilon_b)/(b-a)$, minus $H(b-a)/2$ by averaging distances to the other points, minus the derivative cutoff bound at $b$. The resulting lower bounds exceed .305 for the original taper and .481 for the control. The left endpoint is positive with error included. This proves uniqueness inside each bracket without assuming monotonicity globally.

### Auditing the code

[boundary.py](boundary.py) uses Python integers and fractions. It covers the two complements with 40 and 90 certified cells respectively. Output margins and diagnostics are converted to floats only after the inequalities have been checked. The positive root endpoints in the CSV are exact rationals.

* Start with a normalized vector proportional to $(-p,0,w)$ for $k=p/q$ and $w=qR^n$. With $S=10^{23}$, rounding the scaled norm down by less than one via integer square root contributes less than $2/S$ in vector norm. Flooring two components adds less than $2/S$.
* In local time $t\in[0,1]$ write $y=(j-t)/d$. The exact polynomial generator has coefficients from $(j-t)^n/d^{n+1}$ and $k/d$, with signs reversed for decreasing $y$. Build a degree-22 vector by direct Taylor recursion. Flooring a degree-$i$ coefficient costs at most $i/S$ in the corresponding derivative residual. Sum over the three coordinates. For residual degrees at least 22 the derivative vanishes. The code sums absolute products of all generator and polynomial coefficients reaching those degrees, rounding the resulting bound up. Orthogonal propagation adds the unit-interval residual bounds without amplification. Each next initial value is the exact sum of the stored coefficients. This is a computer-assisted proof subject to code correctness.
* [boundary_checks.py](boundary_checks.py) repeats the complete cover at cutoffs 5 and 12. Separately it uses complex amplitudes, numerical eigensystem initialization and DOP853 at the eight held-out cases. The largest same-cutoff discrepancy was below $1.5\times10^{-12}$. Reversing the coupling reverses the signed imbalance in every case. Measuring only its magnitude would miss that error.

Run **python3 boundary.py** and **python3 boundary_checks.py** in this directory with assertions enabled. Only the second needs NumPy and SciPy as in pinned.txt. No seeds or fits. Both ordinary wave and quantum column calculations make the same prediction. For a physical test use calibrated individual deposits and retain the central meter as in [Note 16](experiments.md). A finite-time discrepancy with the leading term alone does not reject the device.
