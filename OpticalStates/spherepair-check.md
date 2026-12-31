# Independent calculations and limits

[Reader](spherepair.md) · [Proof](spherepair-proof.md) · [Literature and protocol](spherepair-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B spherepair.py
OPENBLAS_NUM_THREADS=1 python3 -B spherepair_plot.py
~~~

[455 rows](spherepair-data.csv) · [Simulation](spherepair.py) · [Plot](spherepair_plot.py) · [Screen](spherepair-protocol.md)

At nine angles and eight decision weights integrate the positive part of the two densities, compare with the eigenvalues of the two by two matrix and the closed expression. Three affinity calculations use angular quadrature, complete elliptic integrals and the weighted advantage integral with $k=1/r^2$. Agreement is within $10^{-8}$ absolute. An initial direct angular integral raised a roundoff warning at $10^{-4}$ radians. A sine substitution clusters nodes at its two square-root endpoints. The revised test also passes with warnings treated as errors.

Seed 55708, 150,000 independent draws per row. Project a uniform disk onto the facing hemisphere to obtain the cosine law, rotate to the prepared axis and ask the selected question. Direct hemisphere frequencies agree at six standard errors plus five counts. Uniform sampling **on the hemisphere** instead misses a rate by more than 0.10. The angular and asymptotic grids are deterministic. In small-angle rows $k$ stores the sine of the half angle.

An interferometer with one excitation and a programmable lossless two-mode mixer implements the projective comparison. At right angles with equal priors both models predict success $(1+1/\sqrt2)/2$. The separation in that observable is zero. Dark gates, extra excitations and missed photons would need an independent record model. No finite sample of these ideal binary decisions distinguishes the two explanations. No amplitude calibration or physical unit of action was inferred.
