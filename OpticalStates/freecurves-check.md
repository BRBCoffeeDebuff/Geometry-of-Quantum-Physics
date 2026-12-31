# An exact minor and an independent check

[Reader](freecurves.md) · [Proof](freecurves-proof.md) · [Screen](freecurves-protocol.md)

In OpticalStates under the [replay environment](README.md#replay)

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B freecurves.py
OPENBLAS_NUM_THREADS=1 python3 -B freecurves_plot.py
~~~

[Pivot list](freecurves-pivots.csv) · [Kraus tests](freecurves-data.csv) · [Axes](freecurves-axes.csv)

## Verify the minor

Flatten four tensor indices in base three in order input, first, second, third. Index digits $0,1,2$ mean constant, horizontal, vertical. Delete indices 0,27,54 for normalization and 4,5,8 for the specified pair entries. A row is the tensor product of four factors $(1,x,y)$, except that an angular derivative replaces its indicated factor by $(0,-y,x)$. All twelve angles are multiples of $30^\circ$ so the entries belong to $\mathbb Z[1/2,\sqrt3]$. Reduction modulo 13 with $\sqrt3\mapsto4$ is a ring homomorphism since $4^2=3\bmod13$. The generator of a 30-degree rotation becomes $(2,7)$. No floating point enters the minor.

Use angles indexed 0 to 11, add 6 for the input and permute offsets $(0,2,-2)$ for the questions using the order in the script. For each take the value then derivatives 0 to 3. The listed 75 original rows survive elimination with nonzero pivots in all 75 columns. Thus their determinant is nonzero also before reduction. The check uses only small integers. An independent floating-point grid of 36 angles gives rank 75 for the full 78-column problem to $10^{-10}$.

For five choices of coherence the code interpolates 81 input and question samples from complex matrix propagation, verifies the contrast and pair formulas and checks all contacts and derivatives on the larger grid to $10^{-10}$. Continuing the coefficients beyond the feasible disk gives a negative rate as predicted. Three tables and a plot replayed byte for byte. This is an exact-data inference, with no robustness guarantee from a rank count.
