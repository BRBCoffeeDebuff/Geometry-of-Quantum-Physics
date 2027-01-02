# 87U · How often must a noisy intensity decoder miss the winner?

2 January 2027 UTC · [Source f0fedd08](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f0fedd088e20d41d0111da4fd8afdc17399b7ee9) · [Plan](../RESEARCH_PLAN.md)

## What the earlier comparison leaves open

A single intersection in [87T](sameall.md) does not give a misclassification probability for a smooth input distribution. Take a uniform share vector, known settings, one central launch, and only the normalized first-turn powers at the center and every leaf, each with independent centered Gaussian readout noise of fixed standard deviation $\sigma$. No timing, wave phases, share monitor or correlated side information. Score every winner guess. A missing decision counts as a failure. Seek a positive lower bound for **any** power decoder by granting extra information down to a paired permutation.

* [Jeong, Dytso and Cardone, Theorem 1](https://arxiv.org/pdf/2105.03015#page=3), [IEEE publication record](https://ieeexplore.ieee.org/abstract/document/10375515), study sorting an exchangeable signal under Gaussian noise. The rank of the measured power need not be the rank of the hidden share. [Bhagoji et al., Theorem 2 and Appendix B.2](https://arxiv.org/pdf/1909.12272), [NeurIPS](https://proceedings.neurips.cc/paper/2019/hash/02bf86214e264535e3412283e817deaa-Abstract.html), cover Gaussian discrimination in a broader transport bound. [Pydi and Jog, Theorem 1](https://arxiv.org/pdf/1912.02794#page=6), preprint version, address adversarial rather than stochastic corruption.
* The Gaussian overlap, conditioning and spacings methods are prior. Need a pulse-specific upper bound on the separation of the two means and the appropriate share-pair probability. Searches covered later sorting, broken sticks, adversarial risk and sensing. Public pages or selected text only. No priority inference.

## Registered experiment

Primary gains (.30,.30,.40), $T=4$, $\sigma=.001$. Pair by interchanging the equal gains' shares and give the decoder the two possible assignments. For equal gains pair the smallest and next smallest shares. Compare the ideal assisted decoder against the largest noisy detector and the same undisturbed linear wave. Check equal gains in 2, 3 and 8 branches, $T=1,8$, $\sigma=.0001$, and an extra signal that reveals the winning label as a broken control. The same numerical width for two different types of meter does not imply equal experimental cost.

Use 4,096 independent launches per configuration and seed 8721. Independently check the wave by adaptive integration on a subset and refine the batched steps (power tolerance $10^{-7}$). Check Gaussian overlap and the deterministic floor integral separately, with a rigorous lower sum. Use a one-sided binomial threshold with .05 divided among six planned comparisons for a fixed decoder on independent held-out preparations. Report actual sensitivity and limits.

## Search log

~~~text
site:arxiv.org finite measurement noise inverse problem indistinguishability local two point method lower bound probability misclassification winner hidden labels Lipschitz margin
site:arxiv.org robustness radius Lipschitz classification decision boundary lower bounds adversarial risk optimal transport overlap randomized classifiers deterministic bounded perturbations
site:arxiv.org optimal adversarial robustness 0-1 loss binary classification couplings optimal transport Strassen theorem lower bound Bhagoji Pydi
site:arxiv.org Bayes error lower bound marginal noise classification symmetric additive Gaussian observations latent parameter prior coupling total variation two hypotheses Le Cam
site:arxiv.org distinguishing quantum evolutions Hamiltonian difference bound noisy measurement quantum channel discrimination two Hamiltonians time integrated norm distinguishability
site:arxiv.org matched prior coupling Bayes error classification noisy inverse problem finite resolution analog quantization lower bound shifted uniform noise
site:arxiv.org inverse problem self intersection smooth embedding estimation high signal to noise near self intersections fold ambiguity scaling classification observations
site:arxiv.org 2026 adversarial robustness optimal coupling lower bounds binary classification costs optimal transport finite sensor perturbation
site:arxiv.org photon counting intensity discriminating two coherent optical states fixed signal classical shot noise total variation Hellinger Poisson intensity data processing
site:arxiv.org physics supervised classification model hidden continuous parameter nearby boundary noise transition error additive Gaussian probability prior
site:arxiv.org uniform Dirichlet spacings simplex differences smallest second smallest spacing distribution ordered broken stick gap law
site:arxiv.org order statistics uniform spacings joint "spacings" normalized exponentials sorted spacings independent increments Renyi representation
site:arxiv.org noisy sorting Gaussian observation probability permutation error nearest pair classification order statistics genie aided
site:arxiv.org optimal noisy sorting ranking permutation estimation pair inversion Gaussian noise small noise probability error sorted adjacent gap
site:arxiv.org iid normal equal covariance Bayes classifier binary error Mahalanobis distance formula theorem
site:arxiv.org best arm identification noisy selection rank ordered Gaussian misclassification prior near equal small gap error
"Retrieving Data Permutations" noisy observations high low asymptotics doi Gaussian
"Lower Bounds on Adversarial Robustness" optimal transport neurips 2019 proceedings gaussian theorem
site:arxiv.org "ordered uniform spacings" Dirichlet spacings ordered broken stick distribution differences exponential uniform joint
site:arxiv.org 2025 2026 permutations Gaussian noisy observations recovery sorting low error rate Jeong Cardone
~~~
