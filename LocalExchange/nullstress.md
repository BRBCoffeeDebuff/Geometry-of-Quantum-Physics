# 71R · Pressure rules out a vacuum shortcut

[Index](README.md) · [Prior work and test design](nullstress-protocol.md) · [Program](nullstress.py) · [Data](nullstress-data.csv) · [Directions](nullstress-rank.csv) · [Boosts](nullstress-boost.csv) · [Trials](nullstress-trials.csv) · [Replay](README.md#replay)

**An energy reading leaves out the pressure.** Isotropic radiation and a positive cosmological constant can have equal energy density for one observer. Radiation pushes with pressure one third of that density. The cosmological term has negative pressure equal in magnitude to the density. An observer moving through the radiation sees the difference.

Our [finite spatial resolution](vacuumzero.md) picks a rest frame. Its background has the radiation pattern. Treating its divergent number as a cosmological constant would assign the wrong tensor. There is also a limit in the other direction. A genuine constant times the metric is invisible to a lightlike contraction, even if the constant is uncertain.

![Radiation, a metric term and a directed beam under boosts and lightlike contraction](nullstress.png)

## The cutoff keeps a frame

Use signature $(-+++)$, $c=1$ and the same isotropic filter on each electric and magnetic component as in 71P. In sector v the mean energy density is $\rho=v\mu_\epsilon$. Isotropy makes the mean flux zero. The spatial Maxwell stress in the energy-momentum tensor has expectation
$$
\langle T_{ij}\rangle=\rho\delta_{ij}-\lambda\langle E_iE_j+B_iB_j\rangle
=\tfrac13\rho\delta_{ij}.
$$
This follows from the trace of the last expectation and isotropy. Equivalently average unit transverse waves over directions. Thus scalar versus central subtraction of the **whole filtered tensor** differs by
$$
\Delta T_{\mu\nu}=\mu_\epsilon(V-1)D_{\mu\nu},\qquad
D=\operatorname{diag}(1,1/3,1/3,1/3).
$$

Here the difference is scalar-subtracted minus sector-subtracted. Its expectation in the original mixture is zero. The positive unit-density cosmological pattern is $-\eta$ with $\eta$ the Minkowski metric. In a frame of rapidity b the energy of D is $1+(4/3)\sinh^2 b$, whereas the energy of $-\eta$ remains one. On $\ell=(1,n)$ with $|n|=1$, the contractions are $4/3$ and zero. No multiple of the metric removes the cutoff's lightlike component. The result concerns the specified finite spatial filter. A renormalized tensor need not inherit its frame dependence.

## A short invariant-vector check

Suppose a symmetric spacetime tensor field T transforms covariantly under a positive-norm unitary Poincaré representation and the state vector $\Omega$ is invariant. Assume smeared $T(f)\Omega$ exists as a Hilbert-valued distribution. Let P project onto all translation-invariant vectors. This subspace is Lorentz stable since translations are normal in the Poincaré group. Then
$$
P T_{\mu\nu}(f)\Omega=Z_{\mu\nu}\int f(x)\,d^4x
$$
for some vectors Z. Indeed its pairing with any Hilbert vector is a translation-invariant scalar distribution, hence constant. A test of integral one supplies Z.

For a null vector $\ell$ a boost along its spatial direction maps it to $2\ell$. By covariance and invariance of the spacetime integral the unitary or its inverse therefore takes $Z(\ell,\ell)$ to $4 Z(\ell,\ell)$. A unitary preserves norms. Thus every such vector vanishes. This argument does **not** require each translation-invariant vector to be boost invariant.

In fact nine directions suffice in four spacetime dimensions. Test $n=\pm e_i$ to get $Z_{0i}=0$ and $Z_{ii}=-Z_{00}$. Test $(e_i+e_j)/\sqrt2$ for each distinct pair to get $Z_{ij}=0$. Hence $Z_{\mu\nu}=\eta_{\mu\nu}Z_*$ for one vector $Z_*$. If the trace in flat space vanishes, this whole projected term is zero. A scalar trace anomaly leaves no fluctuating orthogonal part if the trace applied to $\Omega$ is proportional to $\Omega$.

The conclusion concerns **only the translation-invariant projection**, not the full fluctuations of a local stress measurement. It does not classify admissible curved-spacetime counterterms. In particular it cannot by itself force $V=1$. The sector-wise normal-ordered stress of the two-sector example in 71P has zero projected background, and the two calibrations still coexist. At finite cutoff one must transform the filter frame as additional data. Holding it fixed violates the hypotheses of this proof.

## Which gravity would see it?

* **Mean source.** A semiclassical equation involving only $\langle T_{\mu\nu}\rangle$ sees no change between these subtractions in the specified preparation with $\langle V\rangle=1$. This is a statement about the source at fixed background. We have no solution of a coupled metric and state problem.
* **Metric ambiguity.** An allowed common term $-\rho_*\ g_{\mu\nu}$ on the source side of $G_{\mu\nu}+\Lambda g_{\mu\nu}=8\pi G\,T_{\mu\nu}$ enters as $\Lambda+8\pi G\rho_*$ on the left. A separate calibration is needed to distinguish those two numbers. Lightlike focusing alone cancels that term. Comparing genuinely different universes or resampling superselection sectors is an extra premise.
* **Second moments.** The [stress noise kernel](nullstress-protocol.md) is the symmetrized connected covariance. In the explicit 71P mixture the sector-subtracted stress has zero conditional vacuum mean, so its mixed covariance with the shift is zero. At fixed filter the additional covariance is $\mu_\epsilon^2\mathrm{Var}(V)D_{\mu\nu}D_{\alpha\beta}$ for unit-integral windows. It is frame dependent and divergent in the limit. A stochastic gravitational theory would have to justify its renormalized source and response before predicting a signal. A variance of regularized energy is insufficient.

## Verification

The [program](nullstress.py) builds E and B from a transverse polarization and its cross product with the propagation direction. Two directions fail isotropy with a .667 pressure error. Eighteen and 288 agree with D within $10^{-10}$. Independent random checks at 2,000 and 40,000 directions pass five standard errors. [Boost products](nullstress-boost.csv) check the factor of four at $b=\log 2$. A directed wave parallel to the selected ray has zero contraction in that direction too. The [nine-direction matrix](nullstress-rank.csv) has rank nine. Dropping the last direction leaves an additional undetected shear that appears on the held-out ray $(2,3,6)/7$.

For a unit wave from direction d the reading on the specified null vector is $(1-d\cdot n)^2\in[0,4]$. Its isotropic mean is $4/3$. Compare with the synthetic zero of the metric template. With 500 independent directions and .05 bias, a threshold of .6 gives one-sided Hoeffding bounds below $6.16\times10^{-9}$ and $2.12\times10^{-13}$, assuming bounded readings and [independent calibration](nullstress-protocol.md). The [simulation](nullstress-trials.csv), seed 71018, gives 1.255. This checks the geometry of stress. It is not a laboratory cosmology test.

**Decision.** Discard the gravitational identification of the spatial cutoff. Keep the null-vector proof as a way to isolate what the geometry can fix. A more promising question is whether the geometry of a region can calibrate **excess** energy which is already insensitive to the choice of zero.
