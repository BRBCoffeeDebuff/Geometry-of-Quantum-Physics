# 24C · Do partial deposits respect distant choices?

28 December 2026 · [Revision fed278b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/fed278b4f0ea1fec3a9763d7e193adc370cdd3ea) · [Routing equations, §§2–6](../PhaseRouting/README.md) · [Earlier timing failure](../PhaseRouting/FollowUp/experiments.md#unconditional-remote-audit)

## Smallest claim and prior work

Test a **proposed extension** of the four-channel classical router. Supply the four joint Born weights of two distant binary analyzers. Keep all four positive and all four hidden modes fixed in number. Could Alice actually receive the sum of the two branch actions belonging to one of her signs at finite sweep duration, independently of Bob's choice? The original star has a common center and no separated laboratories. Failure would rule out this interpretation of its deposits. It would not establish any physical communication channel.

* [Simon, Bužek & Gisin, Eqs. 1–5](https://arxiv.org/pdf/quant-ph/0102125#page=2), [Phys. Rev. Lett.](https://doi.org/10.1103/PhysRevLett.87.170405), derive ensemble constraints and linearity assuming the ordinary trace rule and prohibiting superluminal communication. The present test uses one specified nonlinear dependence on a table, with a classical action reading rather than a postulated modified probability.
* [Han & Choi, Eq. 1 and §3](https://arxiv.org/pdf/1208.2814#page=4), preprint, test a generalized probability rule for local observations. [Sekatski, Skotiniotis & Dür, closing discussion of Born probabilities](https://arxiv.org/pdf/1412.3361#page=10), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.92.022355), constrain processing by no-signaling. These are precedents for testing the complete output law. The pulse, normalized shares and detuning are absent from their hypotheses.
* [Vasilev, Ivanov & Vitanov, abstract and reduction to independent crossings](https://arxiv.org/pdf/0909.5396), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.75.013417) and [Sinitsyn & Li, transition model on p. 2](https://arxiv.org/pdf/1602.03136#page=2), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.93.063859), address related multistate crossings. Their linear sweeps, degeneracies, couplings or asymptotic times differ. Here use the specified finite pulse without a crossing approximation.
* [Note 16 and its clock example](../PhaseRouting/FollowUp/experiments.md) already reject changing the number of active modes. [Note 20](../TemporalPaths/weights.md) treats pre-existing local tags. The new comparison uses neither a timing law nor a pre-existing tag, nor a zero-gain cell. It concerns action at the turn and retains incomplete transfer.

Search included remote no-signaling, modified probability laws, adiabatic models, finite measurement times and short-pulse perturbation. It did not establish priority. All references use public manuscripts. The literature on no-signaling is far larger than this screen.

## Design before testing

* Source control uses a product of two pure two-path inputs. Fix Alice's local probabilities at $(1/2,1/2)$, and switch Bob from a balanced basis to one giving $(0.9,0.1)$. Primary tables in row order are $(0.25,0.25,0.25,0.25)$ and $(0.45,0.05,0.45,0.05)$. Check a singlet with the same unordered rows, plus an intermediate product case with Bob probabilities $(0.7,0.3)$ as a holdout. No change to the count of physical modes, coupling, sweep shape, total $N$ or simplex law. No thresholding or conditioning on transfer.
* Standard local quantum instruments give identical unconditional Alice records, including the missing mass. Independent classical waves with no cross-talk also have this property. A centralized ordinary wave device programmed with the entire table may depend on both settings. Average $Q_+=q_{++}+q_{+-}$ at the turn including every input. Also report $Q_-$, the center and the squared $Q_+$ statistic. A difference in even the first moment suffices to refute local accessibility. The reset is not needed.
* Expand around zero duration. Check the first setting-dependent coefficient, its sign and a uniform remainder. A proof of nonzero difference on some open interval suffices even if experimentally tiny. Compare at $T=2,4,8,16,32$ for scale. Use $T=8$ as the primary apparatus comparison. Evaluate the other durations descriptively. Do not rely on analyticity to claim a particular large-duration effect without an error bound.
* Use a new direct integration of the five complex amplitudes with no routing decision. Compare embedded high-order adaptive integration on seeded independent inputs and grid means on nested step sizes. Refine simplex cubature independently in three coordinates. Use at least three point counts per direction. Aim for maximum adaptive versus fine fixed-step error below $10^{-7}$ and a change of less than $10^{-5}$ in the primary mean contrast on final quadrature refinement. If a target fails log it and refine or restrict the numerical claim. Longer sweeps are convergence diagnostics, not certified bounds. Seed 240003. The samples used for integration checks are not physical trial counts.
* Keep the total action calibration independent. For the primary contrast give a conservative bounded-observation count and systematic budget after estimating its size. If the interpretation fails, keep the star as a common apparatus only. Compare the exact slow-limit selector for fixed positive weights, leaving its global dependence explicit.

## Web searches

~~~text
e1  site:arxiv.org no signaling finite time nonlinear evolution measurement outcomes nonlinear Schrödinger Gisin Polchinski ensemble decomposition bipartite no signaling detector probabilities
e1  site:arxiv.org no signalling finite duration measurements collapse time outcome statistics dynamical collapse nonlinear dynamics Gisin Simon Buzek Gisin spin ensemble probabilities
e2  site:arxiv.org analog adiabatic routing quantum measurement mechanism uniform simplex selector residual winner take all near degeneracy output deposits analog Bell no-signaling
e2  "quantum" "no-signaling" "winner-take-all" detector continuous-time dynamics classical field Bell probabilities nonlinear routing partial measurement energy dynamics
e3  site:arxiv.org nonlinear function Born probability F(p) no signaling ensembles Gleason Bob remote measurements Schmidt marginals signaling sum of probabilities powers no signaling bipartite states deviation
e3  site:arxiv.org nonlocal collapse detector response time coincidence settings Bell local time tags energy no signaling hidden measurements finite measurement time Born rule modified
e4  site:arxiv.org finite time adiabatic transfer central state degenerate star couplings Landau Zener Demkov Osherov transition probabilities detunings finite time parallel levels perturbation central column
e4  site:arxiv.org multistate population transfer chirped pulse frequency detuning short time perturbation series central level star sweep finite time degenerate Morris Shore
e5  "PhaseRouting" "Geometry of Quantum Physics" finite time no signalling detuning shares action deposits split detector swept oscillator nonlocal
e5  site:arxiv.org local marginals nonlinear transition probabilities joint detector finite time ensemble canonical torques no signalling hidden weights Kadri de Bianchi measurement 2026
e6  site:arxiv.org "no-signaling" "finite time" collapse models two entangled particles measurement time detectors nonlinear experimental test ensemble quantum joint outcomes before completion
e6  site:arxiv.org analogue quantum nonlinear model no-signaling oscillator optical networks pilot wave nonequilibrium average violation Gisin no-signalling criterion tests effects observation probability
e7  site:arxiv.org finite interaction time multistate Landau-Zener central level parallel levels finite time transition probabilities Demkov Osherov coupling pulse counterintuitive finite duration Vitanov
e7  site:arxiv.org excitation probability finite pulse weak coupling detuning perturbative Fourier narrow detuning two level Rabi apodization Hamiltonian Landau Zener short time perturbation multistate
e8  site:arxiv.org "no-signaling" "Born rule" quantum probabilities altered Gleason entangled two qubits no-signalling transition probabilities beyond Born local measurement dynamical nonlinearity finite collapse times
e8  site:arxiv.org nonlocal measurement finite time detector outputs Gisin no-signaling nonlinear dynamics Schmidt rule power Born two-qubit states Alice Bob signal
e9  "finite time" "no signaling" adiabatic detector model quantum mechanical measurement partition probability remote settings partial transfer hidden variable simplex detector gains finite duration collapse dynamics
e9  site:arxiv.org "no-signalling" finite collapse rates measurement local hidden variables Tumulka Gisin nonlinear measurement thresholds Born probabilities reweighting outcomes communications setting dependence
e10  site:arxiv.org short time transition probability expansion quantum evolution fourth order variance detuning coherent excitation perturbative finite time weak driving pulse Fourier transform probability detuning variance
e10  site:arxiv.org detector energy classical model quantum measurement simplex hidden interactions Sassoli de Bianchi Kadri measurement "simplex" on sphere scatter phase detector dynamics
~~~

## Follow-up verification after the first grid

[First run 81dcf5d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/81dcf5dc0d225d0c560c982684f118119d2bedb5) gave a primary difference about −0.00722. Refinement residuals alone are insufficient to bound the true integral. Independently enclose the two $T=8$ means with 64-point Gauss–Legendre cubature in each of three variables and 512 classical fourth-order Runge–Kutta steps. Target a deterministic error allowance of 0.0001 per mean. This verification was added after seeing the first result. Keep that result and its design unchanged. Check analytic continuation in one variable at a time, propagation of time error using unitarity, and input and arithmetic error separately. Record any floating-point assumptions.

Use the classical polynomial exactness and positive weights of [DLMF §3.5(v), Gauss quadrature](https://dlmf.nist.gov/3.5#v), the Legendre recurrences [§18.9](https://dlmf.nist.gov/18.9) and the Bernstein ellipse estimate [Trefethen, Theorem 8.2, as summarized here](https://www.chebfun.org/examples/approx/EntireBound.html). The checks apply standard numerical analysis, with no originality claim for these methods.


~~~text
e11  Bernstein ellipse analytic Chebyshev polynomial error Theorem 8.2 Trefethen Gauss quadrature positive weights bounded approximation error convergence theorem
e11  site:dlmf.nist.gov Gauss Legendre weights nodes derivative Legendre formula quadrature weights error Gauss beta
e12  classical Runge Kutta 4 order conditions tableau theorem nonautonomous ODE RK4 local truncation error lecture notes Cauchy estimates Taylor complex time rigorous bound
e12  site:dlmf.nist.gov 18.9 Legendre recurrence polynomial derivative Gauss quadrature 3.5 Gauss Legendre weights
~~~
