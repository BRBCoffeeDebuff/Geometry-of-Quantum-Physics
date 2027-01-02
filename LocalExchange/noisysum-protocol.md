# 82J · Can two illuminated settings settle the size question with a bounded meter error?

1 January 2027 UTC · [Source 49b45074](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/49b45074f495a2d5013df6b2993c6932e0d6ef1b) · [Plan](../RESEARCH_PLAN.md)

## Prior work and target

One noisy reading at the dim setting has law $P*J$, and the bright reading has law $P*P*J$. Here $P$ lives on the nonnegative line with lower support endpoint zero. All reports include independent additive error with density positive on an interval of width $w>0$ and zero outside it. Use two independent reports at the same setting, sum them and add independent error with positive density on an interval of width $v>0$. Compare Hellinger affinities before and after that processing. Ask whether equality forces a single Poisson step at least $2w+v$. No individual vacuum flag or unblurred likelihood comparison should be needed.

* [Liese and Vajda, Theorem 4.2 A, D](https://library.utia.cas.cz/separaty/2009/SI/vajda-fdivergences%20sufficiency%20deficiency%20and%20testing%20of%20hypotheses.pdf#page=22), 2009 book chapter, proves equivalence of sufficiency and preservation of a finite strictly convex divergence. Compare [Mussmann, 1988, p. 715](https://www.ism.ac.jp/editsec/aism/pdf/040_4_0715.pdf#page=1). Including the independent random number before the reduction makes the noisy sum a statistic. These results decide equality for a given experiment, leaving the laws to classify.
* [Delaigle and Meister, 2011, abstract](https://www3.stat.sinica.edu.tw/sstest/j21n3/j21n34/j21n34.html) treats deconvolution with zeros in the noise characteristic function, including uniform noise. We need only injectivity for finite measures, without a statistical recovery guarantee. [Zero-error communication, p. 5](https://www.dr-qubit.org/publications/Non-local_assisted_zero-error.pdf#page=5) supplies the relevant concept of confusable inputs. Here the unknown signal alphabet itself must follow from a probability law.
* [82H](hiddencount.md) allows several positive amounts when the **exact** sum reveals a count. It requires domination of the raw laws and sufficiency before measurement. [82I](equalchange.md) requires subdivisions, moments, a trusted empty indicator and high brightness. Seek a trade replacing those premises with a bounded continuous error model and a single geometric equality. Standard coherent Poisson counting with conversion $b$ and a classical source of independent equal pulses both pass if the error intervals resolve the count.

Searched the physical photon counting problem, the equivalent equality in processing a statistical experiment, sufficiency for convolution models, noise deconvolution, zero-error coding and work citing the general sufficiency result. The exact characterization below these joint hypotheses was not located. Access to some applications was limited to abstracts. No claim of priority.

## Registered checks

Use a posterior so that singular parts are visible. Check the lower support endpoint premise, the exact spacing boundary, continuous and unbounded errors, the role of independence and examples with multiple sizes. Try to derive raw domination through measured support overlap. Distinguish a true equality from a gap too small to resolve.

Use reference amounts of one and resolution errors uniform over $[0,w]$ with $v=w$. Compare dim and bright Poisson rates 1 and 2. Test single jumps, equal mixtures of 1 and 2, 1 and $\sqrt2$, and nearly equal unequal jumps. Hold out $w=1/3$ and a law supported on 1 and 2 with a positive minimum. Enumerate without an assumed rigidity conclusion. Use direct integration between error-density knots, refine quadrature and compare an independent convolution or sampling calculation. Target absolute numerical error $10^{-6}$ in the overlaps. Report very small differences as unresolved if appropriate.

Predeclare one finite diagnostic at $w=0.2$ for the unit-step model against the 1 and 2 mixture. For each dim pair score $+1/2$ for two readings in the one-unit cell, $-1/2$ for one in the zero and one in the two-unit cell in either order, and zero otherwise. Use cells $[j,j+w]$. Compare the mean to the midpoint of the predictions with possible bias 0.005 per model, one-sided 1% size and 99% power. Use the bright pairs as a check. Control error support, independence, missed records and calibration. Do not interpret this one finite witness as the full equality test.

## Search log

~~~text
characterization Poisson law sufficiency of sum with additive uniform measurement errors doubling experiment Hellinger
equality data processing Hellinger divergence sufficient statistic Markov kernels Liese Vajda theorem sufficiency
Poisson characterization additive noise rounded counts iid sufficient sum natural exponential family reproductive property
statistical experiments equality Bhattacharyya coefficient independent convolutions additive noise zero loss of information
lossless discrimination shift family Hellinger affinity bounded error zero error channel grouping counter additive
convolution powers identifiability count Poisson independent powers singular additive noise sum event sizes
detector photon number resolution data processing Hellinger coherent states distinguishability finite resolution photon counting
sufficiency of sample sum noise rounding Fisher information Poisson splitting gaussian classical noise overlap equality
"sufficiency" "strictly convex" f divergence equality Liese Vajda Theorem 14 sufficiency stochastic kernels pdf
preservation f-divergence sufficient statistics stochastic kernels Jenčová theorem data processing equality classical experiments
"equality" "data processing" "strictly convex" Csiszar Ali Silvey divergence statistic sufficiency Markov kernel arxiv
"Zero Error Capacity" continuous amplitude constrained additive uniform noise packing Shannon confusability
conditional distribution given sum characterizes Poisson Rao Rubin characterization Poisson thinning splitting measure
"Poisson" "independent powers" compound Poisson jumps same count total brightness noisy photon Hellinger distinguishability
"Poisson" "Bhattacharyya" additivity convolution data processing equality noise photodetectors intensity threshold discrimination
preservation information additive noise sufficient statistics exponential families convolution measures characterization Poisson reproduction reproductive property EDM
Liese Vajda f-divergences sufficiency deficiency testing hypotheses DOI theorem Mussmann equality Markov kernel
Mussmann sufficiency Jensen equality theorem sufficiency Liese citation Csiszár theorem 2024
"Data processing" "sufficiency" Hellinger divergence equality recent arxiv 2025 2026
approximate sufficiency of sum of noisy measurements sum distributions Poisson compound bounded noise Laplace transform
noiseless coding bounded jitter additive uniform noise zero error channel guard bands one-dimensional spacing diameter
"Poisson" "convolution" "sufficiency" Laha Lukacs characterization likelihood ratio exponential tilt additive statistics identities
combining photon number resolution pulse energy detectors counting nonuniform gains characteristic function compound Poisson deconvolution
Bhattacharyya contrast invariance photon counting coherent states discrimination classical coherent signals intensity sum detector noise
"f-divergences: sufficiency, deficiency" Liese Vajda Springer Dordrecht proceedings book 2009 volume 129
"f-Divergences" "Liese" "deficiency" testing hypotheses 2009 1989 2025 DOI arxiv sufficiency
"independent powers" measures "convolution" support singular powers Dirichlet sets dissociated
compound poisson marginals Esscher transform power time doubling sum statistic noiseless log likelihood ratio additive family
"noise" "compound Poisson" individual photon energies single measurement spectrum Pileup invert distribution
"uniform" additive noise deconvolution characteristic function zeros injective  density Fan Hall Meister arxiv
sufficiency preservation conditional laws full support bounded dither counts compound Poisson identifiability exact equality additive noise
~~~
