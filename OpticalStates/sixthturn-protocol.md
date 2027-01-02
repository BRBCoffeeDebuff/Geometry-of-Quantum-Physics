# 53D · Can one fixed turn test the relative wave?

30 December 2026 UTC · [Source 83ff240](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/83ff2404e5da466e891954cc8e70cb91e7e83181) · [Plan](../RESEARCH_PLAN.md)

## Claim to challenge

In the [bounded comparison](pairprobe-proof.md), use only Haar mixing, the first pair, and one fixed angle $\theta=\pi/3$. Use the uniformly relabeled path check with uniform center powers. Drop both the additional three-path Fourier orientation and the calibration masks for the representation claim. Can the same inequality hold, even for types of arbitrarily high order? A single type violating the proposed comparison, or a calibrated opposite pair with the same return as an ordinary wave, would defeat the proposed route.

An ordinary wave and its conjugate have normalized overlap $(m-1)/m$ after averaging, with a dark fraction $1/(2m)$ for a balanced control. The standard unitary calculation has the same value whether read as a normalized wave intensity or a quantum probability under the stipulated apparatus. There is no proposed quantum violation. Arbitrary common phases remain invisible.

## Closest results

* [Van den Ban, §26 Eq. 32 and Prop. 26.1](https://webspace.science.uu.nl/~ban00101/lecnotes/lie2005.pdf#page=84), lecture notes. The full list of two-coordinate irreducible characters is standard. [Hough and Jiang](https://doi.org/10.1214/16-AOP1111), [Eq. 2 and Thm. 1.2](https://arxiv.org/pdf/1211.2031#page=7), compute normalized fixed-rotation characters and mixing for an orthogonal group walk, following Rosenthal. Our one-step score is an instance of this character method on a different group.
* [Avni, Glazer, Keevash and Li, Thms. 1.3 and 1.4](https://arxiv.org/pdf/2612.09211#page=3), December 2026 preprint, cites that walk and gives asymptotic trace-dependent character bounds for compact classical groups including special unitary groups. A small-dimension one-step comparison with the clipped score, a scalar component limited by a path label and explicit errors for every $m\ge3$ remains to check. Compare also [Thm. 1.7 on word measures](https://arxiv.org/pdf/2402.11108#page=3). Selective backward and forward search through indexed texts. No priority claim.

## Preselected checks

Compare traces by direct powers with an independent character calculation. Test dominance over the clipped response for two-coordinate spins to degree 10,000 and compute whole-group characters including all diagrams of bounded size, holding out $m=7$, degree 13. Tolerance $10^{-9}$. Break the mixer, try a half turn and inspect the three-path opposite wave. A perfect fixed-angle test on one basis state with no mixing would contradict the expected aliasing failure.

For a separate prospective three-path test compare the ordinary mark with the specified opposite pair. Fix 5,000 launches, adverse absolute dark error .002, conditional upper-tail size .025 and independent calibration allowance .025. Require at least .95 power. Include all launches. The larger representation survey is diagnostic.

## Queries

~~~text
1 SU(n) character ratio fixed angle rotation two eigenvalues identity conjugacy random walk standard representation spectral gap Kac walk Rosenthal unitary group character bound
2 site:arxiv.org SU(n) conjugacy class walk unitary groups character ratio largest standard representation fixed angle small rank rotations cutoff
3 site:arxiv.org random rotation through fixed angle Kac walk characters orthogonal group representation spectral gap Rosenthal Hough Jiang normalized character
4 site:arxiv.org quantum symmetry verification SU(2) fixed rotation angle Haar conjugation certify fundamental representation spin dimension controlled interference class function
5 site:arxiv.org normalized character ratios SU(n) compact groups support small spectrum representation bounds fundamental representation fixed angle conjugacy spectral gap unitary defining
6 site:arxiv.org compact simple Lie groups second largest eigenvalue central measures character ratio spectral gap adjoint universal representation conjecture unitary SU(n)
7 site:arxiv.org maximal character ratio compact group "character ratios" unitary SU(n) Larsen Tiep 2026 small support normalized characters
8 site:arxiv.org SU(n) unitary group character ratios exponential bounds random walks Avni Glazer U(n) 2025 2026 high rank
9 site:arxiv.org random quantum state symmetry checking SU(2) rotations spin irreducible verification by random classical rotations projection Fourier transform ancilla
10 site:arxiv.org "Rosenthal" unitary group Kac fixed rotation angle conjugacy character ratio bound U(n) spectral gap normalized Hough citations
11 "character ratios" "SU(n)" compact Lie group "conjugacy class" spectral gap standard representation second eigenvalue Gorodnik Gluck Ragozin pointwise
12 SU(2) characters formula sin normalized rotation irreducible SU(2) character Weyl sin (n+1) lecture notes compact group spin example
13 site:arxiv.org cites "Cut-off phenomenon in the uniform plane Kac walk" compact Lie groups characters Fourier fixed angle 2026 SU(n)
~~~
