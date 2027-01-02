# 86D · How much signal can arrive by a fixed time with a weak direct connection and an empty destination?

2 January 2027 UTC · [Source d4b16c59](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d4b16c59fd89d10fc420b38d578495a821bdc167) · [Plan](../RESEARCH_PLAN.md)

## Source and screen

Return to the simplest possible source. Prepare one normalized input $u$ with an initially empty receiver $P$. Fix a constant Hermitian generator $H$ in units of an independently bounded half bandwidth. Bound the direct connection $\|PHu\|\le d$. Maximize the measured fraction $\|P e^{-itH}u\|^2$ over all intermediate modes. Require a sharp answer at the orthogonalization time $\pi/2$, try the whole interval up to $\pi$.

* [60F, sensitivity section](early.md) already proves the exact answer at zero direct coupling and a triangle-inequality relaxation for a weak unwanted link. [60G](race.md) relates arrival to approximation. Closest methods include [Liesen & Tichý, Theorem 1.1](https://arxiv.org/pdf/1310.5880#page=2), [journal](https://etna.ricam.oeaw.ac.at/volumes/2011-2020/vol41/abstract.php?pages=159-166), on normal matrix approximation. The small but nonzero derivative in the target rules out simply subtracting all affine polynomials for free.
* [Song, Prop. 3.2](https://arxiv.org/pdf/2609.23633#page=8), 2026 preprint, concerns perfect arrival with distance restrictions. [Szigeti et al. Eq. (12)](https://arxiv.org/pdf/1905.03914#page=3), [PRA](https://doi.org/10.1103/PhysRevA.100.062320), concerns short-time behavior. [60F sources](early-protocol.md) include later work on Krylov amplitudes, orthogonality, three-site chains and earlier speed bounds. Searches in transport, matrix functions, approximation and speed-limit stability covered selected papers and related hits. No originality claim.

## Comparison frozen

Compare ordinary wave intensity and single-excitation probability for identical linear devices. Test whether the 60F relaxation is best possible. Seek finite attaining couplers, including small leakage, $d=0$, a strong link and late times. Use a constrained numerical search independent of the bound, a separate evolution on the proposed device and a deliberately broken bandwidth or time assumption. Compare at several times and hold out a non-round interior time. Require $10^{-8}$ for explicit constructions, check inequality numerically on asymmetric spectra, refine numerical search and report its error separately. Give an inverse interpretation and a finite precision example. Keep this distinct from signed current in [86C](fastsupply.md).

## Search log

~~~text
site:arxiv.org stability quantum speed limit near saturation perfect state transfer almost geodesic rigidity Hamiltonian matrix element direct coupling
site:arxiv.org shortest distance quantum state transfer graph bound matrix element transition amplitude arccos spectral width absence direct edge
site:arxiv.org perfect state transfer direct coupling speed limit nonadjacent vertices Hamiltonian spectrum graph bound pi transfer distance
"quantum speed limit" "direct coupling" intermediate states fastest transfer bound expectation spectral bandwidth identical endpoints
"perfect state transfer" "spectral width" graph distance nearest-neighbor upper bound amplitude intermediate time subspace quantum walk
site:arxiv.org quantum walk extremal polynomial bandlimited Bernstein inequalities transition amplitude locality distance optimal matrix function Chebyshev
site:arxiv.org "transition amplitude" "graph distance" maximum speed of quantum transport spectrum polynomial approximation Hermitian
site:arxiv.org fast state transfer simple bounds edge coupling independent topology maximum amplitude given spectral radius
site:arxiv.org "matrix functions" off-diagonal bounds polynomial best approximation graph distance Hermitian sharp function of graph
site:arxiv.org "quantum speed limit" strong cospectrality orthogonal polynomials quantum state transfer distance Hamiltonian norm bounds
site:arxiv.org unequal imperfect state transfer bounds on direct coupling first moment sharp spectrum norm state transfer short time
site:arxiv.org "time optimal" fastest quantum transfer intermediate state only global operator norm control lambda system subriemannian angle
site:arxiv.org "perfect state transfer" bandwidth sharp bound "direct" coupling projection approximate fidelity direct link H_ij Song 2026 polynomial
site:arxiv.org best uniform approximation complex exponential affine line constrained slope Chebyshev e^{i omega x} linear
site:arxiv.org "fully connected" quantum speed limit maximum transition probability direct Hamiltonian entry coupling transfer arbitrary intermediate levels known matrix elements
quantum graph maximum transition probability moment constraint "spectral measures" indirect transfer time speed limit perfect transfer projection
"quantum speed limit" "matrix element" off diagonal term transfer time "imperfect" maximum fidelity bound graph distance
site:arxiv.org "quantum speed limits" "first moment" spectral width approximation graph transfer bounds polynomial dual
"transfer fidelity" "graph distance" spectral width degree perfect state transfer weight bound edge entry
site:arxiv.org "graph distance" "polynomial approximation" off diagonal matrix function best bound attainment Chebyshev exp
site:arxiv.org "speed limit" direct coupling saturation transition amplitude quantum evolution two-dimensional subspace geodesic approximation stability near optimal trajectories
~~~
