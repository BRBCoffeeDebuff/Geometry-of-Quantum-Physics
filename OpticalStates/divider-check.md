# 44E · Independent checks and the two-unit test

[Explanation](divider.md) · [Proof](divider-proof.md) · [Screen and frozen tests](divider-protocol.md)

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/divider.py
python3 -B OpticalStates/divider_plot.py
~~~

[Versions](README.md#replay) · [Code](divider.py) · [Plot](divider_plot.py). Deterministic calculations. No trial data or random seeds.

* [Independent propagation](divider-wave.csv) exponentiates a real skew matrix with links $\sqrt{(n-j)(j+1)}$ between adjacent occupations, starting at $(0,n)$. The generator conserves norm and total. This tests the conventional number-state comparator. It assumes occupation sectors. Squared amplitudes agree with the binomial law within $10^{-14}$ for vacuum and 1, 2, 4, 9 units, including 70/30 and both endpoints.
* [Budgets](divider-data.csv) and [mean curves](divider-curve.csv) use the explicit candidate histograms. [Refinement](divider-convergence.csv) varies quadrature from 4 to 128 Gauss nodes in angle including the Jacobian for uniform fraction. Compare 384 nodes, then vary a central derivative step between .03 and .00003 radians at 128 nodes, clipped near endpoints. Largest final change in a cost or mean was $6.1\times10^{-9}$ or less. The derivative comparison tests the implementation of the costs independently of the exact score. A deterministic grid is no sample of physical trials.
* Two unit transfers give $C=D=\mu=2$. A whole-pulse lottery gives $C=1,D=4,\mu=2$, a unit twice as large. A .2/.3/.5 mixture of vacuum, one and four units returns scale one. A rescaling to 3.7 is tracked. A 50/50 mixture of whole transfers of sizes 1 and 1.5 gives scales 1.25 and 1.30. The fractional lottery in the proof gives 1 versus 1.04281. Its centered test gives 1 twice. The biased odds control also passes the centered test. The column called residual uses trial unit one, so even a perfect law in other units may give a positive value.

## A narrow prospective rejection

Use a separately prepared two-excitation state in one narrowband input, vacuum in the second, a lossless rotation and two calibrated energy meters. Independently establish a candidate action $a$ on separate preparations. Read each energy divided by angular frequency. Bin as a middle event when **both** readings are within $a/2$ of $a$. Score all other records including loss and no response as zero. No selection on the measured total. At a power fraction .70 the conventional ideal probability is .42. A device that routes the whole two-unit pulse to just one output with probabilities .70 and .30 has ideal probability zero. A deterministic wave of the same amount would give $(1.4,.6)a$ and pass this particular bin every time in the absence of noise.

Independently calibrate source purity, splitting fraction, linewidth, meter resolution, losses, cross-talk, drift and background. Require their **combined** effect on the unconditional middle rate at most .02 for both hypotheses. A low-efficiency detector pair will fail this requirement. Fix timing windows before the trials and space them beyond recovery. In [18 independent trials](divider-test.csv), three or more middle records reject the whole-pulse law at size at most .005213. The miss probability against a .40 rate is .008227. These are exact binomial tails under the error budget, conditional on valid calibration. Only this comparison is designated for rejection. It distinguishes two specified mechanisms. It cannot verify equality across settings, the universality of a unit or a difference from quantum physics.
