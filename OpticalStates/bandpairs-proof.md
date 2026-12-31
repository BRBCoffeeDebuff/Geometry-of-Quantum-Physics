# 42T · Exact band cost and connected fourth moments

[Explanation](bandpairs.md) · [References](bandpairs-protocol.md) · [Tests](bandpairs-check.md)

## 1. The least stationary power

Work in one dispersionless directed channel with positive ordinary frequencies $f$ (Hz), Planck constant $h_{\rm P}=2\pi\hbar$, one mode per Hz per second and vacuum subtraction. Take the paired law with variance $A$ plus one independent vacuum as in [42S](noisefloor-proof.md). All real linear tests supported in the frequency band $B$ and its reflection must have the specified law. Assume the conventional positive free Hamiltonian and an ideal contact. Neither the action calibration nor the physical meaning of the channel follows from the paired law.

For any normalized mode in $B$, its quadratures $Q,P$ have vacuum variances one and $[Q,P]=2i$. Both second moments are now two. Thus $\langle N\rangle=(\langle Q^2+P^2\rangle-2)/4=1/2$. Equivalently, all normalized wave packets have this occupation, so polarization fixes the number covariance operator on the band to half the identity. Here this operator means the one-particle density with entries $\langle b_i^\dagger b_j\rangle$. Mean energy elsewhere cannot be negative. The usual channel formula gives
$$
 P_{\min}=\frac{h_{\rm P}}2\int_B f\,df
 =\frac{h_{\rm P}}4(f_{\rm high}^2-f_{\rm low}^2)
$$
for an interval. In a periodic channel of period $D$ replace the integral by $D^{-1}\sum_{n/D\in B}$, counting only positive $n$. In a stationary stream, define the flux by mean mode energy per length of observation in time units. In the one-particle frequency normalization $L^2(df)$, the projected time gate of length $D$ has diagonal $D$, since its kernel integrates $e^{2\pi i(f-f')t}$ over that gate. Tracing the band density between the two energy square roots against this gate gives exactly $D P_{\min}$. This uses energy integrated in a stationary state. It makes no lower-bound claim about instantaneous locally subtracted flux in an arbitrary time-dependent state.

Attain the lower bound by projecting the classical linear process $Y_a$ onto the band and displacing vacuum by the resulting real wave. Explicitly use the characteristic function
$$
 \exp[-A(h)/2]\,\mathbb E\exp[iY_a(\Pi_B h)]
$$
with $\Pi_B$ the real frequency projection. This exists by the positive matrix product rule. The projection is continuous in the $A$ seminorm and the classical variables extend by mean square. It commutes with time translation, all tests in the band have their target law, and the rest stay in vacuum. For a finite set of modes it is an ordinary mixture of coherent states. For an infinite stream it is specified on the field algebra, with finite flux and generally infinite total energy. An unlimited duration with fixed nonzero band occupation is incompatible with a finite total pulse budget. The periodic circle experiment below implements its own exact finite-dimensional marginal, without identifying a hard finite time cut on the line with a periodic boundary condition.

With vacuum loss and known transmission $\eta(f)$ the transmitted power has an extra factor $\eta$ under the integral. This is power arriving from a fixed source. If the target is instead at the output one needs occupation $1/(2\eta(f))$ at the input, attainable by inverse scaling of the classical displacement where this has finite energy. A missing band cannot be recovered in that way. A thermal Gaussian *per mode* with occupation $1/2$ also attains the power from second moments alone, without matching the higher moments. It need not be a single-temperature source.

## 2. Exact fourth cumulants

Set $\theta=2\pi t/D$ and $u_{n,\alpha}(\theta)=\cos(n\theta+\alpha)/\sqrt{\pi n}$. The circle norm is $A(u)=2\pi\sum_k |k||u_k|^2$ with Fourier series coefficients $u_k$. It gives unit cost to $u_{n,\alpha}$. The sine and cosine quadratures have symplectic pairing of magnitude one. Specify the [42P process](chords-proof.md) on the circle, equivalently transform the line by a Cayley map. On the ordered two-angle square the intensity for one unordered pair, including the half for double counting, is
$$
 \frac{d\theta\,d\phi}{8\pi a^2\sin^2((\theta-\phi)/2)} .
$$
Each signed jump has magnitude $a$ times the difference of test values. Opposite signs are equiprobable. Independent added vacuum has zero fourth cumulants. Put $X_n=j(u_{n,\alpha})$ and include vacuum loss with power transmission $\eta_n$.

For $n\ne m$ there is zero second cross moment so the covariance of the squares equals the fourth cumulant. Integrate the product of squared increments against the intensity with factor $a^4\eta_n\eta_m$. At fixed lag $u=\theta-\phi$, averaging over the midpoint gives
$$
 \overline{(\Delta u_{n,\alpha})^2(\Delta u_{m,\beta})^2}
 =\frac4{\pi^2nm}\sin^2(nu/2)\sin^2(mu/2)
$$
because distinct harmonics are orthogonal. Also
$$
 \int_0^{2\pi}\frac{\sin^2(nu/2)\sin^2(mu/2)}{\sin^2(u/2)}\,du
 =\pi\min(n,m).
$$
For $n\le m$ expand the first sine ratio squared as $|\sum_{j=0}^{n-1}e^{iju}|^2$. Only its constant term survives multiplication by $(1-\cos mu)/2$. The result is
$$
 \boxed{\displaystyle {\rm Cov}(X_n^2,X_m^2)=\frac{a^2\eta_n\eta_m}{\pi\max(n,m)}.}
$$
This is independent of the two receiver phases. For $n=m$ multiply the **connected fourth cumulant** by $1+\cos(2\alpha-2\beta)/2$ and add the usual two cross contractions if computing the covariance of commuting squares. Mixed quadratures of the same mode here mean Weyl-symmetrized moments or the classical displacement moments. Measuring both exactly on one copy is unavailable.

## 3. Counts and failure controls

For distinct modes use $N=(Q^2+P^2-2)/4$ on each frequency. Summing the four cross terms yields
$$
 {\rm Cov}(N_n,N_m)=\frac{a^2\eta_n\eta_m}{4\pi\max(n,m)} .
$$
Conditional on classical displacements the photon numbers are independent Poisson variables. Their intensities are $(q_n^2+p_n^2)/4$ in terms of the two classical shifts. This gives the same cross result. On the diagonal the variance is $\nu_n(1+\nu_n)+a^2\eta_n^2/(4\pi n)$ with $\nu_n=\eta_n/2$. The extra $\nu_n$ comes from Poisson detection and $\nu_n^2$ from the two Gaussian contractions among classical shifts. No conservation law requires these fluctuations to be equal to the mean. The conditional coherent preparation assumes a drive that supplies the energy.

Independent redraws per frequency preserve every single-mode law while removing all cross covariances. For $a\downarrow0$ the paired component becomes Gaussian. For $D\to\infty$ at fixed distinct positive frequencies the cross term falls as $1/D$. For any fixed finite set of such harmonics, the maximum jump in a normalized linear combination is $O(D^{-1/2})$. Its second moment stays fixed. The integrated fourth-power remainder of the cosine expansion is therefore $O(D^{-1})$, proving convergence to the independent Gaussian marginals for fixed linear combinations. This conclusion does not apply to broadband observations involving a growing number of frequencies.
