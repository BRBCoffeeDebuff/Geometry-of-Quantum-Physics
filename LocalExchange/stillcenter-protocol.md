# 74P · Can a short pulse put the branches in exactly the right order?

1 January 2027 UTC · [Source 4cbbac48](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4cbbac48247d97d1c9291b6758006f1b1f8b50a2) · [Plan](../RESEARCH_PLAN.md)

## Screen the smallest change

[74N](gaincurve.md) and [74O](localcopies.md) exclude the full deposit record as a fixed unknown-state quantum measurement in the stated settings. Test only the label from the largest amount. Start with the original sweep. Compare with a single fixed center at the original starting frequency, no frequency sweep, constant equal links and no reversal. Keep the gains as programmed inputs and keep the same detuning map. Ask if the winner is encoded exactly at a finite time, and what comparison accuracy this costs.

* The label rule is prior. [Kadri, §§II and IV](https://arxiv.org/pdf/2612.10051), December 2026 preprint, and [Oliynyk, Eq. (4.10)](https://arxiv.org/pdf/quant-ph/0504019#page=10) already give the selector or equivalent regions. Do not re-establish its statistics. [Note 12](../PhaseRouting/README.md) transports nearly all the action under slow evolution for each fixed unique minimum. [Note 15](../PhaseRouting/FollowUp/audit.md) explains why continuous deposits are a different objective from choosing a discrete label.
* [Facchi, Ligabò and Lonigro, §2, Eqs. (9)–(11)](https://arxiv.org/pdf/1910.05957#page=5), [JMP](https://doi.org/10.1063/5.0013032), give exactly the constant star Hamiltonian in the one-excitation sector on a finite discrete mode space. [Rangelov, Piilo and Vitanov, Eqs. (2)–(4)](https://arxiv.org/pdf/1010.1280#page=2), [PRA](https://doi.org/10.1103/PhysRevA.72.053404), treat the related finite crossing of two parallel levels and an inclined one. Their ordering concerns transitions between parallel levels. We launch at the center and compare *simultaneous outgoing populations*. Weak-pulse Fourier selectivity is standard. A prescribed undepleted center would leave out the back-action of every other branch.
* Searched crossing models, pulse spectroscopy, star graphs, exact emission dynamics, analog comparison and later related work. Selected accessible texts and index entries only. No priority claim. The remaining question is a strict inequality conditional on the coupled solution, uniform right up to a tie.

## Fix the tests

1. First retain the original smooth pulse for binary .70 and .02 at durations 1, 8, 16, 32, 128. Seek a sign error on an explicit interior input, then verify with step refinement and the integer solver if needed. One error refutes a universal ranking claim. No failure on a grid proves the claim. Compare fixed center $-.2$, duration one, constant branch links $.4/\sqrt m$, branch detunings in $[0,1]$. Try the full ordering for arbitrary finite $m$ with feedback. Test zero coupling, equal scores, center above the band, unequal couplings, longer pulses and close scores. Reject a quantitative comparison for a violation above $10^{-10}$ at resolved gaps.
2. Solve independently by real symmetric eigendecomposition and adaptive complex propagation. Target agreement $10^{-8}$, refine midpoint inputs 512 to 8192 separately. Include independent random held-out frequency vectors for 3, 4, 8 and 16 arms. Calculate both occupations and total action moved. No rounding in the dynamics. Report how the unresolved fraction scales with bounded additive error in a binary comparison. Seed 74016.
3. Sole prospective scalar contrast for a programmed oscillator, binary $p=.70,x=.35,T=1$ at the fixed center. Bounded independent noisy signed differences in $[-1,1]$ with known systematic bias at most .0001. Use the best rigorous lower margin from the proof for a .001 one-sided Hoeffding test. If vacuous record it. Include a nominal full dynamics numerical design and 20,000 synthetic repetitions. Keep missed events. A passive single-excitation quantum network has the same conditional mean intensities, and a single count cannot read both means or enact the comparison.

## Search log

~~~text
frequency discrimination Rabi transitions "two detunings" one pulse V three level atom compare relative excitation populations monotone detuning short pulse theorem
star Hamiltonian ordering transition probabilities central state multiple detuning equal coupling continuous time quantum walks complete graph disorder monotone resonances
frequency comparator insensitivity equality V-type three level off resonance square pulse population inversion ratios bright dark levels one near resonance selective coherent excitation
"Demkov-Osherov" "finite" asymmetric population counterintuitive transition probabilities order swept crossings bow tie multistate dynamics
"finite" "Landau-Zener" model parallel levels ordering transition probabilities oscillations energy splittings Demkov Osherov short time
"V-system" analytic exact solutions two detunings "pulse" atomic populations short pulse ordering bright dark detunings
"Born rule" "minimum" adjustment Kadri detector amplitudes selection deterministic race quantum projection oscillator thresholds measurement time
"quantum" "winner-take-all" coherent detector resonance oscillator frequency comparator classification fastest off resonant wave amplitude probability analog
sinc squared response monotonic decreasing frequency detuning first lobe square pulse Rabi spectroscopy excitation short time Fourier golden rule
ordering "state transfer" time independent Hamiltonian graph star detuning monotonicity population maximum neighboring vertex short time theorem
"finite duration" "Demkov-Osherov" Rangelov Vitanov counterintuitive transitions quasidegeneracy arxiv transition probabilities
"monotonicity" "two-level" "transition probability" off-resonance detuning exact finite pulse Fourier excitation profile sinc square spectra atom
"V-type" "population dynamics" doublet three-level system equal coupling near-degenerate populations coherent excitation off-resonant rectangular pulses ground resonant
"star" arrowhead matrices transition amplitude central spin single excitation survival detuned modes probability analytic Hamiltonian reservoir Fourier quantum dynamics arxiv
single excitation "survival amplitude" probability modes central atom Fourier transition probability decay exact Weisskopf Wigner equation excited amplitude convolution arxiv
excited state atom population spectrum exact backaction field photon amplitude detuning integral excited state amplitude central oscillator Fano Anderson Hamiltonian
frequency ordering "monotone" "resonance curve" population excitation weak Fourier detuning spectroscopy first zero Rabi excitation theorem
"quantum speed limit" "survival probability" state Mandelstam Tamm initial energy variance bound Fleming steady Hamiltonian first derivative phase
"Fixing quantum measurement outcomes" Kadri comments preprint 2026 2612.10051 selector open problems
"comparison" metastability regenerative comparator resolution time logarithmic initial imbalance finite noise thermal fluctuations latched bit physical analog decision measurement
"time" "Fourier" "spontaneous emission" "amplitude" mode c_k(t) exact equation vacuum Weisskopf Wigner arxiv sum modes excited amplitude integral
"one-excitation" "bath" central state star detuned oscillator amplitude bath modes solution Volterra equation single excitation Friedrichs Lee model Lonigro
"detuning" "first-order perturbation theory" oscillator Rabi transition probability spectroscopy Fourier transform weak field lecture line shape
"monotone" quantum star network population "detuning" response order excitation conditional monotonic transition probability three modes short pulse spectrum
"Kinniment" metastability exponential resolution comparator inequality logarithmic time threshold noise unresolved differential signal physical analog timing
"exact" symmetric V-system nearly degenerate detunings arbitrary pulse shape transition probabilities driven three-level system Rangelov Vitanov general bright dark  finite
"amplitudes" "single-excitation sector" collective decay Friedrichs model spontaneous emitted photon spectrum mode integral equations arxiv
site:arxiv.org multilevel amplitude damping model Lonigro Friedrichs excited states one excitation boson bath time evolution integral parameter eq
"emission spectrum" "excited-state amplitude" reservoir electromagnetic field state amplitude non-Markovian exact integral single photon spontaneous emission arxiv
"excitation profile" pulsed two state transitions weak fields detuning fourier transform Vitanov transition probability finite pulse arxiv
~~~
