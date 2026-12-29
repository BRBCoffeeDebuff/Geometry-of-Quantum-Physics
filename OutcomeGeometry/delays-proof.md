# 35B · A temporal alias and the information in the full curve

[Start with the two clocks](delays.md) · [Sources](delays-protocol.md) · [Reader construction](silence-proof.md)

## Two ways to turn

Use a periodic wave with positive harmonics $k\Omega$ for $k=(1,2,4,5)$. The time coordinate $s$ is in units $1/\Omega$. Write

$$
 p^+=(1,0,2,0)/3,\quad p^-=(0,2,0,1)/3,\quad
 p=\tfrac12[(1+\eta)p^++(1-\eta)p^-],\qquad |\eta|\le1 .
$$

Both extreme spectra have $\sum p_k=1$, $\sum k p_k=3$, $\sum k^2p_k=11$. The wave amplitudes $z_k(s)=\sqrt{A p_k}\exp(-iks)$ have action $A$ in dimensionless units. In a coherent state the independent Poisson occupations have means $A p_k$. The energy moments above vacuum are $\langle H\rangle=3A\hbar\Omega$ and $\operatorname{Var}(H)=11 A(\hbar\Omega)^2$. Equivalently differentiate the characteristic function $\exp[\sum_k A p_k(e^{-iks}-1)]$. We matched these two moments, not the entire histogram. The spectral weights are action weights.

On a periodic boundary use the signed primitive

$$
 F_s(\theta)=\sum_k\sqrt{2A p_k/k}\,\cos(k(\theta-s)).
$$

Extend each term by $e^{-ku}$ into depth $u\ge0$. This is harmonic. Any zero-boundary perturbation adds its nonnegative Dirichlet energy by orthogonality, first for compact support and then by energy completion. Fourier orthogonality gives

$$
 \int_0^\infty\int_0^{2\pi}\!|\nabla(F_s-F_t)|^2
 \frac{d\theta}{2\pi}\,du=\|z(s)-z(t)\|^2 .
$$

Here $F$ in the integral denotes its extension. A second, signed boundary integral $\int_0^{2\pi}(\partial_\theta F_s)F_t\,d\theta/(2\pi)=\operatorname{Im}\langle z(s),z(t)\rangle$ changes sign when the order is reversed. It supplies exactly the missing phase. No smoothing coordinate is observed as a spacetime dimension.

Label the empty state by 0 and the waves at $0,4\pi/3,2\pi/3$ by 1, 2, 3. For any cyclic edge $j\to k$, the positive residue class advances by $2\pi/3$ modulo a turn. The negative class retreats by that amount. Thus

$$
 \langle z_j,z_k\rangle=A(-1+i\sqrt3\eta)/2,\qquad
 G_{jk}=e^{-3A/2}\exp(i\sqrt3 A\eta/2),\qquad G_{0j}=e^{-A/2}.
$$

The six costs are three copies of $A$ and three of $3A$ for every $\eta$. The phase of $G_{0j}G_{jk}G_{k0}$ is independent of how the individual pointer vectors are phased. The measured quadrature uses a controlled gauge with positive spokes, which needs independent calibration. Applying the quarter-turn analyzer gives

$$
 P_+=\tfrac12[1+e^{-3A/2}\sin(\sqrt3 A\eta/2)] .
$$

A conventional classical control assigns Gaussian path phases with covariance the real Gram matrix of the wave amplitudes. It gives the same overlap magnitudes by the Gaussian characteristic function, but has real positive correlations and $P_+=1/2$. This specifies one classical model only. A programmable classical source with a known choice of input pair can emulate the averages by changing its phase settings. With the full complex Gram matrix standard quantum theory gives exactly the displayed probability.

For $a=e^{-A/2}$ and $x+iy=G_{12}$ we have $|y|\le\sqrt3(a-x)$ by the same elementary estimate as [35A](silence-proof.md). Therefore its exact formula applies to every $\eta$. At $A=.25$ changing $\eta$ from 1 to 0 changes $c_*$ from 1.03971647 to .98864894. The first cannot be implemented by a reader with the required silent recovery. The second has a physical reader with common success .01135106. Opposite signs of $\eta$ reverse the analyzer difference and give the same recovery condition.

## A rescue with more data

For this one-parameter family the real part of the wave autocorrelation at a quarter period is $2A\eta/3$. Thus $D^2(\pi/2)=2A(1-2\eta/3)$ identifies $\eta$ exactly. At a sixth of a period both extreme spectra instead give the same cosine average $-1/6$. More samples need to be informative.

More generally let a single translated wave have finite positive-frequency action measure $\mu$ and mass $A$. The squared distance to its translate by $s$ is

$$
 D^2(s)=2A-2\int_{(0,\infty)}\cos(\omega s)\,d\mu(\omega).
$$

Given $A$ and **all** delays, this determines the Fourier transform of the symmetrized finite measure. Uniqueness follows for example by integrating against the Fourier transforms of smooth compactly supported test functions and applying inversion. The positive half then gives $\mu$ after doubling. It fixes the sine integral too, and hence every coherent overlap among translates of the same signal. A zero-frequency atom, if allowed, can be counted from $A$ and makes no sine contribution. This argument needs the one-sided clock and the coherent kernel. A frequency $\omega$ alone and equal masses at $\pm\omega$ have identical cosine data for all shifts but different sine data. This is a mathematical counterexample with a signed frequency spectrum, outside the positive-energy premise.

For a known highest integer harmonic $K$, more than $2K$ evenly spaced samples over a full period suffice by discrete Fourier orthogonality. With no known cutoff this finite assertion has no justification. The full curve identifies the action spectrum of one time orbit. Arbitrary relative phases between unrelated waves remain undetermined.

## Verification

[Solver](delays.py) · [Plot source](delays_plot.py) · [Tones](delays-tones.csv) · [Outcomes](delays-data.csv) · [Delay curves](delays-curve.csv)

* [Independent real-space calculation](delays-grid.csv) solves a square lattice on a periodic half-cylinder. With spacing $h=2\pi/n$ the angular negative Laplacian has eigenvalues $\ell=4\sin^2(kh/2)/h^2$. Each interior difference equation has decaying root $r=\exp[-2\operatorname{arsinh}(h\sqrt\ell/2)]$. At zero frequency use the constant mode. The normal flux with half weight for boundary tangential energy is $(1-r)/h+h\ell/2$. Multiply by the real boundary functions and average. Centered differences give the oriented integral. At 12,288 sites the largest raw error in the complex wave Gram entries is $1.09\times10^{-7}$ or less. Canceling the leading quadratic discretization error using successive grids gives errors below $3.1\times10^{-13}$.
* [Number calculation](delays-number.csv) evolves each tone's complex amplitudes with its own time factor, recursively builds number amplitudes, and multiplies the four finite inner products. At 24 levels per tone the errors are below $10^{-12}$. [Frequency reconstruction](delays-invert.csv) uses only the sampled distances and the empty-state action. Eleven equally spaced samples work here, even though the original three miss the difference.
* The calculations are deterministic. For the [one primary difference](delays-test.csv), directional error is bounded by $\exp[-n(\Delta/2-.002)^2]$ for $n$ trials per spectrum with independent bounded scores. The trial design tests the two specified laws. Neither a proper time-of-flight model nor a selection event is derived.
