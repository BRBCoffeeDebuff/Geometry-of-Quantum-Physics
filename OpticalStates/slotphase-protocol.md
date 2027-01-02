# 48N · Can phase changes within a pulse expose a larger fraction of hidden photons?

30 December 2026 UTC · [Source 5abbaaf](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5abbaaff6684c1dae20c5699ddc678d7fec0351b) · [Plan](../RESEARCH_PLAN.md)

## Change one control

Use [48M](manyalarm-proof.md) with $M\ge k\ge2$ time slots, one retained port including all output times. Now permit a different phase on each delayed piece, sampled independently of the source. Keep the ideal lossless balanced links and first treat identical single-label photons, then allow arbitrary unresolved internal degrees with the same transfer. The observer can choose any joint phase distribution. Optimize the worst probability of detecting at least $k$ given at least $k$ incident. Ask how many values a phase can take, what randomization removes, and whether adjacent entangled inputs defeat the bound. Account for modulation and time resolution as extra control.

## Prior and scope

* [Shchesnovich, supplemental discussion around Eq. (31)](https://doi.org/10.1103/PhysRevLett.116.123601), [collective symmetry analysis](https://doi.org/10.1103/PhysRevA.96.022119) and [measuring indistinguishability, Eq. (K.3) and p. 8](https://arxiv.org/abs/2509.04550), preprint v4 consulted, discuss generalized bunching, hidden permutation symmetry and determinant bounds for distinct inputs. Singly occupied input times with antisymmetric internal states can display fermionic statistics. This is known. A [counterexample to permanent on top](https://doi.org/10.7153/mia-2022-25-01) cautions against assuming an arbitrary exchange ordering.
* [Phase modulation of entangled light](https://arxiv.org/abs/1910.04202), preprint consulted, and [48M's harmonic references](manyalarm-protocol.md). Credit phase averaging, tensor-power counting, Gram elimination and standard permanent identities. What remains is the minimax result at the one-tick collector including repeated times. Search covers available full text, preprints and selected citation trails. No priority claim.

## Tests

Primary $M=4,k=3$. Compare the complete phase average of the tensor operator with direct occupation blocks, including repeats. Verify the most adverse allowed internal state by propagating its temporal amplitudes. Test fewer values per slot, phases shared between slots, independent labels and fully antisymmetric labels. Check $k=2,3,4$ with multiple lengths, tolerance $10^{-8}$. For a replacement of the [48M blind test](manyalarm-check.md) compare inputs below three with at least three under .90 independent efficiency and .001 bias, risks .01, using the conservative unrestricted-label case.

## Queries

~~~text
1 random phases input temporal modes bosonic bunching lower bound permanent Gram matrix Marcus inequality distinguishable internal fermionic states optical partially distinguishability
2 site:arxiv.org permanent inequality Schur power matrix irreducible representations Bosonic bunching permanental dominance counterexample generalized distinguishability positive semidefinite matrix
3 site:arxiv.org random phase average multiphoton input dephasing boson sampling particles distinguishability transition distinguishable permanent Gram matrix determinant lower bound Schur
4 site:arxiv.org random temporal phase modulation Mach Zehnder delayed interferometer phase masks photon number filtering indistinguishable input counting detector bunching dephasing
5 site:arxiv.org random signs bosonic bunching probability multiset PSD matrix permanent diagonals Fischer Lieb permanental inequality general states occupation repetitions
6 site:arxiv.org optimal phase alphabet random optical phase mode phase randomization multiphoton coherence finite k-wise independent phases exact dephasing number basis single photon source
7 site:arxiv.org lower bound bunching subset modes fermions determinant bosons permutationally entangled internal states partial distinguishability Schur power immanants Seron
8 site:arxiv.org permanents diagonally dominant graphs tridiagonal positive semidefinite determinant block photon bunching bosonic tritter random matrix relative number dephasing
9 site:arxiv.org bosons behave like fermions antisymmetric internal states photon interference determinant distribution modes exchange symmetry
10 site:arxiv.org permanents of positive semi definite matrices with repeated rows and columns permanent occupation numbers Fischer inequality Lieb permanent positive
11 site:arxiv.org Lieb permanental dominance permanental inequalities supermultiplicative positive semidefinite partition permanent multiplicities repeated columns boson bound
12 site:arxiv.org mixed symmetry many photon counting generalized bunching determinant lower bound antisymmetric permanent bosonic generalized bunching subset minimization
13 site:arxiv.org minimizing generalized bunching probabilities hidden distinguishability entangled photons minimum fermionic spectral determinant Schur dominance internal correlated degrees
~~~
