# 31N · A bound for two linear polarizations in a finite cone

[Explanation](cone.md) · [Search and predeclared test](cone-protocol.md) · [Code](cone.py) · [Record](README.md)

## 1. Rays, amplitudes and what the apparatus reads

In the target rest frame use $x=E/(mc^2)$ and launch along $+z$. The ray leaves along $n=(\sin\theta\cos\varphi,\sin\theta\sin\varphi,\cos\theta)$, $z_n=\cos\theta$. Use real electric-field unit vectors $e,f$ for the incident and analyzed outgoing linear polarization. Each is transverse to its own ray. Write

$$
r=\frac{1}{1+x(1-z_n)},\qquad
d=\frac{r+1/r-2}{2}=\frac{x^2(1-z_n)^2}{2[1+x(1-z_n)]}.
$$

Here $r$ is the [recoil energy ratio](recoil-proof.md#5-what-can-two-angles-actually-test). The unit of differential cross section is $r_e^2$, where $r_e$ is the classical charge radius (length). For a fixed mass and charge the following dimensionless factors multiply this unit.

| Model | Factor per outgoing linear analyzer | Inputs |
|---|---|---|
| Classical electric dipole | $(e\cdot f)^2$ | Low-energy angular limit, no recoil |
| Minimal charged scalar | $r^2(e\cdot f)^2$ | Point charge, scalar QED at tree level |
| Unpolarized free electron | $r^2[(e\cdot f)^2+d/2]$ | Point Dirac coupling at tree level, initial spin average and sum over final spin |

The dots in the table are Euclidean. For the scalar, [Holstein Eq. (9)](https://arxiv.org/pdf/gr-qc/0607045) simplifies in the rest frame with both polarization time components zero. Each exchange diagram contains a contraction with the initial target momentum and vanishes. The contact term leaves the transverse dot product. All three terms matter in a general gauge. The electron result is the polarized Klein–Nishina formula, e.g. [Sommerfeldt et al. Eq. (5)](https://arxiv.org/pdf/2604.14748) integrated over outgoing energy. It is not implied by kinematics. In both cases the two-body phase space produces $r^2$. This factor and the normalized rate require scattering theory.

**Independent calculation.** In units $m=c=1$ use initial and final photon momenta $k,l$, initial electron $p=(1,\mathbf0)$ and $q=p+k-l$. Set the energy of $l$ by the condition $q^2=1$ along the chosen ray. With metric $+---$, real polarizations and spinors normalized by $\bar uu=2$, remove the squared charge and divide the amplitude by two. Compute all four entries

$$
M_{ba}=\frac12\bar u_b(q)
\left[
\frac{\not f(\not p+\not k+1)\not e}{2p\cdot k}
-\frac{\not e(\not p-\not l+1)\not f}{2p\cdot l}
\right]u_a(p).
$$

Here $\not v=\gamma^\mu v_\mu$. The [spin calculation](cone-spin.csv) uses the matrices directly, then $r^2\sum_{ab}|M_{ba}|^2/2$. No polarization cross section enters that calculation. Replacing either polarization by the corresponding ray tests gauge invariance. The maximum amplitude norm after replacement was $8.5\times10^{-12}$ or less. Dropping the second diagram raised it above 2.1. The first implementation accidentally used the Dirac matrix $\gamma^0$ to lower a four-vector index. It failed the external spinor equation. The corrected version uses a distinct metric and verifies the Clifford algebra, transversality and spinor equation. Across the tested energies, planes and axes the maximum reduced intensity discrepancy was below $1.2\times10^{-11}$. For $x\to0$ the extra per-axis weight is of order $x^2$, while $r\to1$. It also vanishes exactly forward.

## 2. An intensity fit that fails one more measurement

Let $s=(-\sin\varphi,\cos\varphi,0)$ denote the polarization perpendicular to the scattering plane. In that plane take the incident axis $p_i=(\cos\varphi,\sin\varphi,0)$ and outgoing $p_o=(z_n\cos\varphi,z_n\sin\varphi,-\sin\theta)$. Write $P$ for the incoming intensity fraction along $s$. Using the table, the electron weights in the order $s,p_o$ are

$$
r^2\left(P+d/2,\ (1-P)z_n^2+d/2\right).
$$

The sum is $r^2[P+(1-P)z_n^2+d]$. In particular at $x=.35$, $\theta=90^\circ$, $\varphi=0$ and incident horizontal polarization, $d=.04537037$ and $P=0$. The electron gives equal light in both output axes. Pure transverse projection gives zero in both.

Allow any two **diagonal** gains. This means each incoming component can feed only its corresponding outgoing component. They can depend on energy and direction with arbitrary phases, even incoherent fluctuations independent of input setting. The following pair reproduces the electron total for *every* linear input and *every* direction,

$$
r^2\left((1+d)P,\ (z_n^2+d)(1-P)\right).
$$

Its coefficients were chosen from the target formula. For example use the positive square roots as the two entries of a Jones matrix in these bases. This fits both orientation-dependent intensities. At $P=0$ its first output vanishes even with recoil. Reflection in the plane forces a single ordinary linear amplitude commuting with that reflection to be diagonal, since $s$ changes sign and each in-plane axis is fixed. Invariance of the **intensity distribution** under reflection is weaker. Unseen target states can carry the missing transformation. The fitted model is a comparison for the observed cone, with no claim to a full microscopic or globally smooth scattering law.

**Counterexample to uniqueness.** Keep the transverse projection amplitude $r\,\mathrm{diag}(1,z_n)$. Add four mutually incoherent field contributions, each copying just one input axis to just one output axis with amplitude $r\sqrt{d/2}$. For example randomize their relative phases independently. On summing intensities each output receives $r^2(d/2)[P+(1-P)]$. This reproduces the electron table for every real linear input and analyzer. It assumes the extra term and the loss of coherence. This is an input-output construction, with no dynamics of an electron, individual absorption law or justification of those weights. The simulation attaches the same count sampler to all intensity predictions. It cannot certify particle statistics from classical intensities.

## 3. A cone with an unknown response

Every independent launch selects horizontal D or vertical B with equal probability. For clean records the opposite polarization has incoherent weight at most $\eta=.001$ in either preparation. The **true** direction lies inside 3° of $+x$. Set $h=\sin 3^\circ$, $b=h^2+.001$. Since $n_x\ge\cos 3^\circ$,

$$
|z_n|\le h,\qquad
\sin^2\varphi=\frac{n_y^2}{n_x^2+n_y^2}\le h^2,\qquad
P_D\le b,\quad P_B\ge 1-b .
$$

We require the same distribution of energy and flux for both settings and a common nonnegative efficiency before labeling, arbitrary across directions and energies. The two true outputs have the same acceptance for the electron lower bound. Detection can be arbitrarily rare. Treat polarization analysis as the ideal two-axis readout followed by a label error of at most .10 on either true class at every setting. A coherent misalignment does not automatically have this form. At most .001 of the **population of complete records** may be otherwise arbitrary. One cannot replace that by a .001 defect rate per launch when most launches are missed.

Write $D$ for the population fraction of complete records with the first setting and $Q$ for the fraction with both the first setting and the *reported* perpendicular label. For any diagonal gains, at each direction the true first-setting perpendicular intensity is at most $b$ times the sum of both settings' perpendicular intensities, because $P_D/(P_D+P_B)\le b$. If both vanish there is no contribution. Integration preserves the bound. Accounting pessimistically for analyzer errors and defects gives

$$
Q\le b+.10D+.001 .
$$

This holds without fitting the dark intensity. In particular if $D\le.065$, then $Q\le.011239053$.

For a free electron, bound $d$ on $x\in[.349,.351]$ by $d_-,d_+$ using the endpoints of $x(1-z_n)$. They are approximately .04110 and .04982. For complementary settings the total clean weight after stripping $r^2$ is $1+z_n^2+2d$. Even if the two impurity fractions are unequal, each setting's total lies between its ideal value and that value shifted by .001 toward the opposite one. In particular increasing $P_B$ or decreasing $P_D$ reduces the fraction of D. For the lower bound on the perpendicular fraction $(P_D+d/2)/[(1-z_n^2)(P_D+P_B)+2z_n^2+2d]$, increasing $P_D$ increases that fraction. Thus the most conservative values for this lower bound are $P_D=0$, $P_B=1$. For the upper bound on D use the fact that the D projection weight is at most $h^2+.001$ and the B projection weight is at least $1-h^2-.001$. This gives

$$
Q\ge .999(.90)\frac{d_-}{2(1+h^2+2d_-)}>.01702,
\qquad
D\le .001+\frac{b+d_+}{1+2d_+}<.04971 .
$$

The last D bound uses the *direct projection weights* $1-(n\cdot e)^2$. Bounding the two terms of the in-plane projection independently would yield a looser result. These are pointwise inequalities between unnormalized nonnegative weights, so they hold under common reweighting before taking ratios.

## 4. Count uncertainty and calibration

At $6\times10^{10}$ independent identically distributed launches store the four setting/label cells together with all no-record trials. Keep timestamps, veto reasons and ambiguous events for diagnostics. No-record includes no scatter, missed acceptance, inefficiency and all vetoes. The simulation lumps them together. Conditional on the total $n$ of complete records, the four categories are multinomial. The fixed rejection rule requires simultaneously $n\ge50000$, $\hat D\le.058$, $\hat Q\ge.014$. When $n$ is too small the design is inconclusive. The test does not select a denominator after looking at either polarization cell.

For a Bernoulli mean use the Chernoff bound $\exp[-n K(a,p)]$, where $K(a,p)=a\log(a/p)+(1-a)\log[(1-a)/(1-p)]$ and the tail points away from $p$. For each $n\ge50000$ the null with $D>.065$ has to cross .058 downward. Otherwise $Q\le.011239053$ has to cross .014 upward. The larger bound is $1.24\times10^{-7}$ or less. This controls the unconditional size by averaging over $n$. For the electron alternative, the two conditional failures use the bounds on $D,Q$ above and a union bound. At cleanly calibrated total record probability at least $10^{-6}$, the chance of missing 50,000 records is at most $\exp[-60000(1-5/6)^2/2]$. The total miss bound is below $4.62\times10^{-7}$. See [design data](cone-design.csv). The conservative numerical margin reflects a very large assumed exposure.

**Conditions for a real measurement.** Before collecting the test sample, use independent beam polarimetry and switched fluence monitors, direction standards and aperture scans, recoil and beam-energy calibrations, and polarization tomography of the analyzer over all accepted directions. Check for unequal throughput or coherent axis errors using superposed as well as basis inputs. To limit accidental associations, resolve dead time and record empty-beam gates, delayed windows, source-intensity scans and target-out runs. Bound the effect of target binding and motion, multiple scattering, additional radiation and track misreconstruction. Radiative corrections and solid-state corrections are absent from the tree-level model. An actual polarimeter with a second Compton scatter has a finite analyzing power and selection efficiency. A calibrated two-label error of .10 or better after selection is an assumption. Earlier camera modulation values do not establish it.

Calibration bounds need a simultaneous failure allowance within the predeclared .01 size and .05 miss. In particular with $10^{-6}$ complete probability, one misclassified background per billion attempts can already use the entire .001 defect allowance. With zero events in equivalent background-only trials it takes roughly $6.91\times10^9$ independent trials for a one-sided 99.9% upper bound of $10^{-9}$ per attempt, even before addressing representativeness or other defects. The feasibility of this precision on a free target is open. The inequality is the result. The trial budget is a conditional illustration, with no new experiment recommended on the strength of this simulation alone.

## 5. Checks, data and failure cases

Use the [pinned environment](README.md#replay). Run

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B Retention/cone.py
MPLBACKEND=Agg python3 -B Retention/cone_plot.py
~~~

* [Aperture table](cone-data.csv) gives the four true integrated weights per unit solid angle in units of $r_e^2$ before analyzer errors, plus two fractions with .08 symmetric label error. The setting probability of one half and solid angle multiply all four entries equally. The rows include the held-out energy .61 and width 7°. The nominal cone is uniform. A second weight $1+.6\sin a+.24\cos(2a)$ tilts acceptance in azimuth $a$ about $+x$.
* [Refinement](cone-refine.csv) compares Gauss–Legendre in the cosine of distance from the cone center and a periodic angular sum against a product midpoint rule. The maximum absolute errors of the 128 by 256 midpoint grid versus the 40 by 80 reference are below $6.0\times10^{-7}$ in the cells and $2.6\times10^{-7}$ in the fractions. The coarsest grids miss the tolerance. These differences estimate numerical resolution. They are unrelated to launch noise.
* [Counts](cone-test.csv) use multinomial sampling at fixed common flux calibrated to the specified electron yield. For the electron, 72,222 records include 1,577 first-setting perpendicular reports. For the fitted diagonal model those numbers are 71,850 and 333. The two-setting **intensity** is identical in expectation for those two models. The mixed wave control passes the joint electron comparison as well. The [50 exact count ranges](cone-bands.csv) use a Bonferroni allocation of .01 across both simulations, five models and five categories. The shorter run only checks sampling. Seeds 3114001–2.
* [Broken assumptions](cone-controls.csv) show that .014 input contamination or .45 label error puts the diagonal example inside the purported rejection region in the population. A uniform 10° aperture in this example still misses that region. The 3° guarantee cannot simply be applied there. Changing the assumed mixing, backgrounds or relative exposures can explain a disagreement. Rejection would rule out calibrated polarization-preserving transfer under the stated conditions. A qualified low joint rate would challenge the specified free-electron comparator. Neither outcome selects a microscopic mechanism by itself.
