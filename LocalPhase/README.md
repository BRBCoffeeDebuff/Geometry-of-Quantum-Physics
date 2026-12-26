# What makes phase rotate, and what sets its energy?

Research note 07 · 26 December 2026 · Classical derivations and counterexamples

[Note 06](../IndependentSources/README.md) used a local quarter-turn to represent translations and set the action scale to one. Here we separate the two steps. Can we recover that turn and the relation between energy and frequency without a quantum postulate?

**For a vacuum light mode, classical field dynamics gives exactly the turn from [note 04](../ProjectionGeometry/README.md). Relativity tells us when observers agree on its sense. The energy is angular frequency times a continuously variable action.** A universal amount of action per elementary excitation requires more input.

| Question | Result | Input beyond spacetime geometry |
|---|---|---|
| Why a rotation? | Translating a sinusoidal spatial pattern mixes two real coefficients by a rotation. | A propagating mode, realized here by the vacuum Maxwell equations. |
| Why does a quarter-turn act like $i$? | Its square is $-I$, and it generates time translations on that mode. | A nonzero frequency and a choice of time orientation. |
| Why energy proportional to frequency? | $U=\omega\mathcal I$ at fixed classical action $\mathcal I$. | A Hamiltonian and a specified excitation amplitude. |
| Why the same proportionality for different particles? | A common free scale follows in a conditional scattering model. | One phase covector per momentum and matching of fundamental phases at interactions. |
| Why exactly one quantum of action? | Unresolved. The classical examples allow arbitrarily small transfers. | Neither periodicity nor the Lorentz metric selects a minimum action. |

No wavefunction, particle-counting rule, future boundary or value of Planck's constant is used in these calculations. We take flat spacetime with signature $(+---)$ and set $c=1$ except where shown. The translation wavevector $k^\mu=(\omega,\mathbf k)$ and the mechanical four-momentum $p^\mu=(E,\mathbf p)$ have **different units**.

## 1. Start with a spatial pattern

The vacuum Maxwell equations admit a right-moving transverse field with $\mathbf B=\hat{\mathbf z}\times\mathbf E/c$ and $(\partial_t+c\partial_z)\mathbf E=0$ [1]. Pick one spatial wavelength. For each transverse direction $j=x,y$ expand the field at any given time in real spatial coordinates,

$$
E_j(z,t)=a_j(t)\cos(kz)+b_j(t)\sin(kz),\qquad k>0.
$$

We have specified no time dependence for the coefficients. Substituting into the transport equation gives

$$
\dot a_j=-ck\,b_j,\qquad \dot b_j=ck\,a_j.
$$

Write $u=(a_x,b_x,a_y,b_y)^T$, $L=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ and $\omega=ck$. Then

$$
\dot u=\omega Ju,\qquad J=I_2\otimes L,\qquad J^2=-I_4,\qquad
u(t)=\big[I_4\cos(\omega t)+J\sin(\omega t)\big]u(0).
$$

After a quarter period, a cosine profile has moved into the sine profile. After half a period, both coefficients have changed sign. This is the algebra of multiplication by $i$ in real coordinates. The same motion can be described as translation in physical space or rotation of coefficients. The four numbers are two spatial polarizations with two quadratures each.

**What was assumed?** There must be something to translate. A free classical point mass follows a straight worldline with no periodic coordinate. A single pulse need not have a unique frequency. For a known monochromatic signal the pair $(E,-\dot E/\omega)$ at one point suffices to reconstruct its phase relative to the chosen time origin. Even for the Maxwell field this $J$ acts on a resolved mode. The instantaneous values of $\mathbf E$ and $\mathbf B$ at one event do not specify the quadrature of an arbitrary wave. For instance $\sin t$ and $\tfrac12\sin(2t)$ agree at zero through their first derivative, but advancing each by its own quarter cycle gives 1 and 1/2.

### Recovery of the earlier polarization geometry

An ideal polarization analyzer that does not depend on the choice of time origin has to commute with $J$. Among real symmetric four by four matrices the commutant has dimension four. In two by two blocks each block must commute with $L$, so is a combination of $I_2$ and $L$. Symmetry leaves two diagonal scalars and two off-diagonal parameters. A basis is $I_4$ and

$$
\Gamma_x=X\otimes I_2,\quad \Gamma_y=L\otimes L,\quad
\Gamma_z=Z\otimes I_2,
$$

where $X$ swaps the two coordinates and $Z=\mathrm{diag}(1,-1)$. Thus $\Gamma_x\Gamma_y\Gamma_z=J$. Interchanging the handedness of the polarization labels reverses this convention. A rank-two orthogonal pass projector has trace two and squares to itself, hence $P_n=(I_4+n\cdot\Gamma)/2$ with $\lVert n\rVert=1$. Anticommutation gives

$$
P_n P_m P_n=\tfrac12(1+n\cdot m)P_n.
$$

For a field passed by the first polarizer this gives the fraction of classical energy passed by the second. It makes no assertion about which individual detector fires. The calculation supplies a physical realization of the original four-coordinate model for light.

### A tempting geometric shortcut fails

In oriented Lorentzian four-dimensional spacetime the Hodge dual of a real electromagnetic two-form satisfies $\star^2=-I$ [2]. It is tempting to use this as the clock. But on the wave above, electric-magnetic duality acts as $\pm L\otimes I_2$ depending on conventions. It rotates the polarization of a linear wave from $x$ to $y$. A time delay of a quarter cycle keeps the $x$ polarization and moves cosine to sine. The two rotations agree up to sign on a circular polarization of fixed helicity, with the sign reversed for the other helicity. Geometry supplies a square root of minus one without automatically supplying the right one.

## 2. Does the phase turn along the light ray?

For an observer moving with four-velocity $v$, the rate of the plane phase $\theta=k\cdot x$ per unit observer proper time is

$$
\omega_v=k\cdot v=\gamma(\omega-\mathbf k\cdot\mathbf v).
$$

Here $\mathbf v$ is the ordinary three-velocity. The observer sees a generator $D_v=(k\cdot v)J$. Wherever the rate is nonzero, the normalized generator is

$$
D_v(-D_v^2)^{-1/2}=\mathrm{sign}(k\cdot v)J.
$$

For a future timelike or null $k\ne0$, all future timelike observers get the same $J$. Conversely, for a spacelike $k$ there are physical observers for whom the pattern freezes and others for whom it runs backwards. The example $k=(1,2,0,0)$ gives rates $+1,0,-1$ at speeds $0,0.5,0.8$ along $x$. Thus for a nonzero planar phase mode, **agreement on the sense of rotation in every inertial frame is equivalent to causal translation support up to an overall sign**. This does not force every physical system to have such a mode.

For vacuum light $\theta=\omega(t-z/c)$. At a stationary detector the rate is $\omega$. On $z=z_0+ct$ the phase is constant. Equivalently, a ray tangent is proportional to $k^\mu$ and $k^2=0$ [3]. A light ray has no rest frame or elapsed proper time. This describes the phase of a free wave, with no additional polarization transport or optical elements.

## 3. Energy, computed independently of the phase rate

For a periodic normalization volume $V$ containing whole wavelengths, integrate the classical electric and magnetic energy densities. They are equal on the traveling wave. In SI units

$$
U=\tfrac{\epsilon_0 V}{2}\lVert u\rVert^2,\qquad
\mathbf P=\tfrac{U}{c}\hat{\mathbf z}.
$$

In a transverse gauge choose a vector potential $\mathbf A$ with $\mathbf E=-\dot{\mathbf A}$ and conjugate momentum density $\boldsymbol\Pi=\epsilon_0\dot{\mathbf A}$. The canonical action around one period is

$$
\mathcal I=\frac1{2\pi}\int_0^{2\pi/\omega}dt\int_V
\boldsymbol\Pi\cdot\dot{\mathbf A}\,d^3x
=\frac{U}{\omega}.
$$

The last equality follows because the spatial integral at every time is $U$. Thus $U=\omega\mathcal I$ and $\mathbf P=\mathcal I\mathbf k$ for this traveling mode, in agreement with classical wave action [4]. The action is the sum of oriented areas in the canonical position-momentum planes divided by $2\pi$. A circle fixes the angle needed to go around once. Its area can vary continuously.

The script integrates field energy and the canonical action separately. It uses $c=\epsilon_0=1$, unit cross section and length $2\pi$, with one linear polarization.

| Angular frequency | Peak electric field | Energy divided by $\pi$ | Action divided by $\pi$ |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 1 | 2 | 4 | 4 |
| 2 | 1 | 1 | 1/2 |
| 2 | $\sqrt 2$ | 2 | 1 |

Rows 1 and 2 have identical frequency and different energy. Rows 1 and 3 have identical energy and momentum and different frequencies. Rows 1 and 4 hold action fixed, so doubling frequency doubles energy.

For the same portion of a plane wave, a change of inertial observer multiplies its energy and frequency by the same Doppler factor, as Einstein showed in 1905 [5]. The invariant ratio for that portion can still differ from the ratio for a second, brighter portion. Comparing fixed coordinate volumes in different frames would generally compare different portions of the wave.

## 4. Can interactions select one universal scale?

We tried two models. The first concerns classical fields. The second introduces an additional hypothesis about elementary carriers. They answer different questions.

### Classical waves exchange equal action continuously

Consider four modes with $k_1+k_2=k_3+k_4$ and action-angle pairs $(\mathcal I_j,\theta_j)$. Use the classical resonant Hamiltonian

$$
H=\sum_j\omega_j\mathcal I_j
+g\sqrt{\mathcal I_1\mathcal I_2\mathcal I_3\mathcal I_4}\cos\Phi,
\qquad \Phi=\theta_1+\theta_2-\theta_3-\theta_4.
$$

This is an illustrative nonlinear coupling of the kind used for four-wave mixing [6]. Free Maxwell fields in vacuum do not have this interaction. Hamilton's equations give

$$
\dot{\mathcal I}_j=s_j g\sqrt{\mathcal I_1\mathcal I_2\mathcal I_3\mathcal I_4}\sin\Phi,
\qquad s=(1,1,-1,-1).
$$

All four changes have equal magnitude even when the starting actions differ. The free energy and momentum are conserved because $\sum_j s_j k_j=0$. With the initial actions $(0.7,1.1,1.6,0.9)$, $g=0.12$ and $\Phi=-1$, the simulation gives common transfer magnitudes of 0.000106325 at $t=0.001$ and 0.042110101 at $t=0.4$ in model units. The derivative is finite and nonzero initially, so arbitrarily small positive transfers occur as the duration shrinks. Equal exchange does not imply a smallest exchange.

### A conditional universality argument for particles

Try a stronger hypothesis. For each species $s$ give a free carrier a nonzero scalar phase whose future wavevector $k_s(p)$ is a single-valued Lorentz-covariant function of its mechanical four-momentum alone on one fixed mass shell. No intensity, reference frame, extra vector or internal clock label can change this function. The equal-energy example above shows why this premise does not follow for generic classical fields.

A Lorentz transformation fixing $p$ must fix $k_s(p)$. In a massive rest frame every spatial rotation fixes $p$, leaving only the time direction. For null $p$ along $z$, rotations remove transverse components, and the null rotations fixing $p$ leave only its own direction. For example, with $u=t-z$, $v=t+z$, a null rotation takes $x$ to $x+bu$ and $v$ to $v+2bx+b^2u$, fixing $u,y$. To remain fixed for every $b$ requires $u=0$ as well as the vanishing transverse components. Thus $k_s(p)$ is parallel to $p$. Since boosts and rotations act transitively on each positive-energy mass shell, the multiplier is constant on that shell [7].

$$
k_s(p)=a_s p,\qquad E=\chi_s\omega,\qquad
\mathbf p=\chi_s\mathbf k,\qquad \chi_s=1/a_s>0.
$$

Now consider elastic scattering of species $s,t$. Suppose it conserves mechanical four-momentum and also matches **one fundamental phase per incoming and outgoing carrier**. The latter is a separate physical input. For changes in momentum these two requirements read

$$
\Delta p_s+\Delta p_t=0,\qquad
a_s\Delta p_s+a_t\Delta p_t=0.
$$

Subtracting gives $(a_s-a_t)\Delta p_s=0$. A single nonzero momentum exchange forces the same conversion factor on those two species. A connected network of such possible exchanges forces one common factor. This requires no common creation event. It also leaves the magnitude completely free.

The code builds elastic scattering events for four hypothetical species of masses $0,1,2,3$. It enforces the mass shells and mechanical conservation in a boosted frame, then solves the linear phase constraints. Two initially separate pairs are joined in different ways.

| Connecting interaction | Independent scales left | One allowed set of $\chi_s$ |
|---|---:|---|
| Absent | 2 | $(1,1,2,2)$ |
| Zero momentum transfer | 2 | $(1,1,2,2)$ |
| Nonzero transfer, fundamental phases | 1 | $(1,1,1,1)$ |
| Nonzero transfer, double phase on the second side | 1 | $(1,1,2,2)$ |

The harmonic control imposes $a_s=2a_t$ and permits $\chi_t=2\chi_s$. Applying incompatible fundamental and harmonic rules to the same link leaves no positive solution. All surviving scales can be multiplied by any common positive number. Classical phase matching of *waves* alone cannot justify the one-carrier rule. Even a phase angle with period $2\pi$ allows a continuum of radii and actions. Multiplying an entire classical action functional by a positive constant also leaves its stationary trajectories unchanged while scaling its canonical momenta and energies. This model neither obtains a discrete spectrum of action nor computes $\hbar$.

## 5. Consequences for the earlier derivation

The earlier notes need a careful distinction between a translation frequency and a mechanical energy. In [note 06](../IndependentSources/README.md) the symbol $p$ served both purposes in units with $\hbar=1$. Without a prior universal action scale, the generator should use $k$ and the spectral test concerns $(k_A\pm k_B)^2$. Interpreting that quantity as physical invariant mass squared up to a single conversion factor requires further justification.

- For two vacuum beams with positive action factors $\mathcal I_A,\mathcal I_B$, the sign test survives. Each vector is null, so $(p_A\pm p_B)^2=\pm2\mathcal I_A\mathcal I_B\,k_A\cdot k_B$.
- For massive modes the distinction can change the answer. Take $k_A=(1,0,0,0)$ and $k_B=(1.25,0.75,0,0)$. The difference has square $-0.5$. With $p_A=3k_A$ and $p_B=k_B$ the mechanical difference has square $+2.5$ in the chosen units.
- The shared phase rule derived under the wave-spectrum and preparation assumptions remains conditional. Agreement among all observers on the sense of a **joint** phase would imply causal wave support, but extending that requirement from individual modes to composites is another assumption.

The open issue is now specific. A geometric theory would need a physical reason that a freely propagating elementary excitation carries one fixed action, even though wave amplitude and classical action are continuous. Choosing a normalized vector or measuring action in units of $\hbar$ cannot establish this.

### Reproduce

Run `python3 LocalPhase/check.py` with NumPy from the repository root. The [code](check.py) reconstructs the generator from spatial data, compares it with the earlier matrices, integrates classical energy and action, tests 1,000 boosts, integrates a resonant four-mode interaction and checks the collision constraints. [Expected output](results.txt). All results are synthetic. These are classical calculations and conditional deductions, with no claim of priority.

### Reading

1. [R. Fitzpatrick, *Electromagnetism and Optics*](https://farside.ph.utexas.edu/teaching/302l/316.pdf), chapter 11, especially §11.2. Real electromagnetic plane waves.
2. [A. Corichi, *Introduction to the Fock Quantization of the Maxwell Field*](https://arxiv.org/abs/physics/9804018), §IV.D, especially equations 4.15 and 4.20. Comparison of time flow and electromagnetic duality on classical solution space. We use no quantization prescription.
3. [S. R. Dolan, *Geometrical optics for scalar, electromagnetic and gravitational waves in curved spacetime*](https://arxiv.org/abs/1806.08617). Rays and constant-phase surfaces.
4. [I. Y. Dodin and N. J. Fisch, Physical Review A **86**, 053834](https://doi.org/10.1103/PhysRevA.86.053834), equations 22 and 32–33. The classical action law and the additional definition of photon density.
5. [A. Einstein, *On the Electrodynamics of Moving Bodies*](https://sites.pitt.edu/~jdnorton/teaching/Einstein_graduate/pdfs/Einstein_STR_1905_English_reset.pdf), §§7–8. Transformation of frequency and the energy of a portion of a plane wave.
6. [*Geometric interpretation of four-wave mixing*](https://doi.org/10.1103/PhysRevA.88.043805). Background on Hamiltonian mixing and action conservation. Our example uses a simplified coupling.
7. [F. Logiurato, *Relativistic Derivations of de Broglie and Planck-Einstein Equations*](https://arxiv.org/abs/1208.0119), especially the discussion around equations 37–39. Related conditional argument for proportionality and the issue of mass independence.
