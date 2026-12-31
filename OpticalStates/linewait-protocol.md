# 41J · Can finite delay prepare the exact traveling wave?

29 December 2026 UTC · [Source 16105ce](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/16105ce6a8a033e8473c1e661a3dbceb69bf19bd) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Use the Lorentzian pair of [41A](onepole-proof.md) on the open line and the bounded-span passive network of [41I](halftime-proof.md). Test the squared projection onto one matched neutral density quantum in a specified channel with everything else in the reference. Vary the common arrival time. This is stronger than detecting one count while ignoring unobserved excitations. Seek an impossibility at finite span and the order of the error at long delay.

* [Minimal-excitation states for electron quantum optics using levitons, Nature](https://doi.org/10.1038/nature12713), [the leviton review](https://arxiv.org/pdf/1610.04354#page=4) and [the quantum signal-processing discussion, Eq. (6)](https://arxiv.org/pdf/1610.02086#page=4) supply continuous excitations and two-arm interference. [41B §2](wavecount-proof.md) identifies the matched one-boson amplitude as a function of the **sum** of the positive electron and vacancy energies. That identity fixes the target. The charged sectors are orthogonal to it.
* [Nielsen, generalized Jackson filters, pp. 12–13](https://people.math.aau.dk/~mnielsen/reprints/qmf.pdf#page=12) uses positive trigonometric kernels to approximate an ideal filter. [Polynomial spectral factorization, Theorem 1](https://arxiv.org/pdf/1011.3777#page=1) supplies a finite factor for a positive squared modulus. [Haah, Theorem 2](https://arxiv.org/pdf/1806.10236#page=4) factors unitary Laurent polynomials with a parity condition. Our use of delay polynomials will include a direct factorization argument. These constructions and classical bandlimited approximation of a sign change are prior work.
* Compare [entire approximations of truncated and odd functions](https://arxiv.org/abs/1309.1527) for neighboring scalar problems. The observable here is a product of two coherent, exponentially weighted amplitudes constrained by the same unitary. Sharp constants from scalar approximation do not transfer automatically.
* Access includes public manuscripts, abstracts and selected journal articles. Searches covered continuous chiral transport, electron-hole separation, quantum signal processing, finite filters, Jackson and Fejér kernels, extremal entire functions and quantum optical emission. These searches do not establish priority.

## Frozen comparison

1. Compare a translated matched single, all neutral one-wave states and an isolated click. Test the zero-delay and long-delay limits. State exactly where the physical gap was used. Try the ring's two-path design first at center arrival, then a lossless finite filter approximating the division into positive and negative frequencies. State whether only an upper bound or a matching asymptotic order is proved.
2. Set pulse width $\tau=1$ in the computation. Compare a time-delay coefficient calculation against direct spectral integration and check exact unitary completion numerically with a separately refined frequency mesh. Include unequal widths or phases, an unphysical sharp step and a short filter, use $10^{-7}$ absolute tolerance for the high-resolution tests and retain coarse failures. Use filter degree indexed by $n=2,4,\dots,1024$ in powers of two, tap spacing $\tau/\sqrt n$. Treat large ideal networks as mathematical designs.
3. If a useful gap survives compare every span at most $4\tau$ to the constructive lower bound at $n=1024$ for the matched projection. Use .02 independently bounded absolute bias per alternative and a midpoint Hoeffding test with size and miss at most .01. If the projector or memory precision is impractical, explain it. No inference from accepting one ordinary threshold click.

## Queries

~~~text
1 leviton electron hole single photon conversion neutral density bosonization exact wave packet energy filter fermion hole positive negative energies minimal excitations Hardy space chiral quantum optics
2 energy filter separating electrons holes Fermi sea levitons electron-hole separation quantum Hall quantum optics ideal step scattering matrix continuous energy zero frequency no go
3 frequency selective exact compact time support FIR filter bank approximating sharp discontinuity sign function causal unitary delay amplitude Hardy electron hole separation
4 quantum signal processing paraunitary Laurent polynomials approximate step function amplitude sign real part odd matrix elements Fejer Riesz spectral factorization lossless 2 channels delay unitary
5 electron quantum optics single electron hole leviton neutral excitations sine drive Levitov bosonization real time radiation single boson sum energy
6 fermionic electron hole same energy converter ideal electron hole pair photon source quantum Hall edge exact bosonic single photon frequency filtering deterministic emission
7 Fejer kernel Jackson convolution squared kernel error L1 sign function approximation trigonometric polynomials rate Jackson theorem periodic sign function Fejer Riesz filter banks
8 unitary completion bounded real trigonometric polynomials Laurent polynomials quantum signal processing Haah synthesis functions approximate sign threshold theorem
9 singlet photon mode bosonic excitation chiral fermion current bosonization atom leviton electron hole pairs exponential temporal mode delay filter
10 minimum error frequency discrimination bandlimited entire functions sign function approximation L1 integrated error Beurling Selberg uncertainty principle quantum signal processing polynomials
~~~
