# 76V · How much action can hide between the lines?

[Index](README.md) · [Prior work and test design](betweenlines-protocol.md) · [Program](betweenlines.py) · [Data](betweenlines-data.csv) · [Assignments](betweenlines-assignment.csv) · [Solvers](betweenlines-solver.csv) · [Trials](betweenlines-trials.csv) · [Replay](README.md#replay)

**Both meters can report a perfect exchange on every trial while the stored action is wrong by nearly 41% of a bin width in root mean square.** This is possible with smooth, reversible classical waves at a common frequency. Their total action is conserved exactly. The effect depends on what the meters resolve.

Take two readings, 1.2 and 3.8. The instruments display the whole numbers 1 and 3. A perfect exchange stores 1.2 and returns 3.8. Storing 1.8 and returning 3.2 gives the same displays and the same total. Across many trials the hidden deviations can be large.

![The stored and input actions always occupy the same square, while their true values differ. Randomly shifting two scales recovers the mean square error.](betweenlines.png)

The orange diagonal is perfect transfer. Every blue point belongs to the same pair of displayed bins as a point on that line. In the most accurate approximation to the limiting construction, **all 262,144 simulated trials** kept both expected labels. The mean square error was .16276 in squared bin widths. The sharp ceiling is $1/6$. The two-shift estimate was .16209.

The [finite level result](firstgap.md) survives for genuine levels. It cannot be applied to the integers printed by an instrument just because its display is digital.

## What a single fixed scale can hide

Let $x,c$ be the independent incident and old memory actions of two resonant oscillators. Sample both uniformly on $[0,mw)$, $m$ a positive integer, with independent uniform phases. Each meter gives the integer part after division by its bin width $w$. The stored and returned actions are $z,y$ respectively. Assume a bijection preserving phase volume on this domain up to null sets, conserving $x+c=z+y$, with perfect displayed labels
$$
 \lfloor z/w\rfloor=\lfloor x/w\rfloor,\qquad
 \lfloor y/w\rfloor=\lfloor c/w\rfloor.
$$
The free energy is $\omega(x+c)$ at angular frequency $\omega$. Errors in energy squared are obtained by multiplying action errors by $\omega^2$. A discrete exchange of the two bin centers and a continuous exchange have exactly the same joint distribution of the four fixed labels. Only the coarse preparations are held identical here. An independently certified exact launch action would be additional information.

Write $u,v,r,s$ for the within-bin remainders of $x,c,z,y$ in action units. We have $u+v=r+s$. The output pair is uniform and independent because the full phase volume is preserved. Consequently
$$
 \boxed{E[(z-x)^2]+E[(r-v)^2]=E[(u-v)^2]=w^2/6.}
$$
Indeed $(r-u)^2+(r-v)^2-(u-v)^2=2(uv-rs)$ and the two product expectations agree. The same reasoning holds inside each particular pair of bins. It needs no assumption that a point follows a shortest trajectory. It gives both the ceiling and a stability statement. Near the ceiling the memory must have taken nearly the old memory's own fractional part, in mean square.

Equality requires $r=v$ and $s=u$ almost surely. Exchanging only the whole-number parts realizes it measurably. For $m\ge2$ this exact assignment jumps at internal bin boundaries, so continuity precludes equality on the whole physical domain. Indeed, continuity and full support force equality on every bin interior, yielding incompatible limits at an edge. For one bin, doing nothing already attains equality. Reversing just the stored remainder, $r=w-u$, $s=v$, gives twice the ceiling but violates conservation. No such control is admitted in the bound.

## Can smooth Hamiltonian motion get that close?

Yes, as a supremum without a fixed control complexity limit. The following construction concerns classical action and angle coordinates. It has no hidden register. It uses the meter spacing in the interaction design and is a failure test for inference. It makes no claim to be a law of light.

1. Use ordinary exchange first, giving $z=x$, $y=c$. A resonant two-mode mixing Hamiltonian proportional to $a^*b+b^*a$ for integrated coupling $\pi/2$ exchanges the complex amplitudes up to phases. The endpoints preserve the action square. The intermediate free actions can temporarily leave that square. The oscillators themselves have no hard wall there.
2. In the output cell with indices $i,j$, put $t=(z+y)/w-i-j\in(0,2)$ and $d=\min(t,2-t)$. At fixed total the allowed $z$ interval has center $w(i+t/2)$ and half-width $b=wd/2$. Use
$$
 Q=(z-w(i+t/2))/b,\qquad P=(\phi_z-\phi_y)/\pi
$$
with the relative angle on its principal branch. Both coordinates range from $-1$ to $1$. The original canonical one-form is $z\,d(\phi_z-\phi_y)+(z+y)\,d\phi_y$. Thus $z$ is the action conjugate to the relative angle, and the common angle is cyclic. Use it as a spectator coordinate whose change follows from the full Hamiltonian.
3. Set $S=(Q^{2k}+P^{2k})^{1/k}$ for a positive integer $k$. The area enclosed by $S\le s$ in the reduced plane is $A_k s$ where $A_k=4\Gamma(1+1/(2k))^2/\Gamma(1+1/k)$. The Hamiltonian $S$ has period $A_k$ in these area coordinates by differentiating enclosed area, or integrating arclength divided by gradient. Central symmetry gives an exact inversion after half a period. This uses the [constant period construction familiar in mixing](betweenlines-protocol.md).
4. For $0<\epsilon<1/4$ use a smooth switch $g(a)$ zero for $a\le0$, one for $a\ge1$ and equal to $e^{-1/a}/(e^{-1/a}+e^{-1/(1-a)})$ in between. Write $C(h)=g(2h/\epsilon-1)g(2(1-h)/\epsilon-1)$. Choose $F(s)=-\int_s^1 C(v)\,dv$. Use the time-integrated Hamiltonian
$$
 G=b\pi \,(A_k/2)\, C(d) F(S)
$$
for unit parameter duration. It has action units. More generally multiply by a smooth time envelope of integral one, giving an ordinary Hamiltonian. Since $G$ is independent of the common angle, the sum of actions is conserved at all times. The factor $b\pi$ cancels the coordinate area scale. The reduced equations are
$$
 (\dot Q,\dot P)=\frac{A_k}{2} C(d) C(S)(-\partial_P S,\partial_Q S).
$$
Here the rate factors stay constant on each orbit. The cutoff makes $G$ constant in the reduced coordinates near the nonsmooth center, zero near the edges and angle seam, and zero near the corners and the kink $t=1$. Extension by zero outside the cells is smooth, including near zero actions. The full flow is Hamiltonian and preserves Liouville volume. It cannot leave a cell. Points on its edges keep their exchanged actions.

For almost every starting point, as $k\to\infty$ and $\epsilon\downarrow0$ both switches eventually equal one because $S\to\max(Q^2,P^2)$ in the interior. Thus $(Q,P)$ goes to $(-Q,-P)$, making $r=v$. The squared error is bounded by $w^2$, so dominated convergence gives the sharp limit. The transition regions narrow, with no uniform derivative bound assumed. A real apparatus with limited control strength, harmonics or timing precision could have a lower ceiling.

## How to reveal it

Measure the same action pair $x,z$ with two independent offsets drawn uniformly from one bin width. Each offset is **shared** between the two readings and chosen independently of the dynamics. For a given pair separated by less than $w$, the probability of a label change at one offset is $|z-x|/w$. The probability both offsets flag the pair is $(z-x)^2/w^2$. This is the scalar case of [known two-dither quantization](betweenlines-protocol.md). Reusing one offset twice would give the first absolute moment instead. In the final smooth example that control gives .32692, about twice the intended statistic.

A wave bench could retain calibrated analog readings before quantization and apply the two thresholds to the same pair. Two independently set comparators on the same nondestructive signal would also work. If the final memory is inaccessible, log $c,y$ instead since $|y-c|=|z-x|$ under balance. Fresh repetitions with unrelated actions cannot be paired this way. Existing integer-only records cannot be repaired by shifting thresholds in software. Energy measurements on fragile quantum states require an independently justified instrument.

One declared test rejects perfect transfer for **at least 36 double flags in 2,000 independent trials**. Count every missed comparison adversely for the null and include its rate in calibration. Certify the total probability bias at most .01 with risk .001 using common-input splits, known action differences, comparator independence, timing and gain checks. The exact binomial tail at .01 is .000754. At mean square .10 in squared widths with adverse bias the miss probability is below $3\times10^{-42}$. This tests the exchange law and instrument assumptions. Exact continuous exchange and perfect discrete exchange both give zero. The experiment alone cannot establish discreteness.

## Reproduction and limitations

Run **python3 LocalExchange/betweenlines.py** under [replay](README.md#replay). Seed 76022 with 76023 for an additional high-order solver stress test. The [assignment solver](betweenlines-assignment.csv) maximizes squared differences on each fixed-sum diagonal for $n$ evenly spaced sublevels per bin, finding $(1-n^{-2})/6$ through $n=128$. This follows separately by reversing each diagonal, which exchanges the two sublevels.

The [direct differential solver](betweenlines-solver.csv) integrates the vector field without the desired endpoint. The ensemble method advances the swept polar area using quadrature and interpolation. For $k=24$, tightening the differential tolerance from $10^{-7}$ to $10^{-11}$ and comparing at 65,536 angular intervals brought the maximum test discrepancy from $4.3\times10^{-6}$ to $3.4\times10^{-9}$ or less. Refining the ensemble grid from 16,384 to 65,536 changed normalized coordinates by at most $1.7\times10^{-7}$ on that sample. Maximum action balance error was below $10^{-14}$ bin widths for conservative examples. [Nested samples](betweenlines-data.csv) separate sampling scatter from quadrature error. At the largest design the standard error of the direct mean square is .00038. Its gap from $1/6$ mainly reflects the finite smooth design. The [campaigns](betweenlines-trials.csv) check the decision rule. These are simulations throughout.

No extra time coordinate or spacetime path is used here. Resolve a finite list of thresholds more finely and a sufficiently adaptable continuous device can still have structure between them. The proof assumes unrestricted smooth controls designed for one grid. How large an error survives a measured limit on the rate at which the response can change?
