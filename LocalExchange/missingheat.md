# 65J · Identical phase histories can hide different stored energies

[Index](README.md) · [Prior work and test design](missingheat-protocol.md) · [Program](missingheat.py) · [Data](missingheat-data.csv) · [Random instruments](missingheat-check.csv) · [Trials](missingheat-trials.csv) · [Replay](README.md#replay)

Two receivers give the same answers about three pulses of light. Each produces a second label that used to tell us which color reached its meter. Even a final examination of everything the receiver can still use gives identical results. Yet the first receiver kept **four times** as much energy in its meter as the second.

Where did the rest go? An outgoing wave carried it off. A separate instrument measuring the meter itself can tell the receivers apart. The answers about phase, however accurate, cannot do that job.

![The contrasts of both adjacent comparisons stay flat as the energy allocation changes. The predicted independent energy readings separate.](missingheat.png)

This is a counterexample to inferring the amount kept from a phase record and a label. There is also a positive result. The limits on reading signs in [65G](clockreuse.md), comparing three pulses in [65H](nextsign.md) and continuing those comparisons in [65I](relaylimit.md) still hold with energy escaping on every pulse.

## An explicit ambiguity

Use energies in units of the gap $\hbar\Omega$ between matched low and high bands. The incoming energies are $1+x+j$, with $0\le x\le .1$ and band index $j=0,1$. On each pulse the source prepares $(L+S_i H)/\sqrt2$ with identical spectral envelopes on the shifted bands and independent secret uniform signs $S_i$. Use the three-step receiver of 65H. It puts energy $1+x+b$ into a fresh output, with $b=0,1$, and settles a sign answer $Y_i$.

Before that output is set aside, choose one fixed allocation $Q\in[0,1]$ and apply
$$
 |b,x\rangle\longmapsto
 e^{i\phi(b,x)}|Q\rangle_{\rm meter}
 |1+x+b-Q,b\rangle_{\rm out}|b\rangle_{\rm label}.
$$
The new meter starts empty, the label is degenerate in energy and the second ket carries all the remaining energy. For the worked comparison one can use the same meter with levels $0,1/4,1$ in all devices. The map includes a translation of a continuous spectrum with unit Jacobian on each band. It preserves inner products and energy and the outgoing energy is nonnegative. We assume an outgoing channel supporting these translations. The map specifies an isometry on the occupied input subspace. It does not explain how to build the contact.

For each observed $b,Y_i$, tracing the outgoing channel removes all different offsets and cancels the added phase. The unnormalized state map on the continuing memory is therefore identical for every chosen $Q$. Composing these maps proves equality of the **entire history law and conditional final memory**, even for later controls chosen using the visible history. This holds for each source sign sequence. An actual reading of $Q$ or later access to the outgoing wave changes the experiment. A label calibrated before redistribution is no longer a measurement of the energy retained afterward.

One can set $Q=0$ as well. With $Q=1$ and $Q=1/4$ the same marks accompany a factor of four in stored energy. The freedom to redistribute an unobserved output is [familiar](missingheat-protocol.md). In particular, a loss bound or an independent receiver calibration can rule out the counterexample. Preparing the pulse, switching the contact, maintaining the record, recharging a source and resetting the device are separate physical costs. The calculation contains no thermodynamic cycle or universal action quantum.

## Which phase limits survive arbitrary escape?

Allow an energy-conserving isometry each slot, with pointer readouts commuting with total energy. Only two memory energies $k=0,1$ persist, with any finite degeneracy including history. Fresh auxiliary systems are stationary and independent. Resolve each as a mixture of sharp energies $E$ (discrete spectra suffice here). Everything else leaves forever, including any escaped signal, heat, or inaccessible memory. Require an answer before the next pulse. Keep the source signs hidden until the end. The clock preparation for 65G has phase, while 65H and 65I start with stationary memory.

For final memory level $h$, the spent systems must carry total energy
$$
 E+1+x+r,\qquad r=j+k-h\in\{-1,0,1,2\}.
$$
For fixed $E$, only equal $r$ and equal $x$ can interfere after tracing those systems. This follows by separating the four disjoint spectral intervals and then using the energy spectral measure within each interval. Work at fixed offset and integrate with the common spectral weight. All estimates below also allow purifications of unobserved degeneracies with subsequent operations acting trivially on the added registers.

Compared with full capture there are two additional possibilities. The input with $j=k=0$ can leave on level 1, and the input with $j=k=1$ can leave on level 0. Both used to be forbidden. The two middle columns, $(j,k)=(0,1),(1,0)$, still have only $r=0,1$. Denote their norms for changing the old level by $\sin\alpha,\sin\beta$ respectively, on the normalized directions under consideration. The norms for retaining the level are the corresponding cosines.

### Reading the original clock

For each singular term of weight $c$ in the off-diagonal memory block $X=\rho_{1,0}$ the two middle columns alone contribute to the current sign contrast. The bound remains $c\sin(\alpha+\beta)$ by Cauchy–Schwarz in the two common spent energies. Average over the current secret sign to pass the memory onward. Only the same incoming color can contribute to the outgoing off-diagonal block. Equal $r$ then demands that the difference between the two old levels equal the difference between the two new ones. Both must stay put. The edge retention norms may have decreased from one, so the next trace norm contribution is at most $c(\cos\alpha+\cos\beta)/2$. A diagonal term supplies none.

Summing gives exactly the [65G recurrence](clockreuse.md) with $F_0=0$,
$$
 \max\sum_{i=1}^n\mathbb E[S_iY_i]=F_n/2,\qquad
 F_m=\max_{0\le\theta\le\pi/2}(\sin 2\theta+F_{m-1}\cos\theta).
$$
The original receiver is still admissible. Its total contrast grows like $\sqrt n$.

### Passing on a relative sign

Write $V_i=\mathbb E[S_{i-1}S_iY_i]$. From a definite old level $k$, only one pair of paths with different $j$ has the same spent energy. The edge stays on $k$ with norm $a$ and the opposite input exchanges to $1-k$ with norm $g$. Both have $r=k$. Each amplitude also gets the input factor $1/\sqrt2$. The other two paths have distinct $r$ and each is confined to one level. Hence changing the secret sign reverses just the off-diagonal block of the new memory. The sign average is level diagonal again.

The newly written trace norm is at most $ag/2\le g/2$. For a component with upper weight $p$ before the middle pulse, averaging over the previous sign therefore gives
$$
 |V_2|\le\sqrt{p(1-p)}\sin(\alpha+\beta),\qquad
 |V_3|\le[p\sin\alpha+(1-p)\sin\beta]/2
$$
as component bounds before mixing. The [three-pulse optimization](nextsign.md) still gives the sharp sum $.88008629652\ldots$.

### A long sequence

The [65I certificate](checks/relay_bound.py) used a normalized group with coherent amplitudes $1/\sqrt2,u/\sqrt2$ and remaining mass $(1-u^2)/2$ in definite levels. Here neither amplitude need be maximal, so simply setting $u=g$ would leave a gap in that proof.

Set $M=\max(a,g)$ and $u=\min(a,g)/M$ when $M>0$. For $M=0$ use $u=0$. Put the coherent pair into a group of weight $M^2$ and add definite-level mass $M^2(1-u^2)/2$ to this group. There is enough because the unused mass is $1-(a^2+g^2)/2$, exceeding the required amount by $1-M^2$. Give the normalized group value $u$ and the remaining definite-level terms value zero. The whole value is $M^2u=ag\le g$. This is a decomposition for a bound. The apparatus need never learn the group.

On the next pulse the normalized group contributes at most $u\sin(A+B)/2$ to the current contrast, with exchange norms $\sin A,\sin B$ on the smaller and larger directions. The next value is at most $(u^2\sin A+\sin B+1-u^2)/2$, since a new pair has value at most its exchange norm. The leftover definite-level terms have zero current contrast and next value at most one. Thus [65I, Eq. (1)](relaylimit.md) applies to the group and $.383<.404$ suffices on the remainder. For mean value $G_i\in[0,1]$ after step $i$, summing $V_{i+1}+.383(G_{i+1}-G_i)\le .404$ proves
$$
 \frac{1}{n-1}\sum_{i=2}^n V_i\le .404+\frac{.383}{n-1}.
$$
The attainable $.3863477340$ still leaves an open interval. These arguments give no extension of the measured energy constraints of [65E](tworeceipts.md) or [65F](depositpolygon.md). They rely on the single persistent gap, stationarity of new auxiliary systems and permanent loss of all spent systems. A hidden delay line or a phase reference in the controls would require a different analysis.

## Independent checks and the smallest discriminating measurement

Run **python3 -B missingheat.py** and **python3 -B checks/relay_bound.py** from this directory. Seed 65010. The program builds energy-resolved amplitudes and propagates unnormalized two by two memory matrices for all 512 joint histories of source signs, labels and pointer reports. For 4, 16, 64 and 256 midpoint cells, the worst joint trace distance including the final memory is below $2.2\times10^{-16}$ for the three allocations. Energy error is below $2.3\times10^{-16}$ in gap units. The common pair contrasts are .477511 and .402575. A quarter turn of the middle pulse changes the classical history distribution by .27971 in total variation and raises the distance including memory to .51169. The exact cancellation above covers continuous offsets. The grids check implementation and supply no trial counts.

For [200 independently generated three-step receivers](missingheat-check.csv) the average weight of the two extra energy branches on uniform input ranged from .123 to .389. The largest sums of absolute contrasts were .574 or less for the original clock and .295 or less for adjacent pairs. Neither random search tested sharpness. The attaining receivers and analytic inequalities do that for the finite tasks.

Read the first retained meter of each of 1,000 independent triples at a fixed time before reset. Independently calibrate the gap, empty state, losses, background heating, work supplied by the reader, cooling time and tails of the noise. Keep all triggers, score invalid readings as zero hits and cover their effects in the bias budget. With Gaussian error of standard deviation .10 gap units the probability of exceeding .75 is .9937903 for one unit and $2.87\times10^{-7}$ for a quarter. Reject the one-unit device below .70 hits per trigger. With .02 aggregate adverse bias, Hoeffding's bound on false rejection is below $e^{-149}$ and the miss bound at a quarter is below $e^{-924}$, plus calibration risk. The [synthetic draws](missingheat-trials.csv) gave 995 hits against zero. A rejection would concern the assumed retained energy and the calibration alone.

Conventional quantum mechanics gives these same state maps. A linear wave network on the branch space gives the same normalized intensity weights. Selecting one irreversible report and explaining an absolute action scale remain open. The most useful next comparison is an independently metered balance on the same trial.
