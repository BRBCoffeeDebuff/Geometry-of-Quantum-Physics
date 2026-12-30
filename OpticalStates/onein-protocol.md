# 48O · Can two yes/no counters at one exit certify the input?

30 December 2026 UTC · [Source 4689d66](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4689d66a5d8f5ada0a6ad72a42668b529d3708f2) · [Plan](../RESEARCH_PLAN.md)

## Scope

[48N](slotphase-proof.md) assumes number resolution through the alarm level. Place a balanced beam splitter and two equal yes/no counters at just one exit, all other inputs vacant. Retain both end times. Record $q$ for any click, $r$ for both, per launch. Each photon reaching a counter registers independently with probability $\eta$ in $(0,1]$. Ask for the sharp coefficient on coincidences in an affine lower bound on the probability of exactly one **before** the interferometer, normalized to be exact on vacuum and one. Allow arbitrary lengths, internal labels and high numbers. Include a one-label restriction. The source is independent of the random settings.

## Priority check and simpler alternatives

* [Sekatski et al., Quantum 6, 875 (2022)](https://doi.org/10.22331/q-2022-12-13-875), §§3.1–3.2, [Eq. (23)](https://arxiv.org/pdf/2112.11370#page=5) and Appendix B cover total photon number in arbitrary modes with the same splitter on all modes. [Kumazawa et al., Optics Express 27 (2019)](https://doi.org/10.1364/OE.27.005297), [Thm. 1, Eqs. (3)–(7)](https://arxiv.org/pdf/1710.00457#page=2), bound number weights from coincidence vectors. Apply the standard model directly at the exit. In a source laboratory with direct access to the input, put the splitter there. That is simpler.
* [Grangier et al., Eq. (7), Fig. 2 and earlier review](../PhaseRouting/FollowUp/literature.md), [earlier project comparison](../Absorption/triple-proof.md), [random temporal links](slotphase-protocol.md). The distinction here is a hidden **preceding** network. Every single wave has mean transmission one half after randomization. The transmission fluctuates jointly for photons of the same launch. Check the error made by replacing this with independent thinning. Consulted indexed results and selected preprints including subsequent benchmarks. Citation coverage partial. No priority claim.

## Tests before calculation

Primary design uses independent three-valued phases per link. Try to prove the coincidence penalty using only the one-body and two-body guarantees, then try to break it with coherent higher occupations. Test two, three and four photons, at least three input times, efficiencies .2, .9 and 1, including unrestricted time tensors and symmetric ones. Check against a direct map into no-click subspaces within $10^{-8}$. Controls include fixed phases, missed end times, naive mean transmission and unobserved labels. Compare a classical random wave with independent Poisson counters at the same splitter.

For an illustrative single decision, challenge input weight at most .80 at $\eta=.90$, .0005 absolute residual bias on each rate, independent trials, one-sided overall risk .01. Design for .90 one, .01 adverse pair and .09 vacuum with at least .99 power under those bounds. No postselection or estimation of parameters from test trials.

## Queries

~~~text
1 quantum optical single photon weight from detector coincidences HBT 2112.11370 arbitrary modes imperfect detector lower bound test exact one photon
2 site:arxiv.org single photon probability from statistics lossy multimode Hanbury Brown Twiss autocorrelation bound input one photon efficiency source
3 site:arxiv.org single photon fidelity threshold detection random phase delay interferometer HBT multiphoton statistics characterization bound
4 site:arxiv.org decoy state photon number bound source monitoring fluctuating attenuation single photon detector optimize transmittance photon statistics
5 site:arxiv.org photon number probabilities tight bounds zero click probabilities attenuation 1710.00457 coincidence calibration HBT
6 site:arxiv.org 'Benchmarking single-photon sources' single photon weight single detector 2025 2026 lower bounds imperfect efficiency arbitrary multimode inputs
7 site:arxiv.org temporal phase masks randomization multimode-dependent losses characterization source photon statistics single photon measurement probability lower bound very low efficiency autocorrelation
8 site:arxiv.org single photon source characterization multiphoton fraction lossy channel HBT detector decoy lower bound variable attenuator no click probabilities Hanbury brown twiss exact
9 site:arxiv.org 'Rigorous calibration method' single-photon probability sources threshold detectors correlations 2025 2026
10 site:arxiv.org lower bound single photon weight multimode input untrusted loss spatial efficiency mismatched threshold detectors randomization HBT double clicks variable efficiency measurement squashing
11 site:arxiv.org emission single photon probability autocorrelation multimode frequency dependent transmission loss fluctuating attenuation phase photon counting threshold detectors 2025 2026
12 site:arxiv.org certify single photon weight upper bounds lower bounds with known efficiency singles coincidences g2 Hanbury Brown Twiss statistics
~~~
