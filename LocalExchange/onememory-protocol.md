# 91X · Can a binary receiver keep only one optical mode between any number of deadlines?

2 January 2027 UTC · [Source bb6b512c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bb6b512cba79cf47c8a00ee4696f894095630080) · [Plan](../RESEARCH_PLAN.md)

## How much has to survive between readings?

Two known pure single-excitation waves, equal priors, no extra tag. Keep [91W's](payonce.md) load, unrestricted local processing, vacuum silence and positively weighted squared errors. Seek an exact reduction involving only the two arrived waveforms at each date. Can a receiver hold just one coherent optical mode between dates and still minimize total error? Count switching, processing, gates, power and classical records separately. Test whether this forces a common nonzero amount.

* [Chefles, Jozsa and Winter, Theorem 3, Eq. (7)](https://arxiv.org/pdf/quant-ph/0307227#page=6) is the multi-outcome Gram-matrix criterion. [Blume-Kohout, Croke and Zwolak, Scientific Reports 3, 1800 (2013)](https://doi.org/10.1038/srep01800), [Fig. 1 and discussion of Schmidt rank](https://arxiv.org/pdf/1201.6625#page=2) compress quantum information for a final joint measurement. Their general bound for a family of matrix product states depends on both the number of alternatives and bond dimension. A final-only task can retain the full span. Here record times are prescribed, coherence spans unreceived bins, and each load increase is irreversible.
* Compare [sequential bipartite detection, introduction](https://arxiv.org/pdf/1704.01409#page=1) with classical communication and [repeated copies](https://arxiv.org/abs/2011.10773). Use [published binary squared loss, Theorem 2 and Proposition 3](firstamount-protocol.md) as prior. [Temporal mode sorting, Optics Express 33, 5577–5586 (2025)](https://doi.org/10.1364/OE.544206) demonstrates programmable single-photon mode sorting. It supplies no ideal memory or load. Searches of indexed literature and manuscripts including later work found related storage, decision and discrimination tasks. No exhaustive forward citation index or priority claim.

## Fixed tests

Use $n$ common early slots carrying half the total probability, then one last slot with opposite signs and probability half. Compare waiting, earliest consumption, splitting a constant fraction of every early arrival and a freely retimed extraction with identical total early probability. Include mixed schedules and a deliberately dephased memory. Compare passive mode processing plus number detection to ordinary quantum instruments, and to a classical observer granted both complex amplitudes. Keep the source probabilities, clock, load scale and work supply fixed.

* Main case $n=8$, uniform early intensity and cost weights summing to one, terminal weight $9/32$. Compare a constant half tap with freely timed use of the same early mass. Search over all feasible prefix masses independently, then propagate the actual two-mode optical transformations with posterior amounts. Check against a continuous limit, refine the grid independently, hold out random phases, irregular slot intensities and weights, and terminal weights above one. Include a generic complex pair and a test of slack in both stored directions. Identity tolerance $10^{-8}$, objective tolerance $10^{-7}$, seed 91024.
* One prospective directional comparison of the two schedules at 200000 independent fair launches per arm. Record every scheduled load amount, silence, multiple gates and recovery. Bound the difference of mean weighted losses using two Hoeffding allowances, each at .0025, and .001 independent systematic allowance per arm. Reject equal or worse performance for the retimed arm if its upper cost is below the constant tap's lower cost. Treat missing trials adversely on each arm. Forecast record loss and calibrate actual tap timing, pulse weights, false triggers, visibility, detector response, relative phase and meter units independently. All other settings are numerical checks.

## Search log

~~~text
site:arxiv.org optimal stopping decision quantum state estimation delay waiting loss time bins Bayes quantum receiver single photon
site:arxiv.org memory efficient binary sequential measurements state discrimination Blume Kohout coherent measurement quantum memory dimensionality
site:arxiv.org arbitrary measurements temporal modes time bins online storage single optical memory photon unitary pulse sorter quantum memory
site:arxiv.org temporal mode resolving photodetection time-dependent coupling photon temporal shape quantum state discrimination filter single photon phase time bin storage
quantum online decision stopping state discrimination prices delay finite horizon sequential quantum measurement single photon time bins coherent Bayes cost
site:arxiv.org gram matrix multiple probabilistic transformations pure states quantum chefles jozsa winter matrix criterion theorem
"Ideal state discrimination" "quantum memory" subsequent optimal sequential measurement tensor network state discrimination memory single copy time
"On the existence of physical transformations" "Gram" beam splitters quantum state discrimination Chefles multiple probabilistic quantum transformations protocols
quantum optimal stopping decision time penalty quantum waveform discriminating temporal modes adaptive photodetection Helstrom online sequential quantum hypothesis testing cost early decision single copy
"time-bin" "single photon" delay cost optimal sequential measurements single excitation detection time coherent memory online decision pulse shape quantum optimal stopping
Blume Kohout Croke Zwolak quantum compression sequential measurement bond dimension optimal hypothesis testing 2024 2025 sequential discrimination memory cost tensor networks generalizations arxiv coherent measurement
site:arxiv.org adaptive discrimination quantum sequential measurements matrix product states Blume-Kohout Croke Zwolak memory cost measurement compression 2025 2026
doi "Ideal state discrimination" Blume-Kohout Croke Zwolak Phys Rev A
doi Chefles Jozsa winter on existence physical transformations families quantum states
"Programmable time-frequency mode-sorting of single photons" doi publication pulse gate
~~~
