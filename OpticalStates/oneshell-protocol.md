# 46F · Does one brightness determine a pure joint scan?

30 December 2026 UTC · [Source d062047](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d062047d2f571d3dcf647daca24744fcb275670d) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Given the joint pure-scan form of [46E](jointscan-proof.md), constrain the **reference** to a fixed total squared amplitude $t>0$, with every complex direction accessible. Does exact knowledge of the resulting boundary probabilities determine the full scan? What can remain hidden at finite precision?

* [Perez, Theorem 2.2, Eq. (3)](https://arxiv.org/pdf/2009.02061#page=4) ([Canad. Math. Bull.](https://doi.org/10.4153/S000843952000082X)) proves proportionality for equal magnitudes on two concentric circles in the Nevanlinna class. [Phase retrieval on circles and lines, Theorem 2.16](https://arxiv.org/pdf/2403.16255#page=11) treats more planar configurations. Entire functions restricted to a larger disk have ample regularity. Test the one-circle failure with normalized states.
* [Pinchuk, Shafikov and Sukhov, §2.3 Eq. (5)](https://arxiv.org/pdf/1606.02140#page=4) ([published](https://doi.org/10.1070/IM8582)) describe Segre varieties of a real analytic hypersurface. The unit sphere is the basic setting for rigidity of holomorphic maps. A quotient of two scalar factors taking values on a circle is the elementary lower-dimensional case. Treat this rigidity as classical geometry. Seek a short argument valid with zeros.
* [Shen et al., Introduction and full-ring configuration](https://arxiv.org/pdf/1606.07554#page=5) ([PRA](https://doi.org/10.1103/PhysRevA.94.052327)) explain displaced vacuum as the Husimi response and study optimized excitation counting with multiple outcomes. [Quantum polarization tomography](https://doi.org/10.1103/PhysRevA.94.020105) concerns a different restriction on the input. Here the input has no fixed number and only joint silence is measured. Retain the common reference phase.
* [Alaifari and Grohs, Prop. 3.1 and Cor. 3.2](https://arxiv.org/pdf/1805.06716#page=5) ([Appl. Comput. Harmon. Anal.](https://doi.org/10.1016/j.acha.2019.09.003)) give exponentially poor stability for Gabor magnitude measurements. [Bortolotto and Ramos, preprint](https://arxiv.org/abs/2608.26365) address a restricted stability question. Check directly the cost of a bounded reference in click trials.
* Searched by optical readout, several complex variables, phase retrieval on curves and hypersurfaces, predecessor and subsequent sampling work. Access included abstracts and excerpts for some sources. No claim of novelty for the rigidity, tomography or instability. The comparison is about combining these facts under the exact optical restrictions.

## Decisions before calculation

1. Work with pure scans and a nonzero reference shell in at least two modes, then remove each premise. Try a mixed diagonal pair invisible everywhere on the shell, a single path and an unrecorded simultaneous reference rotation. Distinguish a physical time surface from a boundary in the space of measurement settings. Compare with the standard coherent-state projection formula.
2. Under a hard total excitation cutoff, attempt a finite sampling rule for two modes. Use a separate construction of the data from products of coherent vectors, interpolate and predict held-out directions including near the endpoints. Try deleting phases. Set $10^{-9}$ as the maximum absolute error for exact small cases. Refine directions separately from count statistics. Derive a lower bound on any adaptive series of quiet tests for a pair of orthogonal sources at fixed strength. Investigate whether adjusting that strength helps.
3. Give one finite trial to separate two normalized sources indistinguishable with the first path alone at $t=1$. Calibrate the total transmitted reference strength to $1\pm.02$, path transmission for the unknown input to [.93,.97], residual reference intensity in the nominally unused path to at most .01, dark probability per gate per mode at most .001, and other bias to .01 absolute. Use one midpoint test with directional error at most .01 under either hypothesis. No postselection. This finite comparison cannot confirm the pure-state promise.

## Queries

~~~text
1 phase retrieval holomorphic functions several variables modulus sphere boundary ball uniqueness rational inner functions CR holomorphic smooth
2 holomorphic functions absolute values equal boundary sphere ball proportional uniqueness several complex variables reflected ratio level sets modulus inner function ball continuous
3 Husimi Q phase retrieval fixed radius coherent states sphere infinite dimension optical quantum tomography pure multimode amplitude reconstruction fixed energy arxiv
4 site:arxiv.org uniqueness determination holomorphic functions phase retrieval modulus several complex variables boundary unit sphere
5 site:arxiv.org pure phase retrieval coherent states Husimi quantum state tomography fixed energy radius phase space sphere multimode Fock space
6 site:arxiv.org ball rational inner functions several variables constant extends continuously sphere proper holomorphic map maximum modulus CR function to circle uniqueness
7 site:arxiv.org limited aperture multimode Husimi coherent probes tomography fixed intensity number reconstruction unknown cutoff phase retrieval
8 site:arxiv.org determination Fock state optical tomography coherent probes fixed phase radius circles normalization two circles
9 site:arxiv.org coherent states Husimi function spin sphere tomography fixed number trigonometric polynomial SU(2) quantum state Majorana
10 "modulus" "sphere" holomorphic functions boundary uniqueness several complex variables phase retrieval sphere proportional holomorphic functions equal modulus ball mathoverflow
11 phase retrieval several complex variables on hypersurfaces modulus uniqueness sphere analytic functions Levi-flat functions zero sets real part pluriharmonic function
12 CR functions real valued on sphere constant tangential CR connected bracket generating minimal hypersurfaces lecture notes holomorphic several complex variables
13 "phase retrieval" "holomorphic" several variables sphere holomorphic functions magnitude proportional higher dimensional arxiv 2026
14 site:arxiv.org real-valued CR functions constant strictly pseudoconvex sphere hypersurface CR orbit finite type minimality Levi flat
15 site:arxiv.org phase retrieval several complex variables hypersurface functions Fock spaces phase retrieval sets uniqueness
16 site:arxiv.org holomorphic functions phase retrieval circles two circles meromorphic unimodular radius uniqueness finite degree
17 Husimi Q measurements fixed radius tomography coherent states sphere Fock state phase retrieval intensity coherent laser pure states unknown quantum optics
18 site:arxiv.org phase retrieval infinite dimensional severe instability Bargmann Fock Hermite coherent Gaussian states exponential stability
19 site:arxiv.org optical tomography coherent state sampling fixed radius quantum tomography excitation Photon Husimi rings
20 site:arxiv.org Segre variety sphere z dot w 1 complexification identity mapping hyperquadrics holomorphic maps D'Angelo sphere
21 site:arxiv.org holomorphic mapping hypersphere into lower-dimensional sphere constant maps complex ball proper codimension mapping sphere degeneracy Levi form
22 site:arxiv.org analytic phase retrieval magnitude circles concentric circles Blaschke products order Nevanlinna Perez Chalendar
23 site:arxiv.org Gabor phase retrieval stability severe ill-posedness exponential Alaifari Grohs coherent states instability
24 site:arxiv.org coherent-state tomography quantum optics Cramer Rao optimal displacement excitation number ring Husimi Q function Shen
25 site:arxiv.org reconstruction Husimi Q function along single circle fixed radius coherent tomography phase measurements mixed state optical field density matrix displacement truncation
26 site:arxiv.org quantum tomography multi-mode Husimi Q function N photon higher order polarization coherent states sphere diagonal spin tomograms
27 "phase retrieval" "several complex variables" manifold pluriharmonic uniqueness hypersurface 2025 2026
28 "phase retrieval" "complex variables" sphere modulus entire functions hypersurface boundary ball Bargmann 2026
29 2403.16255 2026 Perez phase retrieval circles lines doi holomorphic functions concentric phase retrieval
30 site:arxiv.org coherent states Husimi Q-function coherent measurements finite photon cut off exponential small stability tomography heterodyne lower bounds Fock high order
31 site:arxiv.org several variables phase retrieval Segal Bargmann magnitude sphere coherent states STFT in higher dimensions uniqueness complex d
~~~

## Additional screen before the trial-cost calculation

[Shcherbatenko et al., opening description of the Kennedy receiver](https://arxiv.org/pdf/1911.08932#page=1) ([PRA](https://doi.org/10.1103/PhysRevA.101.032306)) use a displacement to null a coherent signal. [Controlled sensing for multihypothesis testing, preprint version, Prop. 1, Eq. (6)](https://arxiv.org/pdf/1205.0858#page=4) treats binary error exponents under controlled observations. Use direct finite-record probability affinity bounds here, allowing a zero event and arbitrary reference settings. The specific candidate pair is vacuum plus or minus $N$ excitations of one mode, with every other mode blank. Compare the best adaptive displaced joint-silence procedure with a fixed null, including large $N$. This excludes collective operations and measurements that retain individual nonquiet patterns. Check against direct optimization at $N=3,4,8,12,24$ and hold out $N=32,64$. Keep numerical log errors distinct from trial counts.

~~~text
32 site:arxiv.org "exponential" lower bounds sample complexity tomography Husimi Q vacuum Fock superposition exponentially sample complexity coherent state measurements heterodyne Gaussian
33 site:arxiv.org lower bounds learning tomography bosonic quantum states coherent states vacuum plus N photons distinguishability heterodyne exponential cat states intensity measurements Gaussian measurement lower bound
34 site:arxiv.org coherent receiver orthogonal vacuum N Fock number superposition binary discrimination displacement Kennedy receiver photon on off optimal displacement multiple copies exponent
35 site:arxiv.org phase retrieval lower bound sample complexity Gabor Husimi coherent state measurements superposition number state heterodyne tomography 2026
36 "coherent state" "sample complexity" tomography high Fock states superposition heterodyne exponentially hard lower bounds bosonic learning coherent measurement
37 site:arxiv.org pure binary Chernoff exponent quantum states optimal adaptive measurements fixed local pure states fidelity bound multiple copies Acin
38 site:arxiv.org tight adaptive classical binary discrimination controlled sensing Chernoff information binary causal actions fixed sample size theorem
~~~
