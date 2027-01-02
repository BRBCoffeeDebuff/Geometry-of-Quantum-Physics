# 68I · Two descriptions of one loop

[Index](README.md) · [Prior work and test design](twocaps-protocol.md) · [Program](twocaps.py) · [Data](twocaps-data.csv) · [Caps](twocaps-caps.csv) · [Trials](twocaps-trials.csv) · [Replay](README.md#replay)

**Draw an equator on a globe. Which half did you enclose?** If a wave comes back with a phase fixed by enclosed area, you should get the same answer by going over the north or under the south pole, with signs chosen to follow the equator in the same direction. Whole turns disappear in the comparison. Half a turn cannot.

The globe represents the possible shapes of **two components of one wave**. At one pole only the first component is present. At the other, only the second. Longitude is their relative phase. A common shift in the origin of the wave clock has been discarded. There is no globe in physical space.

![Two ways around the globe agree for a whole turn. A coherent pulse and a one-photon pulse give different return signals](twocaps.png)

There is a catch. An ordinary wave of any strength can come back to the same shape with a shifted clock. The extra assumption is that **the action itself**, divided by an independently specified constant, multiplies this shift in a single interference phase. That assumption has observable consequences. Light with a mean of one photon already exposes the problem.

## What to measure

Equip a two-state control with a bypass and an arm implementing the cycle. Prepare it in equal superposition, perform the operation conditioned on the arm and read out its two quadratures on separate trials. Calibrate the arm phase and contrast independently using identity and known phase shifts. Require a passive, vacuum-preserving controlled evolution, no uncontrolled dynamical phase, and a single occupied input mode with its partner empty. In the model a loop covering half the sphere changes the sign of the occupied wave. A number state with one photon changes sign too. A coherent pulse with mean one gives the **signed real control fringe** $+e^{-2}=.135335\ldots$ instead of $-1$. Vacuum and even counts contribute with positive sign. A reference that only compares classical field amplitudes gives the same normalized sign change for all nonzero amplitudes. An ordinary beam splitter without a controlled operation on the complete pulse does not measure the control fringe.

**One diagnostic, no experimental data.** At the equator take 2,000 independent signed control readings in $[-1,1]$, score unresolved events zero and keep every trial. Require the combined bias in the unconditional mean from preparation, missed readings, path errors and readout to be at most .05. Test the single-phase prediction for one calibrated unit by rejecting when the average exceeds $-.5$. With that bound Hoeffding gives false rejection at most $\exp[-2000(.45)^2/2]$, miss under the mean-one coherent prediction at most $\exp[-2000(.5+e^{-2}-.05)^2/2]$. Both are below .001, conditional on calibration. The prediction is very sensitive to loss on the one-photon preparation. Independent pre-cycle transmission $\eta$ changes the two means to $1-2\eta$ and $e^{-2\eta}$. Even .975 consumes all the former bias budget. Measure transmission, arm imbalance, vacuum fraction and detector errors on separate preparations before applying the rule. Loss entangled with the control requires a new calculation. Failing the test rejects the proposed description of the **preparation and cycle**. It cannot determine the size of a heat payment.

## Why there is an integer under the extra assumption

Use a narrow band of angular frequency $\omega$ and canonical complex components $z$ scaled so that $z^\dagger z=N=E/\omega$ has units of action. Subtract any vacuum energy. Fix $N>0$ and identify common phase shifts. A convenient representative for a cap of fractional area $t=(1-\cos\vartheta)/2$ is
$$
 z=\sqrt N\,v,\qquad v=(\sqrt{1-t},e^{-i\phi}\sqrt t).
$$
Choose the sign of the canonical one-form $-\operatorname{Im}z^\dagger dz$ to match the orientation of the loop. On this chart it is $Nt\,d\phi$. On the chart regular at the south pole take $e^{i\phi}v$ and obtain $N(t-1)d\phi$. At fixed $N$ both have curvature
$$
 \Omega_N=N\,dt\wedge d\phi=\tfrac N2\sin\vartheta\,d\vartheta\wedge d\phi .
$$
Its total flux is $2\pi N$. Reversing orientation conjugates all phases. For a fixed positive action $a$, postulate a single scalar unit-modulus return for **every** oriented shape loop, equal to $\exp(i\int_D\Omega_N/a)$ for either spanning disk. The latitude gives $e^{2\pi i\nu t}$ or $e^{2\pi i\nu(t-1)}$ with $\nu=N/a$. Disagreement has modulus $2|\sin\pi\nu|$. Thus $\nu$ is an integer. Conversely for integral $\nu$ the transition $e^{i\nu\phi}$ is single-valued and the two connection forms differ by its phase derivative. Every closed surface formed by gluing fillings wraps the sphere an integral number of times. This is the sphere case of the [established prequantization condition](twocaps-protocol.md).

**Failure on a continuous range of strengths.** On $S^2\times(N_1,N_2)$ the flux of any smooth scalar connection curvature through the spheres must be constant, by Stokes on the slab and closedness of curvature. Mixed terms involving $dN$ do not help. The required flux varies. At $N=0$ the sphere of shapes collapses. On the unreduced wave space the original one-form is global and its exponential around a specified closed full history is unambiguous for every strength. Choosing different histories of the common clock can now change the answer. Even on a fixed shape sphere, the ordinary horizontal lift $v\mapsto e^{it\phi}v$ has zero inner product with its derivative and returns $e^{2\pi it}v$ for every $N$. **Quotienting time origin alone produces no action lattice.**

## Short conventional calculation and checks

Let $y=e^{2\pi it}$. The optical operation transforms the occupied creation operator by $y$. It therefore acts by $y^n$ on $n$ excitations. By the [trace interference law](twocaps-protocol.md) the control reads
$$
 F=\operatorname{tr}(\rho U)=\sum_n P_n y^n.
$$
A Poisson input of mean $\nu$ gives $\exp(\nu(y-1))$. Randomizing its overall phase leaves the diagonal unchanged. At zero area the local phase derivative is $2\pi\nu$, yet the contrast falls at nontrivial loops. This uses quantum optics as a comparator. Identifying $a=\hbar$ and inserting a number state would assume precisely the scale and population being sought.

The [independent lift](twocaps.py) integrates $\dot u=[\dot P,P]u$ for $P=vv^\dagger$ with $u(0)=v(0)$, and separately multiplies the unit phases of adjacent overlaps. The maximum sampled ODE error is below $2\cdot10^{-13}$. Away from the poles and equator, quadrupling polygon resolution reduced errors about sixteenfold, to below $10^{-6}$ at 2,048 sides. A common unitary and reversal pass. An equatorial half-path ends at an orthogonal ray and loses the entire amplitude overlap. A 32-term number sum agrees to $10^{-9}$ including dephasing, with tail bounded by the first omitted Poisson term divided by $1-2/33$ for means up to two. Simulated equator counts at mean one gave .120 against .13534 with standard error .02215, seed 68009. This is sampling scatter, separate from transport error.

**Decision.** The two-chart argument explains where one integer can enter. The scale $a$, the single return phase and the choice of an action shell all cost physical assumptions. There is no reason here for the detector to select a shell or make a single irreversible payment. The next question is whether allowing hidden internal components can keep a fractional phase response without reducing interference.
