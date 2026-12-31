# 44I · Three paths in simulation and in the laboratory

[Read first](thirdpath.md) · [Proof](thirdpath-proof.md) · [Protocol](thirdpath-protocol.md)

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/thirdpath.py
python3 -B OpticalStates/thirdpath_plot.py
~~~

[Versions](README.md#replay) · [Code](thirdpath.py) · [Figure source](thirdpath_plot.py). Deterministic, no seeds.

* [Propagation](thirdpath-data.csv) starts with a conventional number state, coupling the first mode successively to each empty mode. Each real skew matrix has entries $\sqrt{k_1(k_j+1)}$ transferring a unit between modes. Matrix exponentials give the amplitudes. Phase rotations and the transpose in reverse give the return. No histogram formula drives those matrices. Compare with the multinomial formula and the power of the wave overlap at totals 1, 2, 3, 4, 6 in equal thirds, 60/30/10 and 40/30/20/10. Errors are below $10^{-8}$. This checks the conventional comparator. It starts with a number basis.
* For equal arms exact integer coefficient tests compare convolution of all phase differences with the histogram autocorrelation, including 127 distinct differences at six units. [Phase grids](thirdpath-phase.csv) separately refine both relative phases. At six units a grid with 12 samples on each axis doubles the extreme coefficient. With 13 samples its absolute error is below $10^{-15}$. These evaluations assume the simulated bandwidth.
* [Amount equations](thirdpath-levels.csv) use occupied triples at each total. Least squares with supplied total $3.7n$ recovers step 3.7 within $10^{-13}$. The nonlinear levels of 44H leave a deficit of 1.2 at three units. [Altered weights](thirdpath-control.csv) give [identical marginals](thirdpath-marginals.csv) by integer summation. A [joint phase scan](thirdpath-scan.csv) gives the predicted separation at 120°.

## A prospective joint comparison

Use three quanta in a known single frequency and input mode, two vacuum inputs, an equal splitter and phase turns $0,2\pi/3,4\pi/3$. Reverse with the inverse network. Measure all three outputs in one fixed window. Score full return only for three in the input port and confirmed blanks elsewhere. Include every attempt, including missed, partial, late, overflow and ambiguous outcomes as nonreturns. Use direct histograms on separate trials to check the candidate table. The altered joint distribution plus the characteristic phase law predicts $1/3$. Conventional number optics and the equal-displacement rule give zero. For a classical complex wave the original port has zero final intensity. That gives no individual click statistics without a detector law.

Independently calibrate source number and purity, mixing matrix and inverse, phase drift, distinguishability, path loss, detector efficiency, spurious events, dead time and classification. Require their combined effect on this unconditional probability at most .02 for each comparator. High loss may make the specification unattainable. At least four full returns in [29 independent attempts](thirdpath-test.csv) reject the near-zero prediction in the one chosen direction, with size at most .002548 at .02 and miss probability at most .008221 at $1/3-.02$. These are exact binomial tails for a future comparison. Other phases and splits are diagnostic. A failure challenges the preparation, interferometer, return rule or meter together. No physical implementation of the altered table is asserted. No experiment was run.
