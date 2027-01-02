# 87P · Does slow transfer still act like a source after many repetitions?

2 January 2027 UTC · [Source 8bb7cf79](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8bb7cf7972332d62309ee233d61dfbd2307b10ee) · [Plan](../RESEARCH_PLAN.md)

## Prior work and remaining comparison

Take the two intensity patterns in [87O](twopatterns.md), a single central start, constant common half-turn, fixed propagator and unlimited mathematical rotor coordinates. For a finite test budget enough positive action in each store. Determine the mean signed action per repetition, possible exchange between detectors, and the order of the slow-sweep and long-record limits. Do not assume a fresh central wave or independent repetitions.

* [Boyer, Brassard, Høyer and Tapp, Lemma 2](https://arxiv.org/pdf/quant-ph/9605034#page=3), [Fortschritte der Physik](https://doi.org/10.1002/%28SICI%291521-3978%28199806%2946%3A4/5%3C493%3A%3AAID-PROP493%3E3.0.CO%3B2-P), already sum the odd sine squares for randomly many iterations. [Privitera et al., Eq. (4)](https://arxiv.org/pdf/1709.08457#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.120.106601), distinguish long-time charge from a single cycle using Floquet occupations in a band pump. [Hiller et al., p. 1](https://arxiv.org/pdf/0708.4304#page=1), [EPL](https://doi.org/10.1209/0295-5075/82/40006), explicitly seek a circulating current in a closed stirring device.
* [Leghtas et al., Theorem 3](https://arxiv.org/pdf/1012.5429#page=12), [J. Phys. B](https://doi.org/10.1088/0953-4075/44/15/154017), design population permutations in a ladder. For our star use [Jansen et al., Theorem 3](https://arxiv.org/pdf/quant-ph/0603175#page=4), [JMP](https://doi.org/10.1063/1.2798382), on each isolated extremum. [Mityagin, Proposition 0](https://arxiv.org/pdf/1512.07276), [Mat. Zametki](https://doi.org/10.4213/mzm12620), controls exceptional parameters when nonidentity has been verified.
* These are established mechanisms. Compare the odd and even occupations of the two **different** profiles of the prescribed rotor protocol. Retain all exceptional cases and quantify how long an observation is needed. Searches cover later work, closed pumps, mixing of walks, adiabatic permutations and multiple crossings. Public text or abstracts only, no exhaustive citation index or claim of priority.

## Planned checks

Primary $p=.70,X=.10,T=32$, 256 coherent cycles. Independently bound the distance of each finite average to its long mean from first and reverse intensities. Use the bound plus .002 per normalized mean and .002 on each calibrated long prediction. Flag rejection on port 1. Budget all errors at the level of these summaries, with simultaneous coverage. Compare recentering and no phase, two analytically soluble limits, opposite ordering of scores, exact ties, short sweeps and $T=64,128,256,512$. Include 4,096 cycles to probe delayed convergence, count no cycles as independent trials. Full matrix evolution against a finite trigonometric sum, tolerance $10^{-6}$, and time slicing against ODE on single-pass probabilities, target $10^{-5}$ refined. Preserve ill-conditioned near-perfect cases.

## Search log

~~~text
site:arxiv.org "pumped charge" long time average Floquet diagonal ensemble occupation weights multiple cycles isolated coherent pump
site:arxiv.org nonadiabatic Thouless pumping diagonal ensemble initial state pumping Floquet mode population finite time noncommuting limits
site:arxiv.org "quantum stirring" integrated current adiabatic cyclic quantum pump closed graph atom trimer pumping two paths
site:arxiv.org repeated Grover time averaged probability hitting time limiting distribution sin squared 1/2 quantum walks random iterations
site:arxiv.org product two reflections quantum walk infinite-time average amplitudes alternating transfer rank one Grover law randomized iterations
site:arxiv.org "pumped" "Grover" quantum search two reflections multiple cycles current transfer interference phase pump
site:arxiv.org multistate Landau-Zener adiabatic transfer lowest highest swept state parallel levels Demkov Osherov scattering probabilities
site:arxiv.org "population transfer" adiabatic permutation levels chirp multilevel unitary adiabatic passage permutation
site:arxiv.org long time average occupation transferred charge Thouless finite pump limits quasienergy near degeneracy 2026
"adiabatic" "long-time" "pumping" diagonal ensemble initial filled pump noncommuting limits charge finite system Floquet 2025
"quantum pump" two reflections repeated forward backward half period inverse direction pump dynamics branch currents closed phases
site:arxiv.org "randomized" Boyer Hoyer Tapp Lemma 2 Grover iterations expected success probability sin(4m 2025 quantum search
site:arxiv.org "pumping" finite cycles diagonal ensemble pumped charge deviation quasienergies 2025 Privitera
site:arxiv.org "analytic" "zero set" real analytic functions measure zero Mityagin
site:arxiv.org adiabatic approximation gap spectral subspace adiabatic theorem Jansen Ruskai Seiler theorem 3 gap bound
Mityagin The Zero Set of a Real Analytic Function Mathematical Notes DOI
site:arxiv.org two limits "pumped charge" repeated unitary long time adiabatic pump counterdiabatic coherent Floquet transient long-time charge conduction
site:arxiv.org passing time averaged Grover probability probability averaged Boyer iterations marked states analytic exact sin(2theta) identity
~~~
