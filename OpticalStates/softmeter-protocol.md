# 47Q · How should a wave change when the reader is noisy?

30 December 2026 UTC · [Source 7a51871](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7a51871a1955367ac89a845914d138d7d75dbead) · [Plan](../RESEARCH_PLAN.md)

## Question and originality screen

Use the [47P comparison](wavecall.md) with fixed shift, excitation limit and independent additive Gaussian blur. Find the minimum wrong-sign probability for the specified zero threshold among **all** one-mode seeds. Separate this from optimizing arbitrary decision regions, changing the shift, or allowing a different measurement. Check how an equality of constrained optima depends on those distinctions.

* [Chesi, Olivares and Paris](https://doi.org/10.1103/PhysRevA.97.032315), [Eqs. (8), (16)–(17), Fig. 1 and discussion](https://arxiv.org/pdf/1710.09577#page=3) optimize displaced squeezed communication and consider phase noise. [Walsh et al.](https://arxiv.org/pdf/2510.20096#page=2), preprint consulted, Eq. (7) gives the homodyne tail in signal to noise units. [Takeoka and Sasaki](https://doi.org/10.1103/PhysRevA.78.022320) optimize a receiver class with coherent signals. These are different restrictions.
* [Busch, Lahti and Werner](https://doi.org/10.1063/1.4871444), [Eqs. (33)–(34) and ground energy argument](https://arxiv.org/pdf/1312.4392#page=13) show how ground states expose preparation uncertainty bounds. The spectral optimization method is established. [Finite-energy grid work](https://arxiv.org/abs/2612.18141) considers adjacent cells in displacement inference. An energy constraint need not force Gaussian probes.
* Target the specific noisy sign loss and the ideal-reader limit at and below the budget for an exact record. Search limited to indexed papers, citation context and accessible extracts. No priority claim.

## Fixed comparison and ways to fail

Use $d=2,\sigma=.2$, fair signs, seed budget the Dirichlet value in 47P. Standard quantum position probabilities plus classical normal noise, identical to a classical draw from the same wave intensity followed by a shift and blur. Compare the best squeezed Gaussian, the confined wave and the optimized seed at that budget. Try to disprove a strict advantage with an independent continuum solver, refine mesh and spatial cutoff separately, check agreement to $10^{-6}$ in risk. Test $\sigma=.1,.4$ and $d=1,3$ separately, including subcritical cases, without fitting to them. Use one primary blind design, .002 absolute systematic allowance, .01 risks, also report .0001 for future planning if needed. Keep noise mismatch as a broken control. Explore alternatives to threshold only if clearly separated from the proof.

## Queries

~~~text
1 optimal finite energy non Gaussian seed binary displacement detection homodyne minimizing error probability squeezed binary phase shift keying optimum waveform
2 site:arxiv.org optimized non Gaussian probe discrimination weak displacement sign detection homodyne coherent shift binary position photon number optimal state receiver
3 site:arxiv.org bosonic channel homodyne discrimination BER optimization homodyne squeezed BPSK Schrödinger ground state non-Gaussian minimum Gaussian noise
4 site:arxiv.org quantum binary communication variational optimization optimal states signals homodyne BER photon energy non Gaussian state binary signals
5 site:arxiv.org optimal displacement sensing energy constrained probe position quadrature homodyne variational ground state Fisher information global estimation
6 site:arxiv.org optimum quantum probe discrimination displacement operators energy budget variational eigenvalue problem minimax Lagrange multiplier
7 site:arxiv.org quantum state optimal concentration probability interval energy bound Schrödinger oscillator minimum error Lagrange convex dual uncertainty preparation oscillator
8 site:arxiv.org Gaussian signaling optimal homodyne receiver arbitrary quantum states optimization non-Gaussian binary PSK squeezing threshold energy loss 2026
9 site:arxiv.org "homodyne" "non-Gaussian" BPSK squeezed amplitude binary optical communication photon added subtracted state optimized error probability
10 site:arxiv.org Werner uncertainty boundary ground state energy convex uncertainty diagram observable moments joint numerical range Schrödinger operator eigenvalue ground
11 site:arxiv.org finite energy GKP state optimal variational error correction optimizer ground state support displacement noise oscillator Gaussian
~~~
