# 72U · When one thermal fringe fixes the area law

[Index](README.md) · [Prior work and test design](fourthpower-protocol.md) · [Program](fourthpower.py) · [Data](fourthpower-data.csv) · [Held-out shapes](fourthpower-held.csv) · [Precision](fourthpower-precision.csv) · [Checks](fourthpower-checks.csv) · [Trials](fourthpower-trials.csv) · [Replay](README.md#replay)

**Watch how rapidly the interference pattern loses contrast when you shrink a square.** Halving its side divides its area by four. A small phase difference between two parts of the wave is proportional to area in the simplest models. The resulting contrast loss is quadratic in that phase difference. Its natural scale is therefore the **fourth power of the side**.

Here is a converse. Use a thermal mixture that puts some weight on every mode. Suppose finite mean energy limits the speed of the wave under either kind of push, and the pushes keep those states at finite energy with locally bounded cost. If the loss divided by side to the fourth approaches zero even on one sequence of shrinking squares, **all rectangles have perfect contrast and their phases are proportional to signed area**. No analyticity, common eigenmodes or assumption about the phase of the small square is required.

The conclusion has a cost. A laboratory can disprove a proposed phase law with a large loop. It cannot establish this exact limiting rate with finitely many counts. Also, full contrast alone allows zero phase on all loops.

![With any fixed oscillator cutoff there is a nonzero fourth-order error coefficient. The nominal full-oscillator phase can fail visibly on a larger square.](fourthpower.png)

## Statement and hypotheses

Use $\langle f,g\rangle$ linear in g, $U(s)=e^{isX}$ and $W(t)=e^{itY}$ for self-adjoint X and Y. Put
$$
 L(s,t)=U(s)W(t)U(-s)W(-t),\qquad
 F(h)=\operatorname{Tr}(\rho L(h,h)),\qquad
 p_*(h)=\frac{1-|F(h)|}{2}.
$$
This is the minimum dark probability when the bypass phase is scanned. The actual measurement is the fringe visibility $|F|$ of a balanced instrument, normalized independently of the test. Phase-dependent loss would change the formula.

Take a nonnegative reference Hamiltonian H in fixed energy units, with $Z=\operatorname{Tr} e^{-\beta H}<\infty$ for some $\beta>0$, and $\rho=e^{-\beta H}/Z$. Assume its mean energy is finite for physical preparation. Let $D=\operatorname{Dom}(I+H)^{1/2}$, with norm $\|f\|_D=\|(I+H)^{1/2}f\|$.

1. Every $f\in D$ is in both generator domains and $\|Xf\|+\|Yf\|\le C\|f\|_D$. This bounds the norm speed with respect to the signed pulse command. X and Y may each be unbounded.
2. Each pulse maps D into D, with bounded D-norm amplification on each bounded interval of command values, including inverses.

**Equivalence.** Under these assumptions,
$$
 \liminf_{h\downarrow0}\frac{p_*(h)}{h^4}=0
 \quad\Longleftrightarrow\quad
 L(s,t)=e^{-icst} I\quad\text{for all }s,t
$$
for some real c. A prescribed reference $e^{-ic_0h^2}$ whose dark probability meets the same condition fixes $c=c_0$. Visibility alone leaves c free. The Gibbs law is sufficient. More generally it suffices to have strictly positive weights on an orthonormal basis in D whose finite span is dense in the D norm. For the Gibbs choice this follows by spectral truncation, since its density is compact and injective.

## From one fringe to a commutator form

Write $L_h=L(h,h)$. For $f,g\in D$ set
$$
 B(f,g)=\langle Xf,Yg\rangle-\langle Yf,Xg\rangle .
$$
We first show
$$
 h^{-2}\langle f,(L_h-I)g\rangle\longrightarrow -B(f,g).
$$
Indeed $L_h-I=(UW-WU)U^\dagger W^\dagger$ with arguments h. In this matrix element replacing $U^\dagger W^\dagger g$ by g costs $o(h^2)$ because the vector difference is $O(h)$ and $(UW-WU)^\dagger f=o(h)$ by first derivatives. Expand $UW-WU=(U-I)(W-I)-(W-I)(U-I)$ and take first derivatives on opposite sides of each scalar product. No vector is assumed to be in the domain of XY or YX.

Along a sequence realizing the left side of the equivalence choose $z_h=F(h)/|F(h)|$ for sufficiently small h. For the eigenbasis $e_n$ with probabilities $w_n>0$,
$$
 \sum_n w_n\|(L_h-z_h I)e_n\|^2=4p_*(h)=o(h^4).
$$
For **each fixed n** the norm is $o(h^2)$. From one diagonal matrix element we get $(z_h-1)/h^2\to -ic$ where $ic=B(e_0,e_0)$ is purely imaginary. All matrix elements then give $B(e_i,e_j)=ic\,\delta_{ij}$. The speed hypothesis makes B continuous in the D norm, so $B(f,g)=ic\langle f,g\rangle$ on D. With a prescribed bypass the same proof uses that phase in place of the minimizing one. This is where the measured scalar rate enters the proof. No estimate uniform in n has been inferred from a thermal average.

## From the form to finite pulses

This is the [weak commutator and Ehrenfest step](fourthpower-protocol.md). For fixed g in D, $YU(s)g$ is weakly continuous. It is locally bounded by the two assumptions, and continuity against test vectors in $\operatorname{Dom}Y$ follows by moving Y to the other side. Density extends the result. Use strong differentiability of $U(s)f,U(s)g$ and this weak continuity, moving Y to the other argument when differentiating g. This yields
$$
 \frac{d}{ds}\langle U(s)f,YU(s)g\rangle
 =-i B(U(s)f,U(s)g)=c\langle f,g\rangle .
$$
Integrating and using density gives $YU(s)g=U(s)(Y+csI)g$ on D. Now $W(t)g\in D$, and differentiating $W(-t)U(s)W(t)g$ in norm gives $-ics$ times that vector. Thus $U(s)W(t)=e^{-icst}W(t)U(s)$ on D and by boundedness everywhere. Conversely that relation gives unit contrast identically. Reversing the order changes the sign. All phases here are dimensionless. Command units set the units of c.

## How the inference breaks

* **A big-O estimate is insufficient.** In dimension d compress the oscillator lowering matrix b to levels 0 through $d-1$. Let $X=(b+b^\dagger)/\sqrt2$, $Y=(b-b^\dagger)/(i\sqrt2)$. Then $[X,Y]=iB_0$, where $B_0=I-d|d-1\rangle\langle d-1|$. This is the standard truncated commutator. For fixed d, the unitary expansion gives $L_h=I-ih^2B_0+O(h^3)$ in norm. The minimizing phase has leading coefficient $\operatorname{Tr}\rho B_0=1-dw$ with w the top population. Squaring the vector discrepancy gives
$$
 \lim p_*(h)/h^4=d^2 w(1-w)/4,\qquad
 \lim p_{\rm fixed}(h)/h^4=d^2 w/4
$$
for fixed bypass $e^{-ih^2}$. The first expression is one quarter of the variance of $B_0$. Any strictly positive thermal weights give a nonzero coefficient when $d\ge2$. A scalar commutator at every scale in finite dimension would have c zero by determinants.
* **A ground input is insufficient.** It misses the top level for $d\ge2$, so even the fixed-reference limit vanishes for that input. At eight levels, side 3, the ground input has dark probability .31457. Bad behavior at an unoccupied level can be reached by finite pulses.
* **Speed control matters.** In [72T](thermalcut.md) an interval indicator has finite energy but is outside the domain of the generator of continuous translations. All-orders precision fails to propagate.
* **Preservation of finite energy matters too.** On the same circle, instead take the positive closed form $\int_0^1(|f'|^2+e^{1/[x(1-x)]}|f|^2)\,dx$ on the intersection of periodic $H^1$ and the finite potential domain. This dense intersection contains smooth functions supported away from the seam. Completeness in the form norm follows from the two closed forms and their common Hilbert norm. Compact embedding and comparison with the periodic Laplacian give discrete spectrum and finite Gibbs sums and mean energy for every positive inverse temperature. Both generators, $-i\,d/dx$ and multiplication by $-x$, have the required speed bound. On the edge strip of width h the potential is at least $e^{1/h}$, so the thermal mass there is at most $e^{-1/h}\operatorname{Tr}(\rho H)$. The small-square rate holds. Reflection still gives the half-circle failure. Translating a smooth interior bump with nonzero value onto the seam takes it out of the form domain. This example replaces the previous energy with a different one. Neither counterexample assumes a freely propagating Maxwell field.
* **A scale still has to enter.** Commuting pulses give perfect visibility with $c=0$. On the full oscillator taking $X\mapsto aX$ changes c by the arbitrary real factor a. These pulses satisfy the hypotheses with $H=b^\dagger b$ because quadrature translations shift the oscillator amplitudes by finite constants on bounded intervals. The equivalence alone cannot select the physical size of an action unit.

## Checks and suggested instrument

Use number weights $w_n\propto e^{-n}$. The code verifies the top correction and the two squared-speed inequalities $X^2,Y^2\le2(N+I)$ with $N=b^\dagger b$ in every truncation. It exponentiates four pulses separately. Pulse reversal, unitarity and a commuting control pass to $10^{-10}$. A 57-digit matrix series at four and eight levels checks the direct exponentials. At $h=.001$ the relative discrepancy from the predicted coefficients there is below $2\times10^{-6}$.

The table preserves a numerical failure. At 16 levels and $h=.001$, subtracting the computed visibility from one gives zero while the squared vector difference divided by $h^4$ gives $1.238\times10^{-5}$. At 32 levels direct subtraction even gives a negative number. The norm calculation still tracks the 32-level limit there. At 64 levels both procedures lose the tiny signal at that step. Use the analytic result for asymptotics. No finite truncation is taken as proof of the infinite law.

For an experimental comparison, calibrate each pulse separately and the bypass against the full oscillator. Estimate a fringe by scanning the bypass on fresh preparations. For the registered finite test fix the bypass at $e^{-9i}$ and compare the eight-level pulse sequence with the full oscillator, both at side 3. The ideal predictions are .353299 and zero. With seed 72021 the simulated counts were 707 and zero per 2,000 launches. The former has fraction standard error .01069. The pilot and sides 1 and 2 were excluded from the decision. At least 200 dark records reject the specified full oscillator. With independent trials and total absolute bias at most .01, both binomial risks are below $1.1\times10^{-127}$. The hard part is establishing the pulse law and bias budget, including population spillover, thermal weights, inverse phases, imbalance and every missing trigger. Classical mode interference gives the same intensities. The finite experiment distinguishes two implementations only.

**Decision.** A fourth-order visibility condition with energy control yields the exact area form using two ordinary derivatives on separate vectors. This is simpler than assuming analytic vectors, but the limiting data, domain and speed bounds are substantial premises. No nonzero action, energy spectrum or unique detector event follows from visibility alone.
