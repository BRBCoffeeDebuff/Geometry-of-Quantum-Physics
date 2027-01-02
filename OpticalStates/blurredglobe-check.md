# Noisy-sphere tests and a numerical failure mode

[Reader](blurredglobe.md) · [Proof](blurredglobe-proof.md) · [Literature and protocol](blurredglobe-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B blurredglobe.py
OPENBLAS_NUM_THREADS=1 python3 -B blurredglobe_plot.py
~~~

[185 rows](blurredglobe-data.csv) · [Code](blurredglobe.py) · [Plot](blurredglobe_plot.py)

The four **binary** rows give the normalization parameter in index, quadrature information in bits in value, maximal universal visibility in reference and desired common visibility in extra. The 101 **line** rows are analytical plotting coordinates. No trials enter these rows. The 320-node integral checks normalization to $10^{-8}$ and gives the information curve at the selected contrasts. The root uses the closed integral of the even part.

The 32 **legendre** rows compare the one-sign power series with adaptive quadrature of the Legendre polynomial against the smooth kernel, through degree 16. Column extra is absolute error. All agree to the declared absolute tolerance. At contrast 0.1, degree 14, direct integration even returns the wrong sign. The series gives $3.58\times10^{-17}$ and quadrature gives $-3.04\times10^{-17}$. Degree 16 has magnitude $2.71\times10^{-19}$. Agreement within an absolute tolerance cannot resolve such fine structure. The all-degree claim rests on the sign proof.

The 48 sample rows use seed 55716, independent uniform sphere proposals and rejection sampling from the density. For each contrast and angle in radians (extra), 160,000 accepted points are shared across three comparisons. Value and reference are frequencies and targets for the first answer. The index gives the angle number. The standard error uses the target. Hemisphere tests and comparisons of a random pair agree to six standard errors plus five counts throughout. This is a code check, with correlated readouts. At contrast .90 and aligned input the random pair gives .59298 against .59314. As a deliberately broken attempt to reach the equal-contrast target .63333, the closest mark among all three gives .80026. Even at contrast .10 that rule gives .37824 against .36667.

The experiments check the constructive direction and numerical conditioning. No simulation here bounds the least extra information for a real apparatus. For a finite, calibrated trial of the specific ideal recording law see [57I](sixtrine-check.md).
