# 40E · Is there a short geometric rule for weak energy budgets?

29 December 2026 UTC · [Source 219af70](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/219af7027245d680eef9afae8b7b955cd3d9fe0a) · [Previous two-budget problem](faint-proof.md)

## Claim to screen

Fix $\delta=d/E$ and let $E\downarrow0$. For every simultaneous interaction of 40D compare the best joint probability divided by energy under both mean and per-setting limits. Test whether an optimization over just two real interval weights gives the sharp answer for a prescribed one-photon input. Distinguish an upper bound valid at all energies from a limit requiring weak coupling.

## Closest calculations

* [39R](effort-proof.md) reduces the Fisher information for a real coherent amplitude to one weight. [39W](twoaxis-proof.md) exhibits two real weights with one selected first-order combination. [40D](faint-proof.md) covers the growing ratio $E/d$ and gives only order bounds for bounded $E/d$. A fixed weak interaction ansatz cannot bound rare strong settings under a mean limit.
* [Particle-field duality, Eqs. (21)–(23)](https://arxiv.org/pdf/2308.14718#page=5) separates the leading detector excitation response into vacuum noise and a one-particle contribution. [The Fewster–Verch analysis, Theorem 2 and discussion after (61)](https://arxiv.org/pdf/2411.13605#page=18) realizes Gaussian measurements asymptotically. Neither optimizes both a postselected global vacuum transition and radiated energy over this entire instrument class.
* [Falcone and Conti, Eq. (1)](https://arxiv.org/pdf/2601.10354#page=1) and the [preceding inequality](https://arxiv.org/abs/2509.11599) address local detector click probabilities. [Gulla and Skaar, Theorem 16](https://arxiv.org/pdf/2610.30473#page=26) gives a sharp obstruction at exact silence. The present goal concerns the dependence on a nonzero blank budget as the coupling weakens. [Johansen, p. 1](https://arxiv.org/pdf/quant-ph/0402050#page=1) concerns weak measurements with general pointers and the current condition on the initial pointer.
* [Recht, Fazel and Parrilo, Prop. 2.1](https://arxiv.org/pdf/0706.4138#page=7) gives operator and nuclear norm duality. [Sadov, Theorem 2 and Eq. (1.12)](https://arxiv.org/pdf/math/0310063#page=3) supplies the logarithmic Legendre moments. Both are established tools. The question is whether a norm of a two-column real operator gives the necessary **and achievable** cost of the transition.
* Searched weak local couplings, detector response functions, field energy constraints, postselection, operator norm formulations and exact kernel integrals. Compared later work on local measurement inequalities with the original bound, and earlier weak-pointer treatments with modern field-probe realizations. Public manuscripts including arXiv versions of papers, with publication status not independently checked. No comprehensive citation index or claim of priority.

## Predeclared tests

Keep the cubic photon, time window, unconditional energy units and readout of [40D](faint.md). Ordinary quantum optics with the same preparation supplies the probability comparator. A classical drive gives the same displacement energy and needs a separate signal rule. Test $\delta=0.01$ first, with $1,0.1,0.001$ and held-out $0.03,0.003$. Test no drive, one real weight, reversed orientation and exactly zero allowed blanks. Seek a global certificate for the primary asymptotic coefficient, relative width below 0.1%. Check the computed signal and noise integrals by a separate basis or direct quadrature at $10^{-7}$ absolute tolerance. Refine a finite amplitude calculation independently of the weights. Test whether concentration near finitely many momentum settings can be replaced by ordinary continuous probes. Use all attempts and one prospective rejection rule. Report individual costs, intervals and missing assumptions even if the simplification fails.

## Searches

~~~text
1 single photon absorption weak coupling optimal spacetime smearing detector dark count local relativistic detection vacuum one particle energy constraint
1 optimal detector response function one particle wavepacket absorption weak coupling switching function noise Unruh DeWitt quantum fields
2 measurement energy cost optimization weak coupling pointer momenta displacement single photon vacuum transition probability nuclear norm real quadratures tradeoff
2 local field measurements fewster verch weak coupling measurement probe postselection quantum field one particle energy constraints limiting POVMs
3 site:arxiv.org trace norm optimization Hamiltonian control postselection probability linear combination unitaries measurement energy efficiency coherent shifts nuclear norm quadratures
3 site:arxiv.org projective tensor norm nuclear norm design optimal weak measurements first order postselection multiple probe states field energy cost
4 site:arxiv.org energy constrained optimal local detection photon wavepacket Glauber Unruh Dewitt response upper bound efficiency fidelity photon absorption weak coupling dark count 2026
4 site:arxiv.org measurements local field weak coupling limit least energy smearing optimization detector switching functions one particle transition probability vacuum false positive
5 site:arxiv.org joint weak values covariance matrices pointer states postselection weak measurement weak interaction Hamiltonian resource cost optimization amplitude bounds Cauchy Schwarz
5 site:arxiv.org photon detection probability dark count first order local absorption probability wave packet switching quadratures time bandwidth localization
6 site:arxiv.org nuclear norm linear combinations optimal atomic gauge conic constraints low rank projective tensor norm real Hilbert space matrix nuclear norm minimum rank one decompositions Fazel
6 site:arxiv.org Cauchy Schwarz sum singular values nuclear norm cost physical matrix quantum channels orthogonal quadratures
7 site:arxiv.org local measurement lower bound particle detection dark counts finite time one particle state vacuum algebra QFT effect 2026 Reeh
7 site:arxiv.org photon localization detection probability false alarm local detector local probe single photon vacuum upper bounds energy pulse time frequency fewster 2026
8 Legendre double moments logarithmic kernel explicit formula log|x-y| Legendre two integrals identities Sadov arxiv
8 site:arxiv.org explicit matrix elements Legendre polynomials logarithmic potential kernel two integrals log difference
9 site:arxiv.org 'Particle-field duality in QFT measurements' 2026 detector response photons measurements later local optimization
9 site:arxiv.org 2026 quantum field detector energy measurements localized single photon finite time probability Falcone Conti dark counts
~~~


## Geometric interpretation to check before adding a picture

The area term in the two-weight calculation suggests the [existing harmonic filling](windows-proof.md#2-one-real-shape-in-each-gate). Is the leading false rate the part of the filling that violates the oriented Cauchy–Riemann equations? Treat the mathematics as standard. [Makhlin and Mirlin, Eqs. (15)–(19)](https://arxiv.org/pdf/cond-mat/0105414#page=3) already link counting noise to a harmonic surface and its area in adiabatic charge pumps. [Circle-valued maps, Eq. (16)](https://arxiv.org/pdf/2405.18037) give the Fourier degree identity. See [36H prior results](clock-protocol.md) and the [fermion example](../Receivers/leviton-proof.md) for the degree constraint. Here the curve of weights need not lie on a circle and the observable is the vacuum norm of a selected transition. No topological quantization is implied.

Check both orientations at the primary setting using an independent conformal change to the disk, refining the number of angular samples separately from the choice of weights. Require absolute agreement within $10^{-7}$ with the log kernel. A factor or sign error would invalidate the picture. Check a line traced twice as a zero-area control. These manuscript searches supplement the original screen.
~~~text
10 site:arxiv.org signed area Dirichlet energy harmonic map conformal defect Cauchy Riemann equations disk boundary Fourier coefficients Douglas identity area
10 site:arxiv.org half harmonic maps Dirichlet energy degree holomorphic harmonic extension Fourier coefficients energy identity circle area Brezis
11 site:arxiv.org holomorphic curve energy identity symplectic area antiholomorphic derivative Cauchy Riemann Dirichlet norm squared Lemma
11 site:arxiv.org analytic signals negative frequency loop signed area detector response Cauchy Riemann vacuum noise pulse optimization minimal excitations lorentzian
12 site:arxiv.org levitons minimal excitation Lorentzian pulses analytic in half plane negative frequency particle hole excitation loop phase area excess noise optimization
12 site:arxiv.org quantum pumps harmonic extension dissipative area noise optimal minimal holes adiabatic pumping conformal driven charge Makhlin Mirlin
~~~


## Scope of the commuting control

Checked the broader row-norm argument against [quantum channels, §II](https://arxiv.org/pdf/1012.4685#page=2) and the [local click tradeoff](https://arxiv.org/pdf/2601.10354#page=1). The elementary equality of the two squared norms for a normal Kraus operator is standard. A normal **selected** operation is a stronger restriction than a unital channel after averaging outcomes. Compare the former with the particular joint record, without claiming a witness against all unital channels.
~~~text
13 site:arxiv.org normal Kraus operator unital quantum instruments transition probabilities doubly stochastic channels row sums detailed balance subunital vacuum return yes probability
13 site:arxiv.org commuting Kraus operators photon absorption number transition probability normal operator vacuum dark count detector commutator non demolition
14 site:arxiv.org commutative measurement algebra Reeh Schlieder vacuum signal noise inequality commuting local measurement field transition probability selfadjoint operator one particle dark count click
14 site:arxiv.org qubit transition probabilities nonunital witness unital quantum channel equal transition probabilities detailed balance reversible
~~~
