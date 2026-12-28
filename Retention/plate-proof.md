# 31H · Measuring a work shift with stationary operations

[Plain account](plate.md) · [Literature and frozen protocol](plate-protocol.md) · [Code](plate.py)

## What cannot be observed

Let the entire freely waiting apparatus, including controls and store, have time-independent Hamiltonian H. A fixed readout with effects $F_x$ invariant under time translations has

$$
p(x\mid t)=\operatorname{Tr}(F_x e^{-iHt/\hbar}\rho e^{iHt/\hbar})
=\operatorname{Tr}(F_x\rho).
$$

This holds for arbitrary input states. Energy-conserving gates preceding an invariant measurement preserve the property. Replacing the literal inverse of [31G](proper-proof.md) with another conserving gate can change the probabilities but **cannot reveal the global free wait**. For a joint clock label and record the whole joint law is constant, as is each conditional with nonzero denominator. The conditional law can vary with the clock label. Actual delays chosen using an outside clock, switched Hamiltonians and readouts with an outside oscillator can change these premises.

An internally degenerate pair of histories admits interference under this symmetry. For orthogonal states a and b of equal total energy, the projections onto $(a\pm e^{i\theta}b)/\sqrt2$ commute with H. An incoherent mixture and a coherent superposition with identical diagonal weights need not agree for these projections. When the total energies are distinct, invariance forces the off-diagonal matrix element of each effect to vanish. These are applications of [prior symmetry and clock results](plate-protocol.md).

## A fixed reader for all gap labels

Use the fixed registers of 31G, level ratio $v=D/E_*$ and positive lapse difference $\epsilon=\alpha_A-\alpha_B$. The work needed to exchange them is $\Delta=\epsilon E_*(1-v)$. Pick a grid $n=200(1-v)\in\{0,\ldots,200\}$ and work spacing $u=\epsilon E_*/200$. Store level k has energy $ku$. Set the store initially to $k=200$. For each unordered pair of levels with one known reference and $n>0$, exchange

$$
|D,E_*,k\rangle\ \longleftrightarrow\ |E_*,D,k-n\rangle,\qquad n\le k\le 200 .
$$

Take identity on unused vectors and identical registers. This defines one energy-conserving permutation V across the whole tested grid. It can act coherently on different inputs. Its implementation requires access to precisely those resonant pairs. Introduce a degenerate control in the plus state and apply V only in its second branch. Let everything evolve freely. Before undoing V apply a common diagonal unitary on the store,

$$
R_j|k\rangle=e^{i\theta_j(k-200)}|k\rangle,\qquad
\theta_j=\pi j/200 .
$$

Each fixed reader j commutes with total energy. With the controlled inverse following the phase, the two maps are

$$
U_0=R_j e^{-itH/\hbar},\qquad
U_1=V^\dagger R_j e^{-itH/\hbar}V .
$$

The relative operator $U_0^\dagger U_1$ has eigenvalue $e^{-in\theta_j}$ on the paired inputs. The analyzer gives

$$
P(-\mid n,j)=\tfrac14|1-e^{-in\theta_j}|^2
=\sin^2\big(\tfrac{\pi j}{2}(1-v)\big).
$$

This is the work characteristic function circuit of [Dorner et al. and Mazzola et al.](plate-protocol.md) applied to the loss of store energy, up to sign convention. The phase angle is dimensionless and the counting field is $\theta_j/u$ in inverse joules. For a nonlinear store phase $f_j(k)$ replace the exponent angle by $f_j(k-n)-f_j(k)$. Constant increments are exactly what makes the phase change independent of the initial work level throughout the usable range, by considering a one-step shift. Aperture limits still matter.

No control learns n before applying the phase. A single invariant instrument can include a degenerate selector with the probabilities $p_j$ of [31F](menu-proof.md), using a block diagonal controlled $R_j$. That assumes an independently prepared distribution and a calibrated set of phases. This is an instrument with stationary effects. It is not a model for how a mechanical device sequences its own gates, how fast its reports emerge or how the selector is reset. A time-independent interaction can commute with H and have a nontrivial action within its degenerate spaces. Its interaction strength and extent would still have to implement these angles.

## What is consumed or retained?

The store starts in a single energy eigenstate. No off-diagonal coherence between different **total** energies is required for a single n. For $n>0$ the two histories are orthogonal in both their store and complementary tags. Neither reduced state distinguishes the joint superposition from its dephased mixture. For an environment whose two final tags have overlap $\gamma$, the alarm becomes

$$
P_-=\tfrac12\left[1-\Re(\gamma e^{-in\theta_j})\right].
$$

The visibility under a full analyzer scan is $|\gamma|$. An escaped orthogonal copy of the intermediate store level makes every alarm .5 when $n>0$. For n zero both tags coincide, so this level-copying process alone gives zero alarm. Thus equal total energy gives identical readings for a total-energy meter, while a coherent **joint** reader can distinguish relative phase. This example supplies no operational tomography of arbitrary interior histories. Independent copies of the two local energy distributions are insufficient.

In the ideal circuit the store and reference finish in their starting levels even conditional on the output. The marked system is changed. Ignoring free propagation its two conditional operators multiply each component n by $(1\pm e^{-in\theta_j})/2$. A second run on that system generally has different statistics. Fresh inputs can reuse the work level without cumulative energy loss. This is compatible with restrictions on distributing time asymmetry. No clock state was broadcast. The degenerate control's purity, setting preparation, work-level isolation, ordered interactions, memory for outcomes and erasure remain resources. Total work **during** the coherent exchange can reach $\epsilon E_*$. The model supplies neither a cycle time nor a universal reset cost.

## Why this still needs an energy ruler

With a single sharp initial store energy B, exact exchange requires a store eigenvalue $B-\Delta$ for **each** distinct work demand. This follows by projecting the conserved total energy after the exchange onto the required register configuration. Nonzero demands require orthogonal final levels for different gaps. Thus 201 distinct energies spanning at least $\epsilon E_*$ are necessary and sufficient for this particular grid and this sharp-start exact permutation, counting zero. A finite store cannot cover a continuum this way. Allowing other systems to take work changes the relevant store. A broad initial distribution, finite linewidths and imperfect exchange require a separate analysis.

At 1 m and 500 THz, [31G's estimate](proper-scales.csv) gives $u/h_{\rm P}\simeq0.000273$ Hz. At 100 m it is about .0273 Hz. These are exact model spacings, not a measured instrumental resolution. For n = 3.5 the required shift is absent. A gate that leaves unmatched levels untouched predicts zero for every setting despite the 1.75% deficit. Starting two levels above the bottom similarly misses n = 3. The pulse error allowance of [31F](menu-proof.md) does not cover this change of model. **This construction does not establish the continuum guarantee.**

For a linear phase calibration bias $\delta\theta$, the worst accumulated error over this grid is $200|\delta\theta|$. A sufficient single-source limit for the .010 rad target is $5\times10^{-5}$ rad per step. For independently perturbed level phases a uniform error of .005 rad per level suffices. The visibility loss is a separate error. An imperfect exchange, loss, correlations with the selector and unmeasured final work need their own allocations.

Changing t adds no phase to the interference. Scanning the setting at one tick per label instead produces angular change $n\pi/200$ **per label**. Converting this to a frequency in hertz needs an externally specified relation of label to time. Rescaling every energy, including the work spacing and the input standard, by a common positive factor preserves the level indices and all these probabilities. The apparatus has encoded a comparison of energies. It has no observable here that fixes their absolute scale.

## Zero added wait

Prepare the known pair $v=.985,1$, setting 67, one shot at a time. Interleave two independently calibrated readouts with the added free wait removed. In the stationary one keep the reader phase fixed. In the externally phased [31G comparison](proper-proof.md) keep the exchange pulses and their laboratory phases fixed and omit the intervening free evolution, modeling instantaneous pulses or calibrated gate phases. Equal actual wait and delay-label scans are controls. Check identity at zero phase, reversal of slope, transfer on each rung, coherence, controller drift, residual gate duration, separate timing and spectroscopy, plus and minus ports, work level and misses. A programmed emulator need not build a gravitational ladder. The physical interpretation of a clock would additionally require measured lapse and isolated storage. Zero added wait does not mean instantaneous propagation or preparation.

At zero wait the predictions are .9999383 and zero. With 128 independent attempts each, a lower difference above .50 challenges ideal equality. An upper difference at most .50 challenges the predicted separation. Count missing or ambiguous reports against the conclusion in each direction and declare inconclusive if the interval straddles .50. Assume independently validated worst-case probability shifts of at most .05 per protocol including this convention. The same one-sided Hoeffding bounds as [31G](proper-proof.md#one-experimental-decision) give size and miss below $1.29\times10^{-9}$ each conditional on calibration. Across the two separate control comparisons the summed size is below $2.58\times10^{-9}$. No other setting was selected for inference. These are control diagnostics, with no evidence for either apparatus in nature.

## Verification and simplicity

* [All 201 inputs](plate-data.csv) use the full work and arrangement vectors, including unused energy levels. Test the permutation on every basis vector. Evaluate the phase plate and the balanced output before comparison to the analytic overlap. Maximum discrepancy below $5.7\times10^{-14}$ for 99 ticks. The paired register energy common within each sector is subtracted. Such phases can be restored in the coherent calculation and cancel in the alarm probabilities.
* [Global waits](plate-time.csv) include zero and 99 ticks. The stationary comparison is invariant over all 100 holds at each setting for the six tested gaps. [Failed variants](plate-controls.csv) include a curved plate, blank, shifted and exhausted stores, off-grid demands and a copied level. [Density matrix](plate-visibility.csv) checks both local reductions and the joint contrast. [Repeated coherent inputs](plate-reuse.csv) compare unnormalized vectors on three consecutive plus outcomes without reinitializing the energy registers. Store leakage is zero. Vector discrepancies are below $2\times10^{-16}$.
* [Midpoint phase integration](plate-refine.csv) on every gap and setting gives maximum errors .00934, .0000365 and $1.43\times10^{-7}$ for 16,384, 262,144 and 4,194,304 substeps. This is integration of the prescribed plate, not a physical gate simulation. [Binomial checks](plate-test.csv) for 128 and 512 trials with seeds 3108001–2 meet simultaneous exact 99% bands for 12 counts. [Replay](README.md#replay) is deterministic.
* **Shortest comparison.** For alarm statistics alone on this grid, measuring n and drawing a binary outcome with the given sine probability works. It loses coherence between different n sectors. The stationary meter uses a coherent exchange, 201 work levels, a phase slope and a binary analyzer. Classical waves programmed with the same complex transfer matrices have the same normalized powers. The geometric picture explains why both local readings miss a joint phase. A stationary boundary pattern and a timed experiment can agree on their entire matched scan. No elapsed-time law, exclusive click mechanism or energy spacing has emerged from the pattern.
