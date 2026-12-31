# 38W · Two local readings and an energy inventory

[Reader](rings.md) · [Derivation](rings-proof.md) · [Frozen comparison](rings-protocol.md) · [Solver](rings.py)

## Proposed apparatus

These are predictions for a programmable local interaction. Prepare two identical periodic receivers at rest and one circular mode with exactly two excitations. Use $E_0=\hbar^2/(2I)$, frequency $E_0/\hbar$, equal links $1/\sqrt2$, $g=1/64$ and duration $32\pi\hbar/E_0$. Compare two installations with the [given Hamiltonian](rings-proof.md) at $\eta=0$ and $1/2$. The second adds a static energy $E_0 P_1P_2$ in dimensionless momentum notation. A charge simulation would need to implement both signed ladders and the correct square-root field coupling. Projecting each receiver onto its first two states in hardware tests only the atomic approximation. The assumed adjustable cross term is unverified.

Record the **two signed momenta** and remaining light number on each launch before reset. Primary event $(+1,+1)$ means both receivers advanced once. Do not infer it from total energy or a lamp indicating motion. Independently check the predicted remaining number zero on that event. Test the full joint distribution separately for backwards steps, readout errors, background, lost photons and work at switching. For unequal links the [70/30 example](rings-controls.csv) at input two reports first-only 0.21915 and second-only 0.00103 rounded for independent rings. Both and blank remain in the denominator. Conditioning is shown only to expose its bias.

Calibrate the one-site gaps and exchange matrix elements independently with isolated preparations. The mixed difference of free energies $E(1,1)-E(1,0)-E(0,1)+E(0,0)$ must equal $2\eta E_0$. Check $E(1,-1)$ separately. Measure control waveforms, initial purity, occupation, decay, double-readout cross talk and the sign calibration with known momenta. Randomize and interleave settings when possible. An example budget assigns 0.005 to wrong preparations, 0.007 to resonance and interaction error, 0.004 to missed or extra counts and 0.004 to drift and assignment. Bound the effect of calibration intervals on the probabilities before using the following rule. As one warning, in the [one-input control](rings-controls.csv) a 2% frequency mismatch drops the single-step rate from about 1 to 0.655 for independent rings at 70/30. Neither frequency precision nor the bias budget has been demonstrated.

## Size and scope

[Predicted double rates](rings-test.csv) are 0.81275874 and 0.00015436, with midpoint 0.40645655. Use 18 independent launches in each arm. Eight or more double records challenge the half-shared prediction, seven or fewer challenge the additive prediction, applied to each corresponding arm. At adverse absolute bias 0.02, $m=(0.81275874-0.00015436)/2-0.02$ rounded gives total risk at most $2\exp(-2\cdot18m^2)<0.0093$ by one-sided Hoeffding and a union bound. Count every unresolved trial both ways and require agreement. The size suffices to separate these benchmarks, not to validate a tiny leak rate. All other variations are diagnostics. This comparison concerns the implemented energy law within conventional quantum mechanics. No data have been collected.

## Numerical audit

Use [the pinned environment](README.md#replay) from the root.

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 -B OpticalStates/rings.py
python3 -B OpticalStates/rings_plot.py
~~~

No seed or trial noise. The deterministic [main table](rings-data.csv) includes every $|k_i|\le L$ allowed by the incident sector, with $L=8$ or 11 at the singular end. Diagonalization of the exchange matrix evolves all amplitudes. Momentum probabilities do not call the analytic answer. Summing free energy and computing switch-off work from off-diagonal amplitudes agree to $10^{-12}$ across the tables. Zero coupling leaves every ring at rest. Swapping links swaps readings. The phase of a fixed link drops out of all probabilities. Input three is held out from the main test.

* [Cutoff](rings-grid.csv) at $g=1/64$ compares with $L=14$. Across the three costs and inputs one through three, the largest probability change for $L=1$ exceeds 0.35. For 8 and 11 it is below $1.2\times10^{-12}$. An edge population at the final time alone gives no truncation guarantee. The analytic infinite-ladder statements have [separate bounds](rings-proof.md).
* [Independent time solver](rings-rk.csv) evolves all three tensor factors, including other conserved sectors, in the free interaction picture at fixed $L=3$, photon numbers through $n+6$. DOP853 at the coarsest tolerance has probability error up to $2.2\times10^{-8}$. At the finest the worst discrepancy is below $5.3\times10^{-13}$ in probability and $1.2\times10^{-12}$ in state norm. This checks the methods at the same cutoff. The singular endpoint requires more momentum states for an accurate answer.
* [Strength convergence](rings-data.csv) and [energy scan](rings-scan.csv) vary physical parameters. At $\eta=0$ the double rate tends to 0.81300308. At any fixed interior $\eta$ it tends to zero. A smaller strength resolves a smaller energy difference, at longer duration. Points of the scan have no interpretation as independent trials. Totals are summed over all compatible final field numbers.
* [Finite atomic benchmark](rings-atom.csv) uses the actual reachable spin strings at resonance, distinct from the full rotor. Its two-ring equal-link rows agree with the analytic formulas to $10^{-10}$. For three equal links and input two, the additive prediction for two distinct forward marks rises to 0.92459. The analogous projected shared response gives zero. This last calculation is an atomic limit, without a finite-$g$ three-ring simulation.
