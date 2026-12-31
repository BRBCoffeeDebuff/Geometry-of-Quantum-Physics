# Independent rotation, convolution and readout checks

[Reader](noisyangle.md) · [Proof](noisyangle-proof.md) · [Literature](noisyangle-protocol.md) · [560 angular comparisons](noisyangle-data.csv) · [105 edge tests](noisyangle-edge.csv) · [Program](noisyangle.py) · [Plot](noisyangle_plot.py)

From OpticalStates with the [pinned environment](README.md#replay) use

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B noisyangle.py
OPENBLAS_NUM_THREADS=1 python3 -B noisyangle_plot.py
~~~

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Seed 55804. The target comes from rotating complex analyzer rows and taking all six squared minors. The proposed readers are integrated independently over the actual angular noise density. Gaussian integrals cover eleven standard deviations each side. Piecewise Gauss–Legendre quadrature splits at the changes of extremum and clipping points. Doubling order from 12 to 24 changed any probability by at most $6.11\times10^{-16}$. The limit was $10^{-8}$. Twelve grid and eight random held-out angles per design check 28 combinations. A 3,600-point grid checks sign and normalization alongside the analytic bounds. Edge tests directly integrate each density. These are not experimental trial counts.

At equal first attenuation 0.785643676, the largest absolute pair error over the tested angles was

| Reader | Uniform window with 5% random angles | Matched Gaussian |
|---|---:|---:|
| Use angle directly | 0.030940 | 0.030940 |
| Invert sine only | Invalid, minimum −0.017052 | Invalid, minimum −0.017052 |
| Add one sixth of third harmonic | below $3\times10^{-16}$ | 0.003492 |
| Use three shifted extrema | below $4\times10^{-16}$ | Not tested |
| Clip the Gaussian inverse | Not tested | 0.005441 |

The inverse with negative probabilities matches all six targets algebraically. It fails the requirement of an actual trial-by-trial reader. At 11% random contamination the third-harmonic method also fails while the extrema method survives. At 15% both fail. The proof gives the continuous-angle feasibility boundary. The table does not bound the best approximate Gaussian implementation.

## One proposed test without postselection

For a more easily resolved separation, give a black box only the noisy angle, with wrapped Gaussian standard deviation 0.75 radians in physical angle. Select the true doubled angle $x$ independently and uniformly each run. Assign $Z=1$ for either increasing pair, $-1$ for a decreasing pair, zero otherwise. Keep invalid, double and missed trials as zero. Score $Z\sin x$ in $[-1,1]$. The target expectation is $V/3=0.288675$. For **any** randomized reader of $Y=x+\xi$, conditional expectation gives $E[\sin x\mid Y]=\exp(-2s^2)\sin Y$. Therefore its score is at most $2\exp(-2s^2)/\pi=0.206681$ rounded upward. No assumption about choosing only valid pairs enters this bound.

Preselect 12,000 independent trials and threshold 0.247. A one-sided Hoeffding allowance at 0.005 error is $\sqrt{2\log(200)/12000}=0.029717$ rounded upward. Allow 0.005 in score bias with calibration failure budget 0.005. Above threshold rejects the restricted Gaussian reader. Below threshold rejects the ideal target within that budget. Both can be wrong. Establish isolation of the true setting, angular distribution, the sign labels, latency, independent trial generation and readout errors separately. The test applies to one predeclared comparison at the larger width. It does not resolve the exact matched-contrast boundary statistically. No new detector measurements were made.
