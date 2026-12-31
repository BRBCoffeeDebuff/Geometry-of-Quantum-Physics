# 34H · From a spectral residual to the released energy law

[Physical reading](counts.md) · [Prior work](counts-protocol.md) · [Code](counts.py)

## 1. Data at a single bias

Use the [one-frequency operator assumptions of 34G](dark-proof.md), including a normalized simple ground $\psi$ of $H(z)=N-zB-\bar z B^\dagger$ with $\langle\Omega,\psi\rangle\ne0$. Put $r=|z|>0$. Neither the exact equilibrium curve nor the commutator of the links is specified. Define
$$
b=\langle B^\dagger\rangle,\quad
\xi=(B^\dagger-b)\psi,\quad D=\|\xi\|^2,\quad
\tau=\operatorname{Re}(\bar z b),\quad \mu=\langle N\rangle,\quad
\delta=\mu-\tau .
$$
Here $\tau$ is a force response, unrelated to any detection time. The ground energy is $e=\mu-2\tau$. Scaling $z$ by $e^s$ gives slope $-2\tau$ at $s=0$ by the affine variational argument when differentiable. $D$ is the integrated lowering strength, including any low-frequency lines. Let $P$ be the probability law for measuring $N$ immediately after switching off the force. The prediction uses the quantum spectral probability rule.

**Integer support follows.** The free rotation $e^{-2\pi iN}$ commutes with $H(z)$ by the exact shift covariance. It therefore multiplies its simple ground by a phase. Vacuum overlap makes the phase one. The spectral theorem places $\psi$ on the nonnegative integers even if the whole spectrum is not on a ladder. This step cannot be inferred from approximate periodicity in total variation. Arbitrarily small shifts of ideal spectral lines may move them to disjoint supports.

For any nominal Poisson parameter $L>0$ chosen independently,
$$
\boxed{\quad
d_{\mathrm{TV}}(P,\mathrm{Pois}(L))
\le \min\{1,\,2r\sqrt D+|\mu-\tau|+|\tau-L|\}.
\quad} \tag{1}
$$
Total variation is the maximum difference on any set of bins, equivalently half the sum of absolute discrepancies. If $\mu<1$, a version avoiding the slope is
$$
d_{\mathrm{TV}}\le
\min\left\{1,\,2r\sqrt D\left(1+\sqrt{\frac{\mu}{1-\mu}}\right)+|\mu-L|\right\}.
\tag{2}
$$

## 2. The physical recurrence

Use inner products linear in the second argument. Write $\psi_n=E_N(\{n\})\psi$, $p_n=\|\psi_n\|^2$, $\xi_n=E_N(\{n\})\xi$, and $c_n=\operatorname{Re}(\bar z\langle\psi_n,\xi_n\rangle)$. Sum of the $c_n$ is zero by orthogonality. Cauchy–Schwarz gives $\sum |c_n|\le r\sqrt D$. Set negative indices to zero.

Project
$$
(N-zB)\psi=(e+\bar z b)\psi+\bar z\xi
$$
onto level $n$, pair with $\psi_n$, and take the real part. The term with $B$ can be moved to the first slot, where $B^\dagger\psi_n=b\psi_{n-1}+\xi_{n-1}$. Consequently
$$
(n-\delta)p_n=\tau p_{n-1}+c_n+c_{n-1}. \tag{3}
$$
This uses the same lowering operator in both the drive and the spectroscopic residual. The sign of both errors is positive. For bounded real $f$ and $X\sim P$,
$$
\mathbb E[L f(X+1)-Xf(X)]
=(L-\tau)\mathbb E f(X+1)-\delta\mathbb E f(X)
-\sum c_n\{f(n)+f(n+1)\}. \tag{4}
$$
No division by a possibly empty bin occurs.

For (2), (3) at zero yields $|\delta|p_0=|c_0|$. Since $\xi\perp\psi$, the relevant projection of $\psi_0$ has norm $\sqrt{p_0(1-p_0)}$ after subtracting its component along $\psi$. Hence
$$
|\delta|\le r\sqrt D\sqrt{(1-p_0)/p_0}
\le r\sqrt D\sqrt{\mu/(1-\mu)}
$$
using $1-p_0\le\mu$. Now $|\tau-L|\le|\delta|+|\mu-L|$.

## 3. The established probability step

For completeness, the [Poisson Stein equation](counts-protocol.md) for any event indicator $h$ has a solution
$$
L f(n+1)-n f(n)=h(n)-\mathbb E h(Z),\qquad Z\sim\mathrm{Pois}(L),\qquad \|f\|_\infty\le1.
$$
Consider a process with immigration rate $L$ and death rate one per particle. At time $t$ starting from $n$, its number is the sum of an independent $\mathrm{Bin}(n,e^{-t})$ and $\mathrm{Pois}(L(1-e^{-t}))$. Write $P_t h(n)$ for its expected indicator. Define
$$
G(n)=-\int_0^\infty [P_t h(n)-\mathbb Eh(Z)]\,dt .
$$
Couple to a stationary Poisson start using the same immigrants. Initial survivors give an integrable bound $(n+L)e^{-t}$. The backward equation, obtained by conditioning on the first infinitesimal time interval, yields $L(G(n+1)-G(n))+n(G(n-1)-G(n))=h(n)-\mathbb Eh(Z)$. For $n\ge1$ take $f(n)=G(n)-G(n-1)$ and set $f(0)=0$. An extra initial particle survives with probability $e^{-t}$, so $|f(n)|\le\int_0^\infty e^{-t}\,dt=1$. Apply (4) and maximize over events to obtain (1). This simple factor sacrifices sharpness to make all constants explicit.

At $r=0.5,L=.25,D\le10^{-4}$ and $|\mu-L|,|\tau-L|\le.001$ the three terms in (1) are at most .01, .002 and .001. Equation (2) alone gives less than .01680 when $\mu\le.251$ and $|\mu-L|\le.001$. Neither bound assumes a spectral gap of known size. No claim about a pure vector close to a particular coherent state is implied by histogram control alone.

## 4. How extrapolation fails

Let the free operator have two chains $a_j$ at $j$, $b_j$ at $j+1$, $j\ge0$. The raising links within the chains have weights $\sqrt{j+1}$ and $\sqrt{3(j+1)}$. Add the link $\epsilon |b_0\rangle\langle a_0|$ to $B$ for $\epsilon>0$. This preserves the one-frequency rotation rule. Each level has finite multiplicity and the links satisfy the relative bounds. For positive real force all off-diagonal couplings are negative on a connected graph. A minimizing vector may be replaced by its component magnitudes without increasing energy. A zero coordinate in a nonnegative minimizer forces all its neighbors to vanish by the eigenvalue equation, impossible by connectivity. Thus every ground vector has nonzero vacuum component. Two independent minimizers would yield a linear combination vanishing there, so the ground is simple. Rotation gives other phases.

At $\epsilon=0$ the two ground energies are $-r^2$ and $1-3r^2$. They cross at $1/\sqrt2$. At each fixed radius strictly away from the crossing the limiting lowest vector is simple and isolated. The interchain perturbation is bounded and vanishes in norm. The ground projector converges by the resolvent identity around the isolated eigenvalue. Convergence also holds in the graph norm of $N$, by the same identity using the fixed resolvent into $\operatorname{Dom}N$ and relative bound zero. Hence the response, mean and lowering residual converge. The resulting laws converge in variation by norm convergence of the states.

At 0.5 the limit is the ordinary oscillator, so $D$ and both response errors vanish. At 1 it is $1+\mathrm{Pois}(3)$, with zero limiting lowering strength but $\mu=4$ and $\tau=3$. For $n\ge1$ the shifted probability divided by that of $\mathrm{Pois}(1)$ is $n3^{n-1}e^{-2}$. It increases through unity between bins 2 and 3. The ordinary law has greater mass in bins 0, 1 and 2. Thus the full discrepancy is
$$
\frac{5}{2e}-4e^{-3}=0.7205503\ldots .
$$
A comparison using just the first two bins underestimates it. The [weak-link table](counts-cross.csv) and [scan](counts-scan.csv) show this obstruction at finite positive couplings. A separate scale control doubles the squared ordinary links. It has $D=0$ and a Poisson law with **twice** the nominal parameter, so darkness alone cannot supply an absolute force calibration.

## 5. Verification and prospective errors

[Solver](counts.py) builds and diagonalizes source matrices. It computes $D$ both by projecting the lowering vector and by summing excited strengths. The [bins](counts-bins.csv) test (3) and the maximizing event $A=\{n:p_n>\pi_n\}$ for nominal probabilities $\pi_n$. At numerical cutoff $k$ the exact Poisson tail beyond the largest observed level is retained. The Stein recurrence is solved backward from $f(k+1)=\pi(A)\Pr(Z>k)/(L\pi_k)$ when $k$ is the last free bin. The tail is required for this initialization too. Agreement of the resulting witness (4) with the direct total variation and of (3) with every bin is checked to $10^{-8}$. The [refinement](counts-cutoff.csv) compares to explicit coefficients for both [34F sources](ladder-proof.md). The coefficient error column is zero by convention for controls without that reference. [Final rows](counts-data.csv) include a phase 0.731 radians, a weak third link and the wrong scale. No sampling was used.

[Error design](counts-test.csv) allocates .0025 to each of four independent data collections. Use independent centered sub-Gaussian errors within each, with scales .001 for an integrated scan, .01 for each **estimate** of the mean or response and .5 for the vacancy indicator. The first three scales require independent validation. A binned or truncated mean needs a tail bound. Use bias allowances .00002, .0002, .0002 and .002 respectively, including errors of force and timing calibration propagated into the quantities. At target half-width $h$, bias allowance $a$ and scale $\sigma$, require $\lceil2\sigma^2\log(k/.0025)/(h-a)^2\rceil$ observations with $k=2$ for the two central calibrations and 1 for the two upper limits. Union bounding controls the one planned low-vacuum rejection in [the instrument design](counts.md). An unverified spectral tail or a broken calibration precludes rejection. Other simulated settings do not supply additional physical tests.
