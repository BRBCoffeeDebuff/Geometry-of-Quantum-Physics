# 87I · How many bits of motion are needed after a rare answer?

2 January 2027 UTC · [Source a9284b82](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a9284b82ec35fb8ac229a27eb132cf5ddb4120bc) · [Plan](../RESEARCH_PLAN.md)

## Narrow comparison

Use [87H's cap](threepatches.md) with a countable set of deterministic commands of bounded angular stretch. At given first probability $p$ require the next rank to have the uniform distribution after both possible labels, for all later cuts. Bound the command entropy per rare first answer. Test whether a deterministic controller can draw its commands from the azimuth already in the wave, with **no** newly supplied random variable. The gain itself is available. No requirement of a permutation or area preservation at this stage.

* [Riegler et al., Theorem 3.1](https://arxiv.org/pdf/2111.12312), [Information and Inference](https://doi.org/10.1093/imaiai/iaac035), generalize Shannon distortion lower bounds. [Kreitmeier and Linder, Theorem 3.4](https://arxiv.org/pdf/1008.1744#page=7), manuscript, concern high-resolution scalar quantization under Rényi constraints. Entropy bounded by log support length is classical. We need a pointwise angular diameter, a converse construction for the source cap and a distinction between conditional and external randomness.
* [Lambert equal-area coordinates, Eq. (7)](https://arxiv.org/pdf/1109.3265#page=5), [DCG](https://doi.org/10.1007/s00454-012-9451-3), provide a uniform height independent of azimuth. The piecewise update of [79Y](polememory.md) preserves area but can stretch strongly. Searches included later quantization work, spherical cap transport and classical simulation. Selected passages and abstracts. No assertion of priority.

## Checks

Target two independent ideal binary port readings or fresh classical thresholds. Try to match the entropy lower bound within a constant for decreasing first probabilities. Check both branches, polar seams and arbitrary later settings, a failed attempt with equal band weights, and a direct comparison with a controller drawing a new command. Use normalized Gaussian wave pairs for a simulated alternative to exact inverse-area integration, 250,000 starts per case, seed 8709. Test $p=1/16,1/4$ with held-out $1/64,.37$ and later cuts .09, .25, .5, .77 and .91. Bound quadrature and derivative errors independently to $10^{-8}$ on grid checks. Simultaneous 99% bands for sampled cumulative probabilities. A conditional match of ranks is insufficient to claim a fresh whole wave. Test the sign of the initial phase against the final hemisphere with 200 separate starts, .02 total error allowance and .01 one-sided level.

## Search log

~~~text
site:arxiv.org concentration function sphere angular entropy majorization partition interval bounded diameter minimum entropy quantization counterexample
site:arxiv.org "entropy-constrained" uniform quantization Renyi entropy high resolution maximum distortion L infinity quantization Lenard unit interval order convex
site:arxiv.org Rényi information dimension entropy quantization quantizer constrained diameter sphere mixture minimal entropy coupling finite covering probability
site:arxiv.org "Lipschitz" "sampling" uniform spherical cap pushforward polar angle bounded expansion radial map uniform interval transport
site:arxiv.org "random rotations" spherical cap entropy bound rotation menu shared randomness quantum simulation qubit preparation support continuous random variable deterministic
site:arxiv.org "minimum entropy" "epsilon-entropy" metric space partition lower bound quantization absolute pointwise distortion Shannon minimum countable partition
site:arxiv.org pure qubit hidden variable sequence deterministic same seed fresh conditional distribution polar rotation finite controlled Lipschitz map measurement information cost
site:arxiv.org entropy constrained scalar quantization probability interval minimum maximum error rate bound 2026
"entropy" "Kolmogorov" eps-entropy "partition" measure diameter Shannon rate distortion supremum reference probability space relation
site:arxiv.org "constraint" "minimum entropy" coverings sum of largest probabilities monotone majorization graph entropy partition diameter
site:arxiv.org "Geometric" entropy lower bounds quantization maximum distortion small ball bound rate-distortion general sets Riegler Koliander
site:arxiv.org "minimum entropy" "epsilon entropy" Kolmogorov quantization finite length diameter metric partitions probability measure Renyi high resolution Shannon
site:arxiv.org "High resolution" "Rényi information dimension" uniform quantization entropy differential entropy variables quantized uniform probabilities
site:arxiv.org "spherical cap" area preserving equal area unit square spherical sectors piecewise bi-Lipschitz measure rearrange mapping cap flattening sphere Lambert partitions
site:arxiv.org symmetry spherical qubit sampling uniform area points Lambert inverse polar cap random variate spherical strips optimal transport
"Rate-distortion" "General Sets" "Small Ball" Koliander Riegler distortion Shannon converse theorem small ball arxiv
"Shannon lower bound" rate distortion conditional differential entropy bounded error "Theorem" Shannon Cover Thomas maximum entropy uniform
"spherical coordinates" "Lambert" equal area sphere "spherical cap" discrepancy formula Aistleitner uniform points arxiv
site:arxiv.org "minimum entropy" "quantization" partitional entropy L infinity distortion max error entropy measure convergence diameter partition Kolmogorov sphere
"Lossy Compression of General Random Variables" arxiv Riegler Koliander quantization and rate distortion 2023 2024
site:arxiv.org "rate-distortion function" general random variable Riegler "Shannon" lower bound small ball probability 2018
~~~
