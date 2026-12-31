# 41F · How often can an exactly pair-free source succeed?

29 December 2026 UTC · [Source 366292f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/366292fbcbadf836495b65f591ffa7e5fd53e4e1) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Retain [41E's assumptions](several-proof.md) but allow blanks. Demand no two quanta anywhere in the accepted bank in one trial. Test the conjectured sharp upper rate $r/(r+1)$ for $r$ active modes, with the number of unobserved channels unrestricted and finite. Check whether the coherent mean, possibly nonzero, gives a stricter bound. A separate stability problem is needed before replacing exact pair suppression by a measured upper confidence limit.

* For the particular shifted levels in [41E](several-check.md) the mean is a variance. [Lim and McCann, Theorem 1.10, pp. 6–7 of the manuscript](https://arxiv.org/pdf/2001.11851#page=6), published in Mathematics of Operations Research, already give $r/(r+1)$ for real random vectors of diameter $\sqrt2$ in dimension $r$, sharp for regular simplex vertices. This covers any real orthogonal projection of the vacancy example. It does not place a general time-dependent quantum preparation in such a simplex. A complex projection can double the real dimension. A proof using only that theorem would require a new reduction.
* [Curto, Hwang and Lee, rank-one Hankel discussion p. 42](https://arxiv.org/pdf/1201.5976#page=42) and [later block Toeplitz work, Theorem 2](https://arxiv.org/pdf/2308.01373#page=6) concern the shift and normality properties of symbols and compressions. The [Schur decomposition formula for Henrici's departure from normality](https://nhigham.com/2020/11/24/what-is-a-nonnormal-matrix/) gives the difference of the squared Frobenius norm and sum of squared eigenvalue moduli. Use these as established mathematics. Our quantity is a joint density-mode occupation observable.
* Follow the contact calculations in [41E](several-protocol.md) to [a contact coupled to a resonator, p. 8](https://arxiv.org/pdf/1604.03830#page=8) on photon transition rates and pairs. Compare [quadrature squeezing by a two-level system, Fig. 3 discussion on p. 4](https://arxiv.org/pdf/1506.06827#page=4) for the distinction between vacuum coherence and a mixture. The receiver, source and dynamics differ. Neither a small Fano factor nor a declared upper bound on a coincidence sample is exact pair exclusion.
* Public papers, preprints and abstracts were accessible. Searches included sharp variance, normality of Toeplitz symbols, matrix norm identities, contact radiation, Pauli blocking, single-mode coherence and follow-up publications. No precedence claim.

## Frozen comparisons

1. Try to prove or break the sharp bound for the full class, including a nonzero mean. Use the smallest coherent control, a partial occupied-empty rotation of probability $p$ at a balanced analyzer, with $p=0,1/4,1/2,3/4,1$. Compare the mean field, first number and second factorial moment. Test unequal mixing and phase. Compare against a coherent superposition of vacuum and one quantum prepared without time locality.
2. Compress an unequal vacancy distribution to fewer measured modes, including complex orthonormal combinations. Compare first and second moments by signed occupation and by one-body methods. Include ranks one through four, at least one held-out larger system, exact maximizers, nonuniform and disconnected distributions and a broken pair condition. Use absolute $10^{-10}$ tolerance. Test harmonic truncation or clock sampling independently. Compare a mode measurement with and without a known phase reference.
3. Primary design for two accepted modes. Test a rate at or below $2/3$ against .95 using unconditional singles, independent bias at most .02 per rate, midpoint cut, one-sided error and miss at most .01. This cut is conditional on an independently certified preparation or an exact structural guarantee. Preserve a weak-violation example to decide whether an experimental version needs a robustness theorem. Other cases are diagnostic.

## Queries

~~~text
1 perfect antibunching sharp maximum photon flux efficiency quantum point contact many channels single photon shot noise electromagnetic field emission Fano one electron-hole pair
2 bosonization quantum Hall edge conversion probabilities electron hole excitations emitted photons exact number single boson density fluctuations antibunching bounds
3 extremal rank one Hankel symbol nonpositive Fourier modes norm Toeplitz compression normal matrix function off diagonal Hilbert Schmidt singular values traceless
4 variance simplex probabilities maximum Gini impurity covariance eigenvalue bound rank trace diagonal pure state majorization frame potential tight frame
5 quantum shot noise single photon maximum efficiency deterministic emission two level Pauli blocking microwave photons tunnel junction driven quantum point contact time varying voltage
6 Hardy Space unitary perturbation commutator norm Hankel operators vector valued analytic subspace Beurling Lax finite rank matrix Laurent normal Toeplitz
7 rank r top eigenvalues sum covariance categorical distribution diag(p)-pp' sharp bound Ky Fan r/(r+1) softmax Jacobian
7 singular values softmax Jacobian Sharp bound sum eigenvalues probability simplex Ky Fan maximum
8 Jung's theorem sharp radius simplex diameter Hilbert space variance bound covariance rank trace Euclidean simplex equality extremizers probability measure
9 sharp inequality fractional Sobolev H1/2 maps Fourier energy measure variance circle Poisson average Hardy Dirichlet integral boundary point distortion
10 analytic matrix eigenvalues constant term mean Frobenius norm Schur departure from normality Henrici identity matrix Hardy analytic boundary
10 density matrix purity single photon bound occupation rank efficiency emission probability independent modes multiple forbidden odds ratio trace
11 "Geometrical bounds for the variance" simplex McCann Lim theorem variance maximizing regular simplex later results
12 single photon vacuum coherence probability bounds brightness efficiency single rail superposition squeezing maximum nonzero amplitude resonance fluorescence quantum dots
12 photon number coherence vacuum single photon generation distinguish vacuum coherence emission of quantum point contact
13 coherence vacuum and single photon phase coherent superposition single photon purity bound on intensity fluorescence occupation two-level photon blockade antibunching coherent component
14 non-normality Schur deviation Henrici Higham Frobenius norm departure normality sum squared eigenvalues formula
~~~
