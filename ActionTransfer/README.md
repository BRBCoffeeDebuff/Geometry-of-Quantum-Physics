# Can a continuous field exchange discrete amounts of action?

Research note 10 · 26 December 2026 · [Classical phase model](../LocalPhase/README.md) · [Reproducible tests](check.py)

**A specially arranged classical interaction can transfer exactly the same amount on every completed cycle. The unit is the continuously adjustable action of an auxiliary wave.** With more general couplings, winding fixes only the average over initial phases. In one test even the entire polarization trajectory stayed the same while individual transfers changed by up to 40%.

This is a test of an illustrative Hamiltonian. Its two input modes have the same frequency, so a gain in action $I=E/\omega$ in one can be balanced by an equal loss in the other. An event here means a complete interaction between times when the coupling vanishes. The action changes smoothly during the event. No photon-counting rule, integer occupation, quantum spin or value of Planck's constant is supplied. The calculations are synthetic.

![At winding one the original transfer is constant, while a phase-deformed transfer ranges from 0.6 to 1.4. In a separate bias scan, exact return gives two integer plateaus with a singular gap and smoothing rounds the transition.](transfer.png)

## 1. What the literature already shows

The closest positive precedent is [Frederik Nathan's thesis, §8.4.4, equations (8.34)–(8.37)](https://nbi.ku.dk/english/theses/phd-theses/phd_theses_2018/frederik_nathan/frederik_nathan.pdf#page=133). A classical angular momentum interacts with a cavity field of variable amplitude and a drive. The classical argument gives

$$
T\langle\dot I_{\rm cavity}\rangle \simeq 2\nu\lambda_0,
$$

where $T$ is the drive period, $\nu$ is an integer degree and $\lambda_0$ is a spin projection. The derivation uses adiabatic following, weak backreaction and sampling of the two phases by sufficiently incommensurate frequencies. For an aligned moment $\lambda_0=L$. Obtaining $\hbar$ at $\nu=1$ uses the additional choice $L=\hbar/2$. [Nathan, Martin and Refael, Physical Review B 99, 094311 (2019), §IV and Fig. 5](https://arxiv.org/pdf/1811.02222#page=9) include classical simulations.

| Related result | Connection to our question |
|---|---|
| [Martin, Refael and Halperin (2017), §V.C and Fig. 7](https://doi.org/10.1103/PhysRevX.7.041008) | In a quantum frequency converter with commensurate drives, power can depend on the starting phases. Averaging can restore a topological result. |
| [Lin et al. (2023)](https://arxiv.org/abs/2306.00282) | Optomechanical dynamics can give nearly equal energy increments through timed pulses. Near equality leaves open whether a strict lattice exists. |
| [Sridhar, Ghosh and Dutt, Fig. 3 and discussion](https://arxiv.org/abs/2305.02238) | In a photonic demonstration, normalization matters. The work before normalization depends on the total optical intensity. |
| [Russomanno et al.](https://arxiv.org/pdf/1012.5184) and [Citro and Aidelsburger, p. 5](https://arxiv.org/pdf/2210.02050#page=5) | A derivative of a cyclic phase or quasienergy gives transported charge in related quantum systems. Integration over a periodic parameter yields a winding number. |
| [Kolodrubetz et al., appendix B](https://arxiv.org/pdf/1711.00014#page=7) and [Lin et al. on a Floquet photon pump](https://arxiv.org/abs/2410.10959) | Phase-sensitive rotations and pulsed transfer already have quantum precedents. |

I found no derivation in those sources of a universal nonzero action step for each completed interaction of classical fields of arbitrary amplitude. The simulations below separate a **repeatable step for a fixed preparation**, an **integer mean in units of an input action**, and a **universal action quantum**. A targeted search cannot establish priority for the particular combination tested here.

## 2. What the earlier model supplies

[Note 07](../LocalPhase/README.md) represents light by four real quadratures. Here they form the intermediary between two modes A and B. Write the four numbers as two complex coordinates $c=(a,b)^T$, with $a=(q_a+i p_a)/\sqrt2$ and similarly for $b$. The pairs are classical canonical variables. The conserved action of the intermediary is

$$
N=c^\dagger c=|a|^2+|b|^2.
$$

It can be any positive real number. The polarization information is $cc^\dagger/N$. It forgets the common phase, just as the projectors in [note 04](../ProjectionGeometry/README.md) do. The oscillator-to-sphere reduction is standard. See [Aquilanti et al., equations (25)–(30)](https://arxiv.org/pdf/quant-ph/0703104#page=10).

The two other modes have positive actions $I_A,I_B$ with angles $x,y$. Measure time in inverse common frequency units so the bare frequency is 1. Put $\delta=y-x$. In a frame rotating with the free intermediary, choose the autonomous Hamiltonian

$$
H=I_A+I_B+c^\dagger h(x,\delta)c
$$

for a differentiable, periodic Hermitian two-by-two matrix $h$. This angle-dependent coupling is an **extra assumption**. It keeps both phase rates exactly one and so fixes $\delta$ during a trial. It is valid away from vanishing actions where phase coordinates would be undefined. This is a deliberately chosen interaction, not a coupling derived from Maxwell's equations or the minimum rule. We start at $x=0$ and read out at $x=2\pi$ with $h=0$ at both boundaries. The exact equations are

$$
i\dot c=hc,\qquad
\dot I_B=-c^\dagger h_\delta c,\qquad
\dot I_A=-c^\dagger h_x c-\dot I_B .
$$

Here $h_x$ holds $\delta$ fixed. The first equation is Hamilton's equations for four real oscillator coordinates. Hermiticity conserves $N$. Conservation of $H$ gives $\Delta I_A=-\Delta I_B$ between the two uncoupled endpoints. During a pulse some energy can reside in the interaction.

## 3. An exact finite-cycle distinction

Start the intermediary at the same $c_0$ for every $\delta$. Suppose its polarization returns for every initial phase, so $c_f=e^{i\gamma(\delta)}c_0$. The phase need only have a continuous lift on the unwrapped parameter interval. Differentiating the equations gives

$$
\frac{d}{dt}\left(c^\dagger\partial_\delta c\right)
=-i c^\dagger h_\delta c=i\dot I_B.
$$

The first endpoint contributes zero and the last contributes $iN\,\gamma'(\delta)$. Consequently

$$
\boxed{\Delta I_B(\delta)=N\,\gamma'(\delta)},\qquad
\boxed{\frac{1}{2\pi}\int_0^{2\pi}\Delta I_B(\delta)\,d\delta=N\,m},
\qquad
m=\frac{\gamma(2\pi)-\gamma(0)}{2\pi}\in\mathbb Z .
$$

The integer comes from single-valuedness of the returned phase factor. This is a uniform average over preparations. Repeating the experiment at a fixed $\delta$ need not sample that average. No slow-driving or long-time argument enters the identity.

Three consequences follow.

1. **Full reset.** If the entire amplitude returns, including its phase, for all offsets, the transfer vanishes in this Hamiltonian. A common phase independent of the offset has the same consequence. A single offset at which the phase happens to vanish is insufficient.
2. **Exact discrete outputs.** A continuous function of a connected circle taking values in a discrete lattice must be constant. Hence the only such transfer for fixed $N$ and this family of preparations is $mN$. It occurs exactly when the return phase is linear modulo $2\pi$, $\gamma=m\delta+\mathrm{constant}$. Winding alone permits an additional arbitrary periodic function. Random outcomes at fixed controls, disconnected classes and discontinuous stopping rules lie outside this argument.
3. **Scale.** Replacing $c_0$ by $\lambda c_0$ preserves the phase trajectory and multiplies the transfer by $|\lambda|^2$. Thus this model cannot enforce a universal nonzero step over all scales. Holding $N$ fixed by normalizing the wave would simply choose a unit.

For comparison, omit the intermediary entirely and set $H=I_A+I_B+V(x,\delta)$ for a smooth single-valued periodic $V$. Then $\Delta I_B=-\partial_\delta\int_0^{2\pi}V(x,\delta)\,dx$ has mean zero. A nonzero constant transfer is impossible in this narrower two-angle model. In the four-quadrature example the part of the state carrying the winding is precisely the phase discarded by the polarization projection.

## 4. Tests using two pulses

Each pulse has a real envelope $g$ and an off-diagonal mixing coefficient $w$. We use

$$
h=g(x)\left[\frac12\begin{pmatrix}0&\bar w\\w&0\end{pmatrix}+v(\delta)\,\mathbf 1\right].
$$

The first window begins at $\pi/4$ and the second at $5\pi/4$. Each lasts $\pi/2$ in $x$. Inside a window with local coordinate $u$ the envelope is $g=2\cdot 4^p\sin^{2p}(2u)/\binom{2p}{p}$, zero outside. Both $p=2$ and $p=4$ integrate to $\pi$. This is a deliberately calibrated complete swap. It prescribes a rotation angle, leaving the transferred action to the equations.

Start with $c_0=(\sqrt N,0)^T$. On the first pulse use $w=e^{i\phi(\delta)}$ and on the second $w=1$. First set $v=0$. The two exact amplitude changes are

$$
(\sqrt N,0)\longrightarrow (0,-i e^{i\phi}\sqrt N)
\longrightarrow (-e^{i\phi}\sqrt N,0).
$$

The common phase of the returning intermediary contains the original relative angle when $\phi=\delta$. The net transfer is then $N$ for every starting phase. Halfway through the first pulse only $N/2$ has moved. The trajectories never jump.

### Preserve the winding and change the individual transfer

Two independent modifications give the same result.

- Use a traceless coupling with $\phi=\delta+0.4\sin\delta$.
- Keep $\phi=\delta$ and add $v=-0.4\sin\delta/\pi$ to the first pulse. This scalar interaction changes the physical forces because it depends on the angle. At fixed $N$ it is equivalent to adding a direct periodic potential. It multiplies the intermediary by a common phase throughout, leaving the entire polarization history unchanged.

Both yield $\Delta I_B/N=1+0.4\cos\delta$. The second test separates the observable polarization geometry from the phase of the full amplitude. The first verifies that the failure of a fixed step survives removing the scalar potential.

| Test, 256 initial offsets each | Minimum | Mean | Maximum | Polarization returns for all offsets? |
|---|---:|---:|---:|---|
| Two complete swaps | 1 | 1 | 1 | Yes |
| Narrower pulses, same area | 1 | 1 | 1 | Yes |
| Reverse winding | −1 | −1 | −1 | Yes |
| Double winding | 2 | 2 | 2 | Yes |
| Vary the mixing angle | 0.6 | 1 | 1.4 | Yes |
| Add common phase only | 0.6 | 1 | 1.4 | Yes |
| Zero winding with periodic variation | −0.4 | 0 | 0.4 | Yes |
| First rotation reduced to $0.9\pi$ | 0.975528 | 0.975528 | 0.975528 | No |
| Put 25% of initial action in $b$ | 0.5 | 0.5 | 0.5 | No |
| Apply the inverse sequence afterward | 0 | 0 | 0 | Yes, including the full phase |

Numbers are integrated $\Delta I_B/N$, rounded for display. The shorter pulse gives $\sin^2(0.45\pi)$ rather than a full swap. The mixed preparation is a coherent pair with real positive coordinates, and its shift is the initial action imbalance. The inverse is a separate controlled pass with signs reversed and windows exchanged.

In the scalar test the largest numerical difference in $|b|^2$ or $a^*b$ from the original trajectory was below $3.0\times10^{-10}$ at the sampled integration points. In **351 scale tests** the two reservoir actions varied independently across nine combinations and $N$ took 39 values from 0.1 to 2. The transfer followed $N$ throughout, with equal and opposite changes of the two reservoirs.

## 5. A continuous input with no integer selector

To avoid simply choosing a winding by hand, vary a real bias $r$ in the first mixing pulse. Use $v=0$ and

$$
z=r+e^{i\delta},\qquad w=\frac{z}{|z|}.
$$

As $\delta$ goes around the circle, $z$ encloses the origin for $0\le r<1$ and misses it for $r>1$. This is the familiar circle geometry of the [SSH winding number](https://arxiv.org/pdf/1509.02295#page=14). The test reads the winding from the simulated final amplitude and compares it with the independently integrated mechanical action. Neither integer is passed to the solver.

$$
\frac{\Delta I_B}{N}=\partial_\delta\arg z
=\frac{1+r\cos\delta}{1+2r\cos\delta+r^2}.
$$

| Bias | Smallest transfer | Mean | Largest transfer |
|---|---:|---:|---:|
| 0 | 1 | 1 | 1 |
| 0.5 | 0.6667 | 1 | 2 |
| 0.95 | 0.5128 | 1 | 20 |
| 1.05 | −20 | 0 | 0.4878 |
| 1.5 | −2 | 0 | 0.4 |

**The discrete change of the mean has a cost.** At $r=1,\delta=\pi$ the normalized coupling is undefined. Individual transfers grow arbitrarily large near that point. The values in the table use starting actions 50 and 50 with $N=1$. A finite reservoir would limit how close one could get while remaining in the positive-action domain.

Replace the denominator with $\sqrt{|z|^2+\eta^2}$ where $\eta=0.2$. This makes the Hamiltonian smooth through the critical point. The first pulse now has effective rotation angle $\pi |w|$, so exact return is no longer guaranteed. Away from $z=0$ the transfer is the preceding phase derivative times $\sin^2(\pi |w|/2)$. It extends continuously to zero at $z=0$. The mean at $r=1$ was **0.47756** in units of $N$. Smoothing the transition changes the dynamics as well as removing the singularity. This is an explicit example of the tradeoff.

## 6. Reproduce and interpret

Run from the repository root with Python and NumPy. The optional second command uses Matplotlib to regenerate the figure.

~~~sh
python3 ActionTransfer/check.py
python3 ActionTransfer/plot.py
~~~

- [check.py](check.py) evolves the amplitudes and both action derivatives by fourth-order Runge–Kutta. The bare phase rates are known exactly. No step of the integrator uses the predicted exchange or rounds a measured value to an integer. The analytic formulas are used afterward as tests. For every case with complete polarization return, the code independently differentiates the final complex amplitude across the phase grid using a Fourier transform. Its phase slope agrees with the integrated transfer in units of $N$ within $10^{-9}$ in the main sweep.
- [cycles.csv](cycles.csv) contains 2,560 phase trials at 512 steps per active window. [convergence.csv](convergence.csv) gives five refinements from 32 to 512 steps. At the finest resolution, maximum absolute error versus the transfer predictions was $1.36\times10^{-10}$. Maximum drifts of $N$ and total energy were $7.55\times10^{-12}$ and $1.14\times10^{-10}$ or less.
- [pulse.csv](pulse.csv) shows the pulse history at zero offset with 256 steps per window. [scales.csv](scales.csv) contains the input-scale comparisons with 512 steps per window.
- [offsets.csv](offsets.csv) summarizes 40 exact and 41 smoothed bias settings, each with 512 phase offsets and 128 steps per pulse. The largest absolute error against the angle-dependent formula was below $2\times10^{-7}$ even near the large excursions. Blank winding entries indicate that exact polarization return was not required. The singular exact setting was omitted, never interpolated.
- [plot.py](plot.py) draws the two panels from the tables. The gap in the exact-return series at $r=1$ is intentional.

### Assessment

The finite-cycle argument clarifies a distinction in our project. Phase winding fixes the integral of a slope. A constant slope needs additional symmetry or a designed interaction. The overall factor $N$ is free. To obtain a universal quantum of exchange the model would have to explain both the protected phase response and why the participating action has a fixed scale. It has done neither. A continuous ordinary oscillator can also carry an integer number of completed cycles without having quantized energy.

There is no evidence here of literal jumps, a novel prediction against quantum theory or a derivation of $\hbar$. The formulas concern a particular classical Hamiltonian with an auxiliary degree of freedom. They do not rule out other mechanisms such as distinct dynamically selected scattering channels or interactions whose durations depend on the state.
