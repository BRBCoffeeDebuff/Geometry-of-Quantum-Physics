# 39J · A mixer without advance knowledge of the pulse

29 December 2026 UTC · [Source 2310743](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2310743f72359deb7e4e7b7ea64c4d5b730983aa) · [Full-history escape](turns-proof.md)

## Minimum claim and screen

If the only exact mixing tests are on pulses of zero signed integral, can a causal, initially unpowered device pass every test and also return closed outputs on one steady turn? The mixer may be nonlinear and may choose any final windings, including zero. No exact mean condition on the steady turn. Work in the full-period compact model of 39I. Look for an observable deadline bound and check tightness.

* [Chaffey, Forni and Sepulchre, IEEE TAC](https://doi.org/10.1109/TAC.2023.3234016), [end of §II.A on p. 2](https://arxiv.org/pdf/2107.11272#page=2), express causality as equality under truncation. We require only identical output histories on identical input prefixes, on a restricted domain in which a truncated history may fail closure. [Sarker and Halder, preprint](https://arxiv.org/pdf/2607.09139#page=3), Eqs. (7)–(9) and the cited minimum-energy control literature, give the standard integrator energy to reach a target. We need the nearest allowed winding and time still available. These two ingredients and the integer lattice in [39I](turns-protocol.md) are prior.
* [Perfetto et al., PRB 89 (2014)](https://doi.org/10.1103/PhysRevB.89.201413), [Figs. 3–4 and main text on p. 2](https://arxiv.org/pdf/1405.2660#page=2), resolve separated fractional charge pulses. [Agarwal, PRB 90 (2014)](https://doi.org/10.1103/PhysRevB.90.195403), [Eq. (42)](https://arxiv.org/pdf/1406.7726#page=7), takes a low-frequency scattering limit. A finite window can miss late pulses. Neither paper assumes instantaneous balanced mixing for every zero-integral history and per-record closure at our specified deadline.
* Related project work on [a causal energy comparison](earliest.md) and [two time windows](memory.md). Literature index and web screen across control, signal processing and electronic transport including backward and later indexed records. A Stanford lecture PDF was inaccessible through the index. No priority claim for the comparison.

## Freeze

* Use two signed power-normalized streams on one period, all zero-integral inputs with dimensionless energy at most $A$ and a steady one-turn input at port one. Test per-record output closure and total output energy at most one on the steady drive. Use an orthogonal sum-and-difference mixer on the zero-integral inputs. Record the signed projection of early output along the direction predicted by the ordinary mixer on port one.
* Primary alternative input agrees with the steady one over the first three quarters and returns uniformly to zero integral over the last quarter. Hide the final decision until the switch time. Include in the model the entire end of the period, all resets and pair delays. Seek the maximum permitted early projection under the compact model and least energy cost of exact matching. If a gap remains use a $[0,1]$ clipped projection, midpoint, adverse bias 0.02 each side, sum of error bounds 0.01. One primary decision on the returning pulses. Keep the steady reference and timing checks separate.
* Diagnose $A=1/3,1,2,3,9$, varying energy, a wrong orientation, an unbounded correction, advance information or delayed replay. Compare an independently constrained finite-bin optimization with analytical extrema on common grids to $10^{-8}$. Retain ambiguity about the attainable boundary if the physical realization needs an ideal discontinuity. Distinguish whole-period energy, instantaneous power, statistical causality and the stronger per-record premise. No measurements.

## Search ledger

~~~text
n10101  causal signal extension exact mixing on zero mean inputs impossible bounded energy integer charge preservation memory prefix indistinguishability endpoint constraints time history
n10102  real time finite horizon subtraction DC mean causal filter cannot remove average over record online signal processing lookahead offline zero phase filters subtract constant optimal lower bound
n10103  finite duration energy constrained current pulse quantization flux causality DC response plasmon scattering chiral Luttinger fractionalization zero mode delayed echoes finite length pulse
n10104  causality constraints modulation integral preserve phase winding zero net signal electro-optic coherent pulse passive filter bounded energy remaining time minimal action gap
n10105  causality impossibility finite energy signal exact AC mixing DC charge algorithm actuator winding number exact optimal control worst case energy completing prefix nonanticipating trajectory
n10106  site:arxiv.org time dependent current fractionalization plasmon scattering low frequency transmission DC conservation integer charge current Luttinger liquid Fabry Perot echo zero frequency pulse
n10107  causal operator truncated projection P_t F P_t prefix causality finite horizon L2 input output dissipative passivity theorem van der schaft dissipativity
n10108  minimum energy steering integrator endpoint Cauchy Schwarz controllability Gramian least energy input finite time reference continuous time theorem distance reachability
n10109  causal completion finite horizon integral constraints uncertain input nonanticipative disturbance viability guaranteed terminal state projection energy constrained dynamics online adversarial input prefix bounds
n10110  causal all pass lossless scattering delay zero frequency AC coupling filter voltage unipolar pulses phase integer winding compact electromagnetic wave field bipolar pulses zero area magnitude theorem
n10111  "causal" "truncation" operators definition passivity stability signals L2 truncation nonanticipative finite energy site:arxiv.org
n10112  site:arxiv.org "fractionalization" outgoing charge plasmon reflections time-resolved leviton transmission zero frequency plasmon scattering matrix leads levitons charge conservation
n10113  site:arxiv.org time-resolved fractionalization Tomonaga Luttinger liquid electrical propagation Y junction 2026 finite region Klein currents telegraph
n10114  site:arxiv.org "minimum energy" controllability Gramian minimum energy transfer for linear systems theorem continuous time x(t) energy required integral
n10115  site:arxiv.org "truncation" "causal" "causality" finite gain signal input output system passivity operator truncation equation Definition 2024 2025 2026
n10116  site:arxiv.org finite frequency charge fractionalization scattering matrix DC pulse nonzero integral reflection TLL Luttinger liquid 2026 noninteracting leads charge fractionalization finite length
~~~
