# Testing one misplaced deposit

[Reader](arcaddress.md) · [Prior screen and frozen comparison](arcaddress-protocol.md) · [Derivation](arcaddress-proof.md)

## One preselected fault

Use four degenerate paths of energy $E$ with a four-dimensional reference, the cosine profile and the entangled projection from the [proof](arcaddress-proof.md). Compare ideal storage with the specified coherent device that replaces path B by a deterministic half deposit in each neighbor, retaining the path label and retrieving coherently. The devices have identical baseline behavior. For $d$ paths the displacement of the second delay pair is $\gamma c_2$. If the phase error of one component is $\Delta=\phi\gamma c_{r2}$, the target amplitude is $(d-1+e^{-i\Delta})/d$. Thus the miss probability is
$$
 4(d-1)d^{-2}\sin^2(\Delta/2).
$$
A dedicated balanced interference test with a known good reference path instead gives $\sin^2(\Delta/2)$. This gains sensitivity if the suspect path is known.

The four-path first profile gives failure 0 versus .00621076. The [decision](arcaddress-test.csv) allows .0002 absolute probability bias on either device. For **1,396 independent trials**, reject ideal behavior at three or more failures, reject the specified split below three. Worst directional errors are .002942 and .009966 or less under those hypotheses. This is one registered comparison. All other profiles, plots and parameter variations here are mathematical or numerical checks. The test only distinguishes the specified devices. High visibility elsewhere does not certify their internal construction.

Count unsuccessful preparation after the start flag, loss and inconclusive readout as failures. Independently verify the source energy shell, paths, reference, local phase shifts on known levels, timing, leakage, stability and the final projector. Setting information reaching the memory by a second channel invalidates the claim. A global phase or a common shift of the entire energy shell cancels. A phase drift on one path can imitate a bad assignment. The assumed small bias is demanding. If it cannot be justified, the quoted decision loses its guarantee. For seventeen paths this example already falls below the assumed systematic error. No physical trial was performed.

## Replay

From the repository root in the [replay environment](README.md#replay), Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8, run the [solver](arcaddress.py) and [plot](arcaddress_plot.py).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/arcaddress.py
python3 -B OpticalStates/arcaddress_plot.py
~~~

* [Minimum allowed shares](arcaddress-vertices.csv) solve one linear program per path on the effective **mean** delays. Indices start at zero. Both exact designs pass to $10^{-9}$ at 2, 3, 4 and 8 paths and held-out 5 and 17. Dropping the last bit or dropping sine loses uniqueness. After quarter-range rounding at 17, every label can be fully replaced.
* [Propagated optical probabilities](arcaddress-data.csv) accumulate each physical phase separately on the joint state and compare with the single-component formula for 3 through 64 paths to absolute $10^{-9}$. Analytic values avoid loss of significant digits near zero. [Controls](arcaddress-controls.csv) include spill, wrong receiver, neighbor split and a fake device that delivers ideal phases regardless of the hidden shares. It defeats the measurement by violating local calibration.
* [Perturbations](arcaddress-perturb.csv) use seed 4614, three weights and a Dirichlet split allowing spill. Check the finite bounds on these explicit devices. Simulated paths are deterministic energy eigenstates with orthogonal storage tags. General devices and unknown retrieval are covered by the proof. No frequency estimate comes from counting grid points.
