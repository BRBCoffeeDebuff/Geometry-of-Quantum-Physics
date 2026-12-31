# 30Z · A number bound uniform in the surviving action scale

[Reader's version](unit.md) · [Originality screen and fixed design](unit-protocol.md) · [Code](unit.py) · [Design data](unit-test.csv)

## Claim and scope

Fix two effective modes at the readout, identity of the gates, a balanced passive splitter with calibrated signs and delay, and a common quadrature unit $\sqrt{A_0}$ independent of vacuum noise. Compare ordinary oscillator models $[Q_j,P_k]=ia\delta_{jk}$ in these dimensionless coordinates, with common unknown $a>0$. One excitation at angular frequency $\omega$ carries energy $a A_0\omega$ above vacuum. This compares descriptions of restricted records, with no variation of the SI value of Planck's constant. Accept the quantum probability rule. Make no assumption on purity, total number, independence of modes or a finite number cutoff.

For independent identical preparations take a uniform independent common angle on $[0,\pi)$, correcting the late axis for the known advance. Record the two commuting signed projections e and y. Reconstruct

$$
X=(y-e)/\sqrt2,\qquad Z=(e+y)/\sqrt2 .
$$

This real orthogonal change, applied identically to position and momentum, is symplectic for every a. It is the usual passive inverse in homodyne tomography. Let S and V denote the reconstructed signal and spare. Use even functions of **one** of X,Z at a time. Averaging over the half circle then equals averaging over the full circle, which removes all number coherences in each reduced state. Common rotation can leave coherences in a joint fixed-number subspace. No joint dephasing or statistical independence is needed.

Under the error and sampling model below, the chance of passing all tests when either the scale is outside $(.8,1.25)$ or the population of $|1_S,0_V\rangle$ is at most .62667914 is below .003808. This is a test of a union of nulls. Confidence coverage alone does not establish that any member of the oscillator family fits the entire record.

## Four functions of the readings

Write D for Dawson's integral. From [30W](bracket-proof.md#one-lower-comparison-covers-a-continuum) use

$$
f_L(x)= L\int_0^\infty k e^{-Lk^2/4}\cos(kx)\,dk
=2-4zD(z),\quad z=x/\sqrt L,\qquad
D(z)=e^{-z^2}\int_0^z e^{u^2}\,du .
$$

The observable mean on a number state n is $(1+q)q^n$ with $q=(L-a)/(L+a)$ and $|f_L|\le2$. The derivation integrates the Laguerre characteristic function. Thus the mean of $f_{.8}(X)$ cannot be negative at $a\le.8$. For an independent classical projection of a fixed random field, averaging over the angle instead gives $2\exp(-R^2/.8)$ at every radius R. A negative result also excludes this particular classical readout. Allowing the signal, gain or selection to depend on the angle invalidates the comparison.

From the [upper comparison](bracket-proof.md#one-upper-comparison-without-an-energy-cutoff), the mean of $\exp(-2 Z^2)$ is at most $1/\sqrt{1+2a}$, attained by the oscillator vacuum. In particular it is at most $1/\sqrt{3.5}$ at $a\ge1.25$. These two necessary conditions are common to all states in the corresponding outer ranges.

The other two scores are the familiar vacuum and one-photon patterns at **nominal** scale one. Define

$$
F_0(x)=f_1(x),\qquad
F_1(x)=\left.(2L\partial_L-1)f_L(x)\right|_{L=1}
=4xD(x)+(2x^2-1)f_1(x).
$$

The derivative multiplies the cosine kernel by $1-Lk^2/2$. Differentiation under both integrals is allowed by a polynomial times a Gaussian in k near $L=1$. Since $2L\partial_L q=1-q^2$, the diagonal means for arbitrary a, now with $q=(1-a)/(1+a)$, are

$$
v_n=(1+q)q^n,\qquad
h_n=(1+q)\left[-q^{n+1}+n(1-q^2)q^{n-1}\right].
$$

The second summand vanishes at n = 0. At q = 0 these are exactly the indicators of zero and one, respectively. This is conventional number reconstruction. The robustness question is how much other numbers can contribute for **every** scale still in play.

## Why a width of five suffices

The absolute cosine integral for $F_1$ is at most $2\int_0^\infty e^{-u}|1-2u|\,du=2(4e^{-1/2}-1)<3$ with $u=k^2/4$. For the sharper lower bound use evenness and write

$$
F_1(x)=4x^2-2+8x(1-x^2)D(x).
$$

On $0\le x\le1$ this is at least −2 directly. Beyond 1 it suffices to prove $D(x)\le r(x)=x/[2(x^2-1)]$. Using $D'=1-2xD$ gives

$$
\frac{d}{dx}\big[e^{x^2}(r-D)\big]
=e^{x^2}\frac{x^2-3}{2(x^2-1)^2}.
$$

Its primitive on the left has minimum at $\sqrt3$. There $D(\sqrt3)/\sqrt3=e^{-3}\sum_{k\ge0}3^k/[k!(2k+1)]<4.223/20<1/4=r(\sqrt3)/\sqrt3$. Sum through k = 9 and majorize the tail from k = 10 by a geometric series of ratio $3/11$. The degree-nine partial sum for $e^3$ exceeds 20. This proves $-2\le F_1\le3$ globally. The bound is analytical, independent of numerical coverage of the tails.

## Number content without a known scale

In the surviving interval $|q|<1/9$. Then $v_0\le10/9$ and $v_{n\ge1}\le10/81$. For the signal, $h_1=(1+q)(1-2q^2)$ increases throughout this interval since $1-4q-6q^2>0$. Its upper bound is $790/729$. Also $h_0\le10/81$. For $n\ge2$,

$$
|h_n|\le(10/9)(1/729+2/9)<1/4
$$

since $n(1/9)^{n-1}$ is decreasing there. Boundedness allows mixing over any occupation law. If the ideal means of $F_1(X)$ and $F_0(Z)$ exceed .900 and .960, respectively, then

$$
P_S(1)>\frac{.900-.25}{790/729-.25}=.77967914\ldots,\qquad
P_V(0)>\frac{.960-10/81}{10/9-10/81}=.847.
$$

The projectors commute. The probability for both is at least the sum less one, so it exceeds **.62667914**. The total-number operator is preserved under passive mixing. A total of exactly one across the two physical modes has probability at least this large. The estimates used separate extrema across scales and indices, so this is a sufficient lower bound with no optimality claim. It does not identify a launch or select a site.

## Error, power and calibration

Use 524,288 independent pairs. Count every gate. Require bounded scores even on faults, e.g. by assigning zero to a missing record and charging its worst possible mean shift. Use a total adverse error of .005 per mean separately, both for rejection and for forecast power. These are requirements on independent calibration of both gains, timing and pairing, mode selection, phase correction, electronics and lost readings. A zero score for an unknown missing reading alone cannot guarantee the requirement. In particular the [30Y alarm](mismatch.md) has **not** been proved sufficient for the two number scores. This proof assumes matched continuous uniform axes. A finite source energy bound has not been imposed.

| Mean | Boundary under the corresponding null | Pass if | Range width | Forecast |
|---|---:|---:|---:|---:|
| $f_{.8}(X)$ | 0 | below −.025 | 4 | −.049383 |
| $\exp(-2Z^2)$ | .534523 | above .556 | 1 | .577350 |
| $F_1(X)$ | .900 | above .917 | 5 | .950000 |
| $F_0(Z)$ | .960 | above .975 | 4 | 1 |

For the forecast only, take a = 1 with spare vacuum and signal a vacuum–one mixture of one-excitation probability p = .95 after matched loss. Ordinary quantum optics gives the last column directly by mixing the n = 0,1 values. At each boundary subtract .005 from the distance d between the boundary and cut, then use the one-sided Hoeffding bound $\exp[-2N((d-.005)/W)^2]$ with width W. Similarly use distance from forecast to cut for miss probabilities. Thus the statistical margins for the number tests are .012 and .010. The [sum over four](unit-bound.csv) gives size at most .003807018 and joint power at least .99999999997. The tests can share all records. A continuum of candidate scales has already been covered by inequalities uniform in a. A conservative union over the five designs 30V–Z gives nominal size below .00559, leaving .004 for a separate joint calibration failure budget if a .01 family target is desired. A failed test is inconclusive. These conditional calculations do not establish the required experimental precision.

## Where the energy went

Consider otherwise identical trials randomly routed to **either** homodyne readers **or** receivers. A relation between these experiments requires the same input state at a common boundary, an independent switch and a specified receiver channel. Even granting this, the incoming population and observed flags do not determine the paid energy. Take the forecast state after division, vacuum with weight $1-p$ and the pure single excitation $(|1_{\rm late}\rangle-|1_{\rm early}\rangle)/\sqrt2$ with weight p. The phase sign fixes the field cross term.

Give each site j a flag F with degenerate levels, a designated pad D and an unobserved equal-frequency output R, all initialized. On vacuum and the one-excitation space use

$$
|0\rangle\longmapsto|0_F,0_D,0_R\rangle,\quad
|1_j\rangle\longmapsto|j_F\rangle
\big(\sqrt c\,|j_D,0_R\rangle+\sqrt{1-c}\,|0_D,j_R\rangle\big).
$$

Here j on a register means a single mark or excitation at that site. Orthogonality and normalization hold for all $0\le c\le1$. The input wave modes end empty, and the map preserves energy exactly in each branch. It can be implemented as the restriction of a product of two local isometries, extended unitarily by completing bases within each energy sector. No permanent amplification, free erasure or thermodynamic reset is inferred. This suffices for a counterexample at the pre-reset observation time. The outputs R are outside the paid pad even when housed inside the same instrument.

The flag law in order silent, early, late, both is $(1-p,p/2,p/2,0)$ for every c. The mean retained energy is $pc\, a A_0\omega$ and the rest is $p(1-c)\,a A_0\omega$. There is no positive lower bound on pad payment from the tested input and these flags. Perfect unit capture in every one-excitation branch would transfer the lower bound to pad occupation for a number-conserving absorber initialized in vacuum. It would be a new physical premise. The example also leaves a classical model of flags alone free to route an energy carrier at random. Its flag statistics cannot settle the independent field test.

## Independent checks and reproduction

Run unit.py and unit_plot.py under the [replay instructions](README.md#replay). [Hermite integration](unit-basis.csv) covers eight scales including held-out .94 and n = 0 through 23. Direct squared wavefunction integration at orders 192 and 320 changes the values by less than $1.6\times10^{-14}$ and the final maximum analytical discrepancy is below $1.7\times10^{-14}$. Direct cosine integration to k = 24 at 71 points agrees within $10^{-8}$, with negligible Gaussian tail. The algebra, independent of the sampled grid, covers higher numbers and all in-between scales.

[Simulations](unit-data.csv) draw the two observed channels from the [joint quadrature density](bracket-proof.md#what-is-observed-and-what-is-supplied), using seed 3002601. Common rotation drops out for this forecast. All 20 planned mean checks lie within simultaneous 99% radii .002813 times each width. Sample estimates above one are retained as measured. The .95 and pure-one examples pass, the .40, .75 and held-out .87 examples fail, as do all shuffled pairings. Shuffling is a diagnostic only. It invalidates the original sampling assumptions. [Receiver checks](unit-receiver.csv) explicitly apply the isometry to the coherent split and verify orthogonality, probabilities and balance. At 25 scales, 200 random pure states per scale on a 12 by 12 number basis check the mixture and joint inequalities to $10^{-9}$, seed 3002602. The trials and basis ranges in these checks are numerical diagnostics. No laboratory data enter the proof.
