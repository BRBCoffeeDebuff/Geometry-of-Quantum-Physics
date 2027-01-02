# The complete set of saturating sign tables

[Overview](trineface.md) · [Protocol](trineface-protocol.md) · [Replay](trineface-check.md)

Take the arbitrary [planar projection model and scores](freecurves-proof.md). Consider equality $R=1/2+C/4$. This is the exposed face maximizing $R-C/4$. Equality alone forces the contacts in 50J and hence confines the tables to an affine space of dimension at most three by the [exact minor](freecurves-check.md).

## Parametrization

For the three amplitudes $A_0,A_1,A_2$ of [50J](freecurves-proof.md) define
$$p=g(|A_0|^2+|A_2|^2)+2\operatorname{Re}(z A_2\bar A_0)+\frac{16-7g}{9}|A_1|^2,\qquad g=4-6C.$$
Use a pure input first, extending to the disk by mixing. Here $z$ is complex. At $g=1$ these are the previous tables, and at $(g,z)=(0,0)$ this is the central isometry. Indeed $4K_1/3$ is that isometry. Both types saturate the bound. Interpolation gives the stated pair score and the same contact equations for all real parameters, including algebraic extrapolation. The three directions are independent, since the pair matrix is
$$C I+\frac14\begin{pmatrix}\Re z&\Im z\\\Im z&-\Re z\end{pmatrix}.$$
Consequently this exhausts the contact space. Using these amplitudes as a basis of known polynomials has made no assumption that the coefficients form a positive matrix.

## Two individual rate tests

* Align the signed axes at angle $t$ and take the opposite input. Substitution gives $p=(g-\Re(z e^{-2\mathrm i t}))/128$. Thus $g\ge |z|$.
* Take signed directions $1,1,v$ with $v=(-1+\mathrm i\sqrt{15})/4$. Then $B=2+v$ has modulus 2. Use the unit input $w=-B/2$. Both $A_0$ and $A_2$ vanish. The central amplitude is nonzero since $\bar B-B^2\bar v/2\ne0$. Thus $16-7g\ge0$.

These conditions are also sufficient. The Hermitian matrix of the outer quadratic form has eigenvalues $g\pm |z|$, and the central coefficient is nonnegative. Diagonalizing gives squared amplitudes of Kraus operators formed from linear combinations of the original ones. Trace preservation follows because $K_0^\dagger K_2=0$, $K_0^\dagger K_0+K_2^\dagger K_2=7I/16$ and $K_1^\dagger K_1=9I/16$.

Thus the exact domain is
$$2/7\le C\le2/3,\qquad |z|\le4-6C.$$
Every such table is quantum. Conversely every quantum channel with the specified equatorial preparation and tests satisfies the planar hypotheses, so the equality families coincide on these records. This does not classify internal channels, unmeasured axes, joint entangled tests or systems outside the equality face.
