# 44P · How many bits would we really have to send?

Two people share the same long list of random arrows. One person knows how a row of qubits was prepared. The other will choose a separate yes-or-no question for each. The first person can send the number of a carefully chosen entry on the list. That entry gives the second person enough arrows to generate all the answers.

**Over many independent preparations, the least possible average length for an ideal qubit is about 1.27865 classical bits per system** in this model. The upper bound is [established work](sendbits-protocol.md). The matching lower bound uses the [earlier argument](bias-proof.md) in this repository and needs independent review. Even if the decoder handles every question at once, we can inspect each answer separately. Because the preparations are independent, the information needed for all of them is at least the sum of the individual requirements.

![Block rate and the error incurred by stopping the search early](sendbits.png)

The left panel shows an analytical bound for one possible code. There is a catch. For three systems the search looks at 64 entries on average. For 32 it would look at $2^{64}$. In the right panel stopping at four proposals on the three-system problem changes about 37% of the probability mass. The two full samplers agree with the product law within sampling error. Other ways of organizing a search may have different costs.

Quantum theory supplies the state and squares its overlap with the chosen analyzer. The simulator has a different task. It must replace a system by a classical message, chosen before it learns any of the questions. The accounting allows unlimited shared randomness. It says nothing about how many bits a photon contains, how much action it deposits or how much information fits behind a surface.

[Derivation](sendbits-proof.md) · [Tests and failures](sendbits-check.md) · [Joint answers](sendbits-words.csv) · [Plan](../RESEARCH_PLAN.md)
