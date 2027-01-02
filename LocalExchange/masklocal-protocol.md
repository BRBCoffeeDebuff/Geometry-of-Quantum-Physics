# 77Y · Can one extra random sign remove the need to preserve the pulse shape?

1 January 2027 UTC · [Source 097e6eff](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/097e6effbf4087c57d694418e829eccf75f67a3d) · [Plan](../RESEARCH_PLAN.md)

## Single change

For [77X](randomsum.md) independently reverse every instruction together with probability one half. Each optical switch gets **only its own signed bit**, with neither the output label nor the global reversal flag separately. Allow the switch to transform the local waveform arbitrarily subject to local action and physical isolation, then send its output to the common isometric mixer. Can the direct-payment wave still pass at most three quarters of the interference trials? Is the limit attainable? Compare removing the extra sign and giving each device a copy of the label. Check also whether the switch can discard action before measurement.

## Screen before extending

* [55K](../OpticalStates/lateword.md) already randomizes the starting phase of an affine pattern. One instruction carries no information about the target. See its [screen](../OpticalStates/lateword-protocol.md), [Horvat and Dakić §II](https://arxiv.org/pdf/2003.12114#page=3), [Quantum](https://doi.org/10.22331/q-2021-03-08-404), and [Zhang et al., Eq. 15](https://arxiv.org/pdf/2006.12475), [Quantum](https://doi.org/10.22331/q-2022-02-16-653) on interferometric games and classical carriers. [Acquisition of Delocalized Information, Theorems III.3 and III.5](https://arxiv.org/pdf/2506.11254#page=7), [published](https://doi.org/10.1103/gw7g-s64f), analyzes related fingerprinting inequalities. The strict single-carrier bound of 55K cannot simply be applied to divisible payments. All eight paths may be occupied here.
* [Rosati et al., Eqs. 1–2](https://arxiv.org/pdf/1610.05676#page=2), [PRA](https://doi.org/10.1103/PhysRevA.94.062325), already include common phase multiples of Hadamard words. See [77X's screen](randomsum-protocol.md) for path and phase games, and the receiver for equiangular states. No priority claim for random signs or linear optics. Investigate their consequence for **localized action and residual readings** with unrestricted local changes of mode. Open publications, preprints and indexes only.

## Design

Use all 77X channel, measurement and budget values and the 20% direct choice. One more independent private sign in the check arm. Require after any local switching enough remaining action in the relevant path to cover the 1.04 relative delivery ratio. Test whether a weaker form suffices. Assume an input fixed before the branches, no inter-switch communication and no common mixing that reacts to controls. Allow shared randomness independent of the new choices. For the quantum comparison check the signed and inverted Walsh patterns on the intended envelope, downstream leakage at most .01 conditional on transmission. Retain .03 faults per branch conditional on the past including leakage. Sample 5,000 launches, upper risk .001 and calibration risk .001, target .95 power. Count this separately if both 77X and this are run.

Enumerate all signs at each path, test non-scalar binary operations with an independent optical propagation, attempt a structured counterexample without the extra reversal and with lost energy, and check the sharp witness. If an adverse search fails report that explicitly. Compare a biased extra sign with an independent uniform sign. Numerical tolerance $10^{-9}$ where exact. Seed 77025.

## Search log

~~~text
Hadamard optical code global random sign phase light single path information hiding Walsh BPSK one bit global phase code physical optical receiver leakage
single photon interferometer distributed computation parity oblivious phase encoders random global phase particle path information one bit multiparty random access interferometry
one particle fingerprinting classical wave distributed computation binary phase shifters oracle phase masking global random variable signs single input marginal phase game XOR
site:arxiv.org single photon multipath communication complexity XOR game one particle interferometry Hadamard code which path classical light phase change local inputs distributed computation
site:arxiv.org Hadamard mode receiver codewords opposite global sign Green Machine first order Reed Muller BPSK random global sign phase binary inputs
site:arxiv.org single particle communication game delocalized particle interference classical energy bounds local operations path encodings which way arbitrary quantum channels photon
site:arxiv.org single particle interference information game Bernstein Vazirani multipath phase single bit operation photon parties
site:arxiv.org information locality single particle communication parity multi port arbitrary internal modes interference order Horvat Del Santo Dakić multiple access games
site:arxiv.org local operations phase classical wave particle communication delocalized mass carrier no particle parity optical pulse superposition fingerprinting
site:arxiv.org Hadamard code global random phase sign BPSK complementary codewords passive optics pulse position modulation multi phase randomly reversed
site:arxiv.org random access code parity oblivious distributed phase single particle arbitrary information communicated phase interference oracle
~~~
