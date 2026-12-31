# 68L · Can a local curvature bound explain a global law for the returning wave?

31 December 2026 UTC · [Source 112a3a96](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/112a3a9687fcb2587888e6c56a2b5acec2740c85) · [Plan](../RESEARCH_PLAN.md)

## Claim, access and overlap

Take a smooth unitary connection on the two-mode sphere with normalized area one. Its Hermitian curvature density $C$ is expressed in turns per normalized area, with sign chosen to give +1 for the reference optical line. Ask if $0\le C\le I$ forces the entire connection to split into ordinary and stationary components, without imposing a minimum principle. Test approximate rather than exact control via the integrated normalized trace of $C^2-C$. Measure a coherent comparison of two cap loops whose areas differ by half a sphere modulo one, the first chosen uniformly.

* [Chanillo and Van Schaftingen, Lemma 3.1, p. 5](https://sites.math.rutgers.edu/~chanillo/pafa.pdf#page=5), Pure and Applied Functional Analysis 5 (2020), 891–897, differentiate holonomy in an axial gauge. [Fine, Thm. III.1](manyclocks-protocol.md) and [Jacob, Thm. 2](https://arxiv.org/pdf/1109.1550#page=3), [AJM](https://doi.org/10.1353/ajm.2016.0011), relate curvature cost to path energy and to filtration slopes respectively. On the sphere, integral line degrees and the usual subbundle curvature inequality also suggest splitting by Birkhoff–Grothendieck. Treat exact rigidity as an application of known machinery. Screened related [Wilson-loop idealization](https://doi.org/10.1103/vdp3-dcht), [Bhatia–Davis variance bounds](https://doi.org/10.1103/PhysRevA.104.052432), K-area, monotone spectra and projective-line rigidity.
* The Fourier energy step is already [40Y §2](../OpticalStates/chargecost-proof.md) and [43Q (1)–(2)](../OpticalStates/phaseedge-proof.md) in this repository. Pairwise averaging is the autocorrelation theorem. The new comparison to check here connects **local curvature**, **global form of the connection**, and a possible **linear error bar on a two-loop fringe**. Search included subsequent work, noise in pumps, moment inequalities and speed limits. No priority claim. Only retrieved and indexed material available.

## Test before computation

Use a gauge transported along meridians. Check equality in the path energy comparison including its matrix implications. Try to recover the interior connection in this gauge from the extremal boundary family. Keep track of patching at the south pole. Perturb the local condition, remove its upper or lower endpoint, or change the weights. Do not identify a curvature unit with the amount of action.

Compare a smooth mixed two-channel field against an exactly split field, an extra winding, reference drift and a biased area distribution. Use matrix exponentials and independent integration, Fourier coefficients and direct comparison on successively finer meshes, check one held-out shift and a basis change. Seed 68012, $10^{-9}$ on identities and five standard errors on grouped simulations. For the new two-arm apparatus take $\nu\in[.49,.51]$ (signed mean, no integer offset), integrated excess at most .05, verified common phase reference, equal mixture, independent uniform cap choice, .015 systematic tolerance and false and miss below .001 against a unit aligned pair. Derive design from proof before trials. Include every launch, including failed controls as zero. Compare calibration with [68K](midfringe.md) and the shortest conventional calculation for the same arms.

## Search log

~~~text
site:arxiv.org rigidity small curvature connections on S2 Gromov K area curvature bound monopole normalized unitary sphere projectively flat splitting bound 1
site:arxiv.org "curvature" "K-area" "sphere" equality rigidity holonomy unitary vector bundle curvature minimal Gromov 2-sphere
site:arxiv.org hermitian vector bundle curvature 0 1 sphere Griffiths semipositive Birkhoff Grothendieck splitting theorem curvature rigidity quotient CP1
site:arxiv.org nonnegative Griffiths curvature flat quotient splitting theorem CP1 vector bundle Hermitian connection equality
site:arxiv.org curvature pinching triviality Hermitian bundle S2 rank connection Yang Mills monopole holonomy bound small curvature minimal Chern
site:arxiv.org Wilson loop spectrum rigidity unitary evolution positive semidefinite Hamiltonian generators monotone eigenphases equal endpoint quantum gate time optimal projector
site:arxiv.org pure state quantum speed limit Bhatia Davis projector geometric phase equality Hamiltonian spectral width
site:arxiv.org non Abelian Berry curvature positive semidefinite projector parallel splitting saturating bound holomorphic ideal bands Wilson loops
site:arxiv.org "Yang-Mills functional" S2 "sphere" Chern splitting Atiyah Bott Grothendieck Hermitian Einstein splitting integers lower bound curvature
site:arxiv.org "Atiyah-Bott formula" Harder Narasimhan type bounds Hermitian Yang Mills functional minimum vector bundles Riemann surface flow splitting
site:arxiv.org vector bundle "curvature" "splitting type" Fubini Study projective line proof Grothendieck subbundle identity Griffiths curvature Kobayashi
site:arxiv.org "Grothendieck" "CP1" "curvature" semistable splitting line bundles over Riemann sphere Birkhoff theorem degree
site:arxiv.org holonomy variation formula derivative curvature non abelian ordered integral radial gauge sphere Wilson Yang Mills
site:arxiv.org "K-area" sphere "holonomy" curvature trivial bundle Hanke Schick normalized curvature optimal sphere rank
site:arxiv.org "holonomy" "curvature" sharp bounds curvature integral sphere vector bundles holonomy amplitude area Chanillo Van Schaftingen
"holonomy" "curvature" amplitude sharp estimate Chanillo van Schaftingen area holonomy pdf
site:arxiv.org "Birkhoff-Grothendieck" "splitting type" bundles projective line precise theorem
site:arxiv.org "derivative of the holonomy" curvature holonomy formula vector bundle parallel transport radial gauge inequality
site:arxiv.org "Wilson" "curvature" "non-Abelian Stokes" deformation parameter derivative theorem trace variation
site:arxiv.org "operator" derivative Wilson loop curvature as integral Duhamel unitary 2026 holonomy
site:arxiv.org "Griffiths semipositive" "flat" quotient hermitian splitting vector bundle orthogonal splitting degree zero
site:arxiv.org flat curvature small bundles S2 triviality stabilizing K-area Hunger Dirac sphere Uhlenbeck estimate unitary bounds
site:arxiv.org autocorrelation matrix valued unitary loop winding number Fourier variance positive negative degree quantum pumps quantized noise Fourier coefficients
site:arxiv.org Fourier coefficients winding number Sobolev norm energy circle unitary loops visibility optical phase integer frequencies degree H1 Hardy
site:arxiv.org characteristic function bounds integer random variable variance mean Bernoulli interpolation probability discrete convex order
site:arxiv.org quantum speed limit autocorrelation characteristic function minimal variance bound fixed energy parity Fourier survival expectation commensurate spectra
site:arxiv.org Yang Mills Wilson loops "autocorrelation" Fourier energy holonomy stability matrix loops K area
"The Yang-Mills flow and the Atiyah-Bott formula" doi Jacob
"Estimates of the amplitude of holonomies" doi published
~~~
