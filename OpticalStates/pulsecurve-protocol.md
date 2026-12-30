# 43J · Does a fixed pulse turn exclusion into curvature of states?

30 December 2026 UTC · [Source 54c3d46](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/54c3d4611e9bf10969cce5c5741d2ebc07d5aad3) · [Plan](../RESEARCH_PLAN.md)

## Smallest comparison

Normalize $X,Y$ as in [43F](repeatline-proof.md). For one fixed nonzero smooth real compact pulse $f$ consider the state rays of $\exp(i[u X(f)+v Y(f)])\Omega$ in the two control amplitudes. Compute the intrinsic Gaussian curvature at the blank in the Fubini–Study convention $d=\arccos|\langle\psi,\phi\rangle|$. Determine whether the deficit of the normalized repeat vector of [43F Eq. (3)](repeatline-proof.md) fixes it. Compare to the internal curvature of [43I](framecurve-proof.md). Check whether a surface and measurement exist under the stated field assumptions. Do not differentiate unbounded exponentials on an unverified domain.

## Prior work

* [Aniello et al., Eq. (II.38)](https://arxiv.org/pdf/1101.0625#page=10) give the covariance metric of a group orbit. [Freed, The geometry of loop groups, pp. 223–276](https://doi.org/10.4310/jdg/1214442279), 1988, studies a Kähler metric and its curvature on the full based loop group. Only indexed passages were accessible from the original PDF here, including the abstract and discussion near Prop. 1.18. [43I](framecurve-protocol.md) also covers Sobolev metrics. Our two-amplitude surface generally has an extrinsic contribution in the larger space.
* [Flory and Heller, §§3 and 5](https://doi.org/10.1007/JHEP12%282020%29091) study Fubini–Study geometry for conformal circuits. [Erdmenger, Gerbershagen and Weigel, §5.2.2](https://arxiv.org/pdf/2004.03619#page=31), [published version](https://doi.org/10.1007/JHEP11%282020%29003), study spin current circuits with a different cost. The present question concerns induced distance between pulses and probes on a blank.
* [Peller, Theorem 4.1](https://arxiv.org/pdf/2402.09853#page=10), survey manuscript, relates Schatten membership of Hankel matrices to Besov regularity. [Gérard and Grellier, §3.2](https://arxiv.org/pdf/1508.06814#page=29) give related Hankel trace identities. [Tichy et al., Eqs. (1)–(5)](https://arxiv.org/pdf/1208.5985#page=2) cover the purity and pair-exclusion identity. Check any constants directly. Public versions, index entries and earlier citation trails, incomplete search. No priority inference.

## Frozen checks

1. Compare independent Gaussian directions, a spin pair, and the matched examples A and B from [43I](framecurve-proof.md). Derive the curvature from derivatives at the origin. Try tangent degeneracy, rescaling, a constant offset on a ring, mixed harmonics and multiple available transitions. Test a direct expression in terms of boundary differences if one exists.
2. Independently propagate occupied levels at two neighboring control angles. Measure the ray overlap, infer an angular length at fixed radius and extrapolate to the blank. Refine angle step, radial step, Fourier resolution and depth independently. Compare to a separate matrix purity and a time-domain calculation. Use $\cos t$, $\cos 2t$, a constant offset, and hold out $\cos t+.3\sin 2t-.45\cos 3t$. Require $10^{-5}$ absolute curvature agreement at resolved settings. Include an implementation with mismatched cutoff or wrong metric. Retain finite-radius disagreements.
3. Give one finite comparison of the normalized first and second harmonic at unit radial distance and perpendicular axes in the spin example, using a projective overlap or inverse preparation. Design for .01 size and miss under hard bias of one tenth the contrast. Distinguish a finite comparison from the intrinsic infinitesimal curvature.

## Queries

~~~text
1 site:arxiv.org Fubini study metric orbit loop group coherent states Sobolev 1/2 Kahler infinite dimensional Grassmannian Segal Pressley Wess Zumino vacuum
2 site:arxiv.org current algebra circuit complexity Kac Moody group quantum information metric Fubini Study variance gates CFT
3 site:arxiv.org 'Kac-Moody' 'Fubini-Study' metric circuit complexity cost currents covariance state loop group
4 coherent states affine Kac Moody current loop group Fubini Study metric curvature vacuum CFT geodesics
5 site:arxiv.org Riemannian curvature exponential family quantum unitary time evolution Fubini Study metric skewness fourth moment quantum geometric tensor Gauss
6 site:arxiv.org Sobolev trace exponential loops Hilbert Schmidt Hankel norm Dirichlet fractional Gagliardo seminorm phases inequality fourth power
7 site:arxiv.org fermionic Gaussian states tangent metric FS overlap covariance complex structures Slater determinant infinitesimal occupied orbitals
8 site:arxiv.org sectional curvature based loop group half derivative metric Freed H 1/2 holomorphic sectional curvature Grassmannian
9 site:arxiv.org loop groups restricted Grassmannian Kahler metric H^(1/2) norm Hilbert-Schmidt Fourier Hardy Pressley
10 site:arxiv.org coherent states geometry non-abelian Kac Moody circuit Nielsen complexity metric symmetry current algebra relative entropy Panebianco
11 "Kähler" homogeneous loop group H1/2 metric harmonic maps curvature Freed Pressley Segal first Chern forms based loops
12 site:arxiv.org Fubini Study metric curvature Slater determinants Grassmannian angular Hilbert Schmidt distance quantum geometric tensor projectors
13 site:projecteuclid.org "The Geometry of Loop Groups" Freed  H1/2 Theorem curvature formula based loops 3.1 propositions intrinsic Kähler metric section
14 site:arxiv.org fourth power differences Fourier integral Hankel Schatten 4 trace fourth norm H1/2 Besov exact shift Peller equality min frequencies cubic Szego
15 site:arxiv.org cubic Szego trace H^4 Hankel operator conserved quartic min(n,m) conformal flow invariant Gagliardo differences seminorm
16 !exact identity 4 Schatten Hankel shift matrix quartic difference Gagliardo seminorm Fourier 4 power p Besov trace
~~~
