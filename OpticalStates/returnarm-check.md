# One interference bit with no measurement on the tested system

[Reader](returnarm.md) · [Proof](returnarm-proof.md) · [Literature and protocol](returnarm-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B returnarm.py
OPENBLAS_NUM_THREADS=1 python3 -B returnarm_plot.py
~~~

[Rates](returnarm-data.csv) · [Simulations](returnarm-checks.csv) · [Controls](returnarm-controls.csv) · [Sensitivity](returnarm-power.csv) · [Program](returnarm.py)

Seed 5214 supplies mixed density matrices on the magnetic-weight-one lines of spins 1, 2, 3, 6 and 33. Form the explicit control and system density, apply the block unitary and recombine on a balanced mixer. Trace the bright block. The 96 comparisons with the formula agree within $3\times10^{-15}$. A deliberately inactive switch on spin two at 75% gives 1 instead of 0.5. Complete dephasing gives 0.5 on the ordinary sector. These are model failures or controls rather than source discoveries.

**Separate design.** Before the comparison require a jointly calibrated source weight, conditional splitter, control and readout. Test the two branches separately with independent basis and phase probes, including reversal of the recombining phase, matched arms and blocked paths. Verify the control routes the entire state conditionally rather than splitting its individual components. Require true transmission in 0.745 through 0.755, absolute residual probability error at most 0.001, calibration failure probability at most 0.025 and independent trials. This includes spurious bright outputs, coupling errors, dark counts, timing, recovery and leakage. Classify a missing or ambiguous control result as failure. A finite set of input checks cannot certify the group law at every hidden spin without physical information.

Test the null of at least 10% higher weight. The conservative measured ceiling is 0.86225. Reject at **21,664 or more bright results out of 25,000 launches**. The binomial tail at the ceiling is 0.024154 or less. For the ordinary sector at the pessimistic $v=0.995$, phase error 0.03 radians, $t=0.745$ and adverse residual shift, the rate is at least 0.86947 and power is about 91.5%. The lower visibility rows report degradation. Use one preselected design from this series or allocate significance jointly. No instrument was built. Rejection would constrain the representation and source combination given the calibrated interaction.
