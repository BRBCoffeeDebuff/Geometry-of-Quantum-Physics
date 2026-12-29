# 38X · Measure the cost before looking for a rare event

[Reader](simplex.md) · [Protocol](simplex-protocol.md) · [Proof](simplex-proof.md)

## Primary measurement

The proposed experiment is local spectroscopy on three signed rotors or an emulator of their specified energies. Prepare the configurations $e_1=(1,0,0)$ and $w=(1,1,-1)$ using independent preparation controls. Keep the optical exchange off while reading the spectrum. They have the same total angular momentum. Calibrate the unit $E_0=\hbar^2/(2I)$ independently. Measure the dimensionless difference $(E(w)-E(e_1))/E_0$ by comparison of transition frequencies with a common reference level. The optical frequency drops out of this difference. Preparing $w$ externally tests its energy without assuming a spontaneous transition into it.

Under the [specified switch in cross terms](simplex-protocol.md), the prediction is 1 at $t=0$ and 0 at $t=1/6$. Every pair still passes with a gap of at least $2/3$ at the latter setting. Verify the installed cross terms using both relative signs, especially $E(e_i+e_j)-E(e_i)-E(e_j)=2G_{ij}E_0$ for a quadratic Hamiltonian with zero origin. Also measure the opposite sign combination to detect offsets and test quadraticity. Preparation of backward momentum, unresolved lines, coupling to the reference and calibration of the common energy unit are leading systematics.

For each installation assume independent signed difference estimates with centered sub-Gaussian scale at most 0.5 in these units, meaning a moment-generating function bounded by $\exp(0.5^2 u^2/2)$ at every real $u$. Require absolute bias at most 0.05, including reference drift and any handling of ambiguous measurements. For example allocate 0.015 each to reference and preparation and 0.020 to residual cross interactions and readout. Check calibration on separately prepared known spacings. Use 14 paired determinations per setting. A mean below 0.5 challenges the regular prediction. A mean above 0.5 challenges the extra tie. At equality or disagreement between admissible assignments of unresolved lines, withhold judgment. The [two-arm bound](simplex-test.csv) is $2\exp[-14(0.5-0.05)^2/(2\cdot0.5^2)]<0.007$. The scale and biases are design assumptions. A determination could itself require many preparations. This budget cannot prove exact degeneracy. A failure can reject the specified energy comparison within its calibration.

The one-pulse calculation asks a different question. It starts from rest with a single light excitation, applies the [38W interaction](rings-proof.md) at area $\pi/2$ and counts **all** signed final momenta. On the three-step event the final light number is zero. The rare-event rates are exploratory predictions. Neither test would separate this model from standard quantum evolution with the same Hamiltonian.

## Replay

Use the [pinned environment](README.md#replay) from the root.

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 -B OpticalStates/simplex.py
python3 -B OpticalStates/simplex_plot.py
~~~

[Solver](simplex.py) and [figure](simplex_plot.py) are deterministic. No random trials, tuning or fitted matrix elements.

* [Direct checks](simplex-data.csv) enumerate signed coordinates from −2 through 2 in dimensions two through eight, omitting the intended answers. Integer numerators computed with a common denominator are compared with squared distances from an independently solved center. Maximum discrepancy is below $3.5\times10^{-14}$. The first direct solve failed at the opposite two-site endpoint. Its energy is singular. A least-squares center gives the correct identity there, but the distance is only a seminorm. Counts in the file refer to the finite box. The theorem covers the unbounded array. The odd-site error uses alternating signs, a permutation of the three-site drawing.
* [Energy scan](simplex-energy.csv) compares restrictions to two nonzero sites with the full three-site array for coordinates from −4 through 4. Beyond the marked tie the extra state can cost less than one. A minimum outside a finite enumeration would not be excluded by this scan alone.
* [Trajectories](simplex-marks.csv) use direct diagonalization at $\sum_i|k_i|\le9$. The column named rest counts everything outside blank and positive single steps, **including** the witness. A common cutoff reduction to three [changes probabilities](simplex-grid.csv) by as much as $2.12\times10^{-5}$. At six the worst difference is below $8.5\times10^{-12}$. Increasing to ten changes the checked probabilities by less than $6\times10^{-15}$. These are numerical convergence checks.
* [Time refinement](simplex-rk.csv) builds the interaction-picture evolution independently by comparing every pair of momenta at cutoff five. The coarsest DOP853 probabilities differ by up to $6.2\times10^{-9}$ from the same-cutoff eigensolver. The finest agree within $2.3\times10^{-14}$. The $g=1/64$ ratio $\Pr(w)/g^2=0.333151$ is a finite-duration value. The [coefficient analysis](simplex-proof.md) was added after the first runs. Its asymptotic result uses no fit to those runs.
