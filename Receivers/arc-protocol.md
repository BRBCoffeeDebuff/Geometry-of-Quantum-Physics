# 32R · Before optimizing time on a circle

28 December 2026 UTC · Source [0b321e7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0b321e7cd1491ca57582191ea768d0460719e22f). Retain [32Q](orbital-proof.md) and optimize over every normalized extra electron above the original sea. No vacancies, no heralding and no imposed pulse shape. Test the best probability per launch of exactly one density quantum and a timestamp in a given fraction $a$ of one period. Require faithful number selection and time-translation covariance on the single-quantum sector. Keep efficiencies and mistaken classification separate.

## Closest results and scope

* Schneider et al., [Eq. (3)](https://arxiv.org/pdf/0806.0027), supply the $1/\sqrt m$ single amplitude. The resulting waveform has analytic Dirichlet norm at most one. Arcozzi, Rochberg, Sawyer and Wick, [NYJM 17a (2011)](https://nyjm.albany.edu/j/2011/17a-4.html), [§2.3 just before (8), and the capacity discussion after (10)](https://arxiv.org/pdf/1008.5342), give the logarithmic kernel, equivalent norms and Stegenga's measure criterion. We use zero constant term, derivative norm and normalized angular measure. A general bounded-embedding criterion is not an exact short-arc eigenvalue expansion.
* Grebenkov, [SIAM publication](https://doi.org/10.1137/24M1689697), [Eqs. (3.14)–(3.18)](https://arxiv.org/pdf/2409.00213), obtains a real logarithmic integral operator for a small Steklov boundary target, removing the constant mode on the patch. Compare [Grebenkov and Ward, §5](https://arxiv.org/pdf/2509.26367) and [2026 boundary partition preprint](https://arxiv.org/abs/2612.11040). Here there are positive frequencies only. The patch average can be nonzero. Keeping or losing the imaginary part is a physical change.
* Busch, Lahti, Pellonpää and Ylinen, [Eqs. (1)–(4)](https://arxiv.org/pdf/quant-ph/0105036), parameterize covariant phase measurements by Gram matrices and give canonical and trivial examples. The harmonics here index a one-excitation energy ladder. Their phase kinematics carry over by relabeling. Check optimization over readouts as well as the canonical one.
* Searched concentration theory, weighted time windows, phase measurements, log kernels and small mixed boundary targets. Ordinary Fourier concentration imposes a bandwidth instead of this source penalty. The operator ingredients are prior work. I did not locate the exact short-window coefficients for the joint event in the accessible results. PDF extracts, indexed papers, bibliographic pages and their references only. No inference of originality.

## Comparison

The single-output amplitude is the harmonic expansion of the orbital divided by square roots of positive indices. Compare the largest eigenvalue of the finite frequency matrix with the positive-frequency log kernel integrated directly over the time window. Bound the missing frequency tail analytically, compare increasing resolutions separately and test a replacement by the real logarithm alone. Seek a leading logarithmic enhancement over $a$ and the next two terms. Include full period, half period, $1/16$, $1/128$ and very small windows. Require the independently discretized time result to be inside the frequency enclosure to within $2\times10^{-5}$ at resolved widths, test smaller windows by convergence in scaled variables. Use Gram matrices to try to beat the canonical bound. Hold out $a=.037$. Numerical agreement is not a proof. Check whether the optimizing orbital needs infinite mean energy.

Ordinary quantum theory with the identical source and instrument yields the same optimization. Compare unrestricted directly prepared single waves with equal amplitudes on the first 16 harmonics as a changed input. Classical field intensity can be timed with the same integral, but gives no event law without specifying a counter. Use one primary $1/16$ window, independent launches with a fixed calibrated origin and a faithful joint number and time measurement. Reject the source-plus-instrument bound at an empirical fraction more than .06 above a certified upper bound, requiring total upward bias at most .02 and 2,048 launches. Use the direct 16-harmonic wave at .8 successful readout as a power check. Count every preparation. Other widths and instruments are diagnostics. Seed 3218000.

## Search ledger

~~~text
n6896  Dirichlet space restriction operator norm analytic functions small arc boundary sharp asymptotic concentration energy Carleson Stegenga log capacity
n6897  largest eigenvalue logarithmic potential operator small interval asymptotic constant logarithmic kernel imaginary step positive Fourier frequencies Steklov mixed window
n6898  weighted Steklov small arc mass eigenvalue logarithmic boundary concentrated weight constant log single patch Neumann Dirichlet narrow escape asymptotics positive half plane
n6899  Dirichlet space Carleson measures interval boundary sharp constant mean squared integrable trace circle logarithm reproducing kernel eigenvalues
n6900  positive frequency time concentration weighted Fourier modes 1/n localization logarithmic operator prolate Dirichlet relativistic photon arrival time band-limited single particle
n6901  Logarithmic kernel integral operator complex log(1-e^it) eigenvalue norm restricted short arc Hankel half derivative compact operator small aperture expansion
n6902  weighted time-frequency localization Slepian Toeplitz singular values Dirichlet analytic unit disk Carleson restriction small arc average
n6903  positive frequency Hardy space logarithmic kernel small interval concentration time spectral photon states chiral wave energy half Sobolev operator localization
n6904  analytic Dirichlet spaces arc Carleson embedding constant short interval logarithmic capacity Dirichlet reproducing kernel norm trace measures Stegenga
n6905  asymptotic eigenvalues small arc logarithm kernel operator Steklov largest eigenvalue interval measure positive frequencies
n6906  logarithmic kernel weakly singular Fredholm operator small interval largest eigenvalue log capacity integral asymptotics
n6907  analytic Dirichlet space optimal concentration inequality Faber Krahn weighted wavelet transform circle small sets Fourier series
n6908  largest eigenvalue of logarithmic potential operator on shrinking interval kernel log 3/2 perturbation asymptotics constant Widom transform imaginary sign
n6909  Dirichlet space small arc Toeplitz eigenvalue explicit expansion complex logarithmic kernel restriction operator analytic signal arc logarithm boundary norm asymptotic
n6910  Slepian time concentration at fixed mean photon energy entropy time observation probability energy constraint Hardy H1/2 qubit time reference
n6911  Dirichlet space boundary trace capacity extremal arc integral operator logarithmic energy half laplacian first Steklov eigenvalue zero mean optimization small intervals 2026
n6912  positive frequency time of arrival photons canonical phase POVM detection pulse covariant measurement single photon temporal mode optimal concentration finite mean frequency phase estimation amplitude
n6913  phase observable discrete spectrum canonical phase density single photon harmonic time POVM matrix elements phase shifts time measurements canonical covariant Lahti Pellonpaa
n6914  positive frequency time localization Slepian concentration mean energy phase window quantum clocks time-bandwidth limit small interval operator Dirichlet space arcs
n6915  Dirichlet space survey reproducing kernel Arcozzi Rochberg Sawyer Wick journal doi Stegenga multipliers capacity theorem
n6916  Steklov Neumann mixed problem asymptotic analysis logarithmic kernel Grebenkov DOI sphere small Steklov region
n6917  canonical covariant phase estimation probability in confidence interval arbitrary phase matrix Schur product operator norm fixed mean energy clock Slepian sine kernel Holevo localization
n6918  quantum phase estimation probability inside interval clock concentration finite target exact time gate logarithm arrival probability electronics phasors spectrum photon number 1/n herald
n6919  Toeplitz positive logarithm chiral half laplacian Dirichlet space boundary interval embedding best constant short arc Carleson first order zero constant term eigenvalue
n6920  phase estimation positive operator valued measures optimum time interval Schur multiplier covariance canonical phase observable concentration discrete Fourier
~~~
