# 82P · What is the best fixed passive receiver for three equally spaced coherent phases?

1 January 2027 UTC · [Source 95e9a7ab](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/95e9a7ab7f9489faeeb4d2f50aa9ad4474a1b5e2) · [Plan](../RESEARCH_PLAN.md)

## Target and originality checkpoint

Use one coherent signal mode with mean number $\mu$ and three possible phases separated by one third of a turn. Provide auxiliary coherent modes of total mean number at most $R$ with a stable relative phase. Allow arbitrary static passive interference with vacuum ports followed by independent direct number measurements, retaining all results. No change of mixing in response to counts. Minimize mean and worst-pair classical root fidelities as in [82O](sharedtriple.md). Include the possibility of randomizing the fixed receiver independently of the label. Can it match the unrestricted optimum?

* [Van Enk, §III C Eq. (7)](https://arxiv.org/pdf/quant-ph/0207138#page=2), [published](https://doi.org/10.1103/PhysRevA.66.042313), divides the signal into three, testing one phase per branch. The two-click probability is already known. His subsequent adaptive protocol also matters if the static restriction is relaxed. [Sidhu et al., Fig. 8 and Eq. (71)](https://arxiv.org/pdf/2109.00008#page=13), [published](https://doi.org/10.22331/q-2023-05-31-1025), optimizes the linear unambiguous discrimination problem. [Izumi et al., Fig. 1](https://arxiv.org/pdf/1208.1815#page=3), [published](https://doi.org/10.1103/PhysRevA.86.042328), uses displacement for three-phase minimum error. These are prior receivers or related criteria.
* [Lo and Bloch, Theorem IV.1](https://arxiv.org/pdf/2501.16218#page=5), [ISIT 2025](https://doi.org/10.1109/ISIT63088.2025.11195351), treats asymptotic error exponents under controls with energy and amplitude constraints. [Katz, Samorodnitsky and Kochman, §I](https://arxiv.org/pdf/2311.02366#page=3), [published](https://doi.org/10.1109/TIT.2023.3333414), treats the binary Bhattacharyya objective and Dolinar-type measurements. [Leskelä, Theorem 5.3](https://arxiv.org/pdf/2404.00294#page=13) gives the Poisson affinity formula.
* The unresolved comparison is an exact **three-pair finite-energy** bound on all fixed passive networks for this overlap objective and the difference from the best general measurement. Search covered phase elimination, information geometry, coherent references, strong local oscillators, multiport devices, laser communications and later work citing the optical receiver protocols. Several proceedings and books accessible only via abstracts and preprints. No priority inference.

## Registered comparisons

Use the squared differences of the three radii at each port. Bound their sum by the range and by both the signal and reference contributions. Test the candidate $\exp[-\min(\mu,R)]$ and try to attain it with a unitary network and finite auxiliary energy. Compare ordinary coherent photodetection to the same classical field with conditionally independent Poisson detection. Examine missed ports, on/off readout, double clicks and no clicks, a phase shift, inefficiency, dark noise, and absence of a relative phase reference.

Independently compose the output fields with an explicit unitary, enumerate full counts and on/off patterns, and compare with the candidate to $10^{-9}$ in ideal cases. Hold out $R<\mu$, random passive networks of several sizes, zero input, the three-state threshold and very bright input. Distinguish search evidence from a uniform bound. Log every sensitivity test.

For one implementation diagnostic use $\mu=R=0.25$, efficiency 0.90, baseline independent Poisson dark mean 0.001 per detector per active gate and a common reference phase error of either zero or 0.20 radians. Count firing of the port expected dark for each commanded input on every gate. Use one-sided size and miss probability 1%, midpoint cutoff with absolute error allowance 0.0005 per rate. Give a precision estimate, compare exact binomial risks, retain all patterns and specify how rate calibration and gate recovery affect interpretation.

## Search log

~~~text
coherent states ternary PSK displacement receiver Bhattacharyya coefficient minimum fidelity optimal passive photon counting nulling Kennedy
ternary coherent state discrimination passive interferometer linear optics photon counting receiver phase-shift keying Kennedy average fidelity Chernoff bound
unambiguous state exclusion elimination three symmetric coherent states displacement beam splitter click detector 120 degrees optimal coherent reference
three symmetric coherent states linear optics unambiguous discrimination Kennedy phase nulls split three outputs coherent state elimination click reference energy
Hellinger distance coherent states optical receiver linear optics displaced photon counting pairwise distances bounds phase retrieval phaseless frame
classical fidelity photon counting receiver energy allocation coherent states nulling trine displaced Alice QPSK Hellinger optimal measurement
average classical Bhattacharyya coefficient three coherent states Gaussian passive detection PSK receiver optical nulling
site:arxiv.org optimal receiver passive optical linear interferometry displacement photodetection M-ary phase shift keying error exponent photon efficiency
site:arxiv.org "state elimination" "coherent states" split pulse null measurement photodetection quantum digital signatures
site:arxiv.org "unambiguous state discrimination" coherent states linear optics phase symmetric Hadamard phase-shift keying matrix receiver
three-phase interferometer classical 3x3 coupler homodyne phase measurement displacement nulling photon numbers wave
site:arxiv.org linear optics coherent ancilla phase estimation intensity measurement three state PSK receiver constraints interference photon counting
site:arxiv.org "Linear optics and photodetection achieve" unambiguous coherent-state discrimination 1025 Raynal Guha
site:arxiv.org "phase elimination" 3 coherent states linear optics "van Enk" single copies eliminate click
site:arxiv.org "Displacement receiver for phase-shift-keyed" 3PSK feedforward 2012 optimal
site:arxiv.org "3PSK" receiver beam splitting displacement direct detection error bound feedback free photon counting
site:arxiv.org "ternary" optimal unambiguous state discrimination general linear optical circuits coherent states generalized receiver 2026 reference
site:arxiv.org Chernoff exponent "non-adaptive" coherent states phase coded quantum receiver testing hypotheses 2026
"3PSK" "Bhattacharyya" phase receiver fidelity optimal measurement Kennedy nulling photon counting
"Bhattacharyya" "displacement receiver" coherent communication trine classical Chernoff exponent photon counting
site:arxiv.org "Bhattacharyya" coherent states phase discrimination receiver Dolinar adaptive Poisson process Hellinger
site:arxiv.org "linear" passive coherent phase shift keying receivers information exponent displaced photon "feedback" lower bound 2025 2026
"phase reference" "finite" "coherent states" BPSK PSK optimal unambiguous discrimination weak reference field phase ternary beam splitter
finite reference energy three phase coherent states accessible information phase sensitive photon counting 3PSK interference distinguishability
"tritter" ternary coherent states displacement receiver discrimination coherent reference Fourier circuit photon counting PSK
optical phase ruler amplitude coherent signal discrimination coherent states "reference" quantum limited ternary phase alphabet 3PSK
optical communication non-adaptive receivers error exponent multiple hypotheses "open-loop" coherent modulation photodetection discrimination 2025
site:arxiv.org "open-loop" coherent receivers phase modulation photon counting error exponent controlled sensing conditional Poisson channels multi hypothesis
site:arxiv.org Hellinger Bhattacharyya optimal coherent optical detection discrimination photon counting three hypotheses finite reference energy source unknown phase
site:arxiv.org unambiguous discrimination phase encoded coherent states equal reference intensity beam splitting three phase Gaussian restrictions passive letters
"Active Hypothesis Testing for Quantum Detection of Phase-Shift Keying Coherent States" Lo Bloch DOI 2026
site:arxiv.org Yun Feng Lo Bloch PSK optimal adaptive detection phase shift optical receiver "Poisson" error exponent 2026
"Bhattacharyya" "phase-shift keying" optimal passive discrimination coherent multiple guesses photon-counting 3psk prior references
"phase elimination" "three" "coherent states" optimal feedback tritter finite energy reference 2026
"Optimal Discrimination Between Two Pure States and Dolinar-Type Coherent-State Detection" doi
~~~
