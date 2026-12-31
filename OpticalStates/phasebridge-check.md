# Separating average recovery from the law of the noise

[Reader](phasebridge.md) · [Proof](phasebridge-proof.md) · [Literature and protocol](phasebridge-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B phasebridge.py
OPENBLAS_NUM_THREADS=1 python3 -B phasebridge_plot.py
~~~

[Code](phasebridge.py) · [Figure](phasebridge_plot.py) · [258 rows](phasebridge-data.csv)

All results are conditional mathematics or simulations. Input to the code is in units $k=1$. The depth axis is a smoothing coordinate, with no assumption about the speed of light.

* Compare direct integration of the unconditioned real Gaussian densities for endpoints 0.8 and −0.3, gaps 0.37 and 0.83. At scales 0.125, 1 and 8 the conditional mean stays 0.416942 while the variances go from 0.01455 to 0.93143.
* Build seven finite generators from their discrete spectra. Exponentiate the matrices and check probability composition and conditioning at unequal gaps. For the continuous circle integrate products of the two densities on 16 through 1,024 angles. The maximum short-strip mean error for the Poisson kernel drops from 0.322 to below $2\times10^{-15}$. The matched angular diffusion control retains an error near 0.736. The diffusion sum uses 40 modes even at the shortest gap 0.08, with omitted terms bounded by a decreasing geometric tail starting at $2e^{-0.08(41)^2}$. Tolerance $10^{-8}$ after refinement. The curves are quadrature evaluations.
* Independently sample Gaussian innovations, wrapped Cauchy jumps and ordinary angular Brownian increments. Seed 55615, distinct batches of 10,000 and 250,000, six standard errors for regression checks. At 250,000, the outside fraction is $0.15822\pm0.00073$ for the Gaussian against $\operatorname{erfc}(1)=0.157299$ and zero for the circle. The two circle laws match the endpoint correlation. The real part of $(U_h-(U_0+U_{2h})/(2\cosh h))U_0\bar U_{2h}^2$ at $h=0.5$ has means $-0.00069\pm0.00096$ for the jumps and $-0.08810\pm0.00095$ for diffusion. The latter predicts $-0.08916$. Error bars are single standard errors.

## Proposed emulator check

Use one component, with an independently calibrated radius $R$ and common power scale. Register whether its absolute value exceeds $R$ at a fixed section. Count all 2,000 independent stationary preparations. Include clipping, additive read noise, threshold drift and initialization in a prior bound of 0.02 on the change of this probability, with failure probability 0.005. One prespecified test rejects the fixed-radius model above $0.02+\sqrt{\log(200)/4000}\simeq0.0715$, with total false rejection at most 1%. The Gaussian comparison predicts 0.1573 before bias. The mathematical emulator has no reason to exhibit irreversible detection. An actual vacuum interpretation would require an independent mapping to physical probes, including the meaning of the auxiliary coordinate.
