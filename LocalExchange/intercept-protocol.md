# 78J · Can we protect repeatability by stopping the same light at different stages of one interferometer?

1 January 2027 UTC · [Source 0afd0b13](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0afd0b13e56a1d4985ff60bba8941213a15437d5) · [Plan](../RESEARCH_PLAN.md)

## Scope before analysis

Keep a fixed passive circuit with coherent recombination. The setting specifies a complete cross section at which to terminate and observe a single photon. No earlier disturbance, reflected signal or incoming auxiliary photons. Work first with a directed acyclic network and sections meeting each complete route once. A scored occurrence can be reused only on the **same uninterrupted physical wire** of the unmeasured network, with any shared receiver randomness conditionally fixed. In [78G](samerow.md) each name is to be scored exactly twice. Is the two-in-seven failure of [78I](fixedbank.md) avoidable in this larger class, and can it ever beat six in seven?

## Literature

* [Aaronson, §4.1](https://arxiv.org/pdf/quant-ph/0408035#page=10), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.71.032325), routes probability between successive basis populations via flow. [Mister, Arayathel and Short, Eqs. 8–11 and proof](https://arxiv.org/pdf/1909.08569#page=3), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.103.042220), establish local probability conservation on a graph for discrete quantum walks. This is prior mathematics. A coupling of marginals need not give inserted-measurement transition probabilities or a preparation-independent stochastic matrix.
* [Hofmann, Fig. 1](https://arxiv.org/pdf/2308.02086#page=2), [Optica Quantum](https://doi.org/10.1364/OPTICAQ.502468), and [Hofmann, follow-up preprint, Eqs. 1–7](https://arxiv.org/pdf/2312.13670#page=2) identify five optical contexts by a succession of splitters restoring the starting basis. Read the stipulation “correct output” before Eq. 5 carefully. The preprint's Fig. 2 caption lists $2/9$ for $P(f)$ while Eq. 7 lists $1/3$. Check the vectors directly, with no claim that this inconsistency affects other versions. [Sagawa et al.](https://doi.org/10.1103/ngxx-2kcp), [abstract](https://arxiv.org/abs/2505.14119), analyze an intervening blocked path, changing what reaches later stages.
* [78G](samerow-protocol.md) and [78H](lostone-protocol.md) distinguish physical addresses, equal marginals and joint assignments. Searched contextual propagation, graph flow, history descriptions and the later optical literature in open texts and indexes. Seek the precise consequence of requiring physical wire identity at different stopping surfaces. No priority claim.

## Checks

Compare ideal direct unitary propagation and a possible positive joint assignment of section records for the **same prepared input**. Check normalized $(2,2,1)$, $(1,1,1)$, basis states, and complex states independently. Verify all cut marginals, and try to impose identical input and output labels in the restored basis as a broken control. Test the contrast with inserting an intermediate measurement. Use an enumerated trajectory linear program as a second check. Distinguish equality at one input from equality for a complete device. Include a seven-setting construction, even a degenerate one, if a bound on the score alone is attainable. Arithmetic tolerance $10^{-8}$. Sampling six standard errors, seed 78010. No new experimental decision. If the optical architecture is incapable of separating the hypotheses, do not recommend a run.

## Search log

~~~text
site:arxiv.org photon paths hidden Markov flow conservation cuts sequential interferometer contextuality Hofmann outer paths probability Kirkwood quasiprobability graph
site:arxiv.org contextuality sequential propagation five measurement contexts noncontextual path assignments single photon Hofmann consistency incoherent paths output interference
site:arxiv.org probability conservation path decomposition photon interferometer trajectories stochastic network beam splitters quantum circuit probability current discrete time hidden variables transition
site:arxiv.org hidden variables quantum computation indifference transition matrices network flow Aaronson projector unitary continuous
site:arxiv.org quantum contextuality scenarios acyclic cover tree probability extension Vorobev chordal Kochen Specker measurement network cuts
site:arxiv.org contexts consistent histories cut time quantum logic directed acyclic graph probability flow hidden path Markov compatible family quantum measurements
site:arxiv.org Hofmann interferometer contextuality criticisms paths trajectory five contexts probability flow experiment 2025 2026
site:arxiv.org flow decomposition theorem source sink paths acyclic edge marginals Kolmogorov consistency path flow
site:arxiv.org network of beam splitters noncontextual model interferometer conserved probability Bohmian paths contextuality propagation multiport
site:arxiv.org temporally ordered measurements causal quantum circuits probability cuts contextuality single photon identical physical path event across contexts graph
"Contextual particle propagation" "Hofmann" 2/9 1/3 Nx correction probability path f 2312.13670 publication
Hofmann "five measurement contexts" identification paths beginning end cyclic hidden trajectories network which way ontological models stochastic P(f) P(D1)
site:arxiv.org contextuality in sequential propagation hidden path variables cycle input output coupling minimum probability context mismatch identity photon 2026
site:arxiv.org "path decomposition" "contextuality" interference interferometer sequential beam splitters trajectory probability preservation indistinguishability
site:arxiv.org Contextuality repeated measurements finite precision same path physically identical cyclic implementation single photonic qudit no-go
~~~
