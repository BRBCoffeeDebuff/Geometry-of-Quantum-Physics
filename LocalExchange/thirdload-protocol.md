# 79T · Does one spare pulse keep working on the next two launches?

1 January 2027 UTC · [Source 8f18ce9f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8f18ce9fd42f02d5f930b00babf01da8c8d00475) · [Plan](../RESEARCH_PLAN.md)

## Closest results

With a total of one pulse initially stored, one unit entering on every gate and one unit spent at a pad, [79S](conefill.md) fixes the first choice almost surely. Ask what is forced on later gates within an isolated burst. Record the places of full payments, with failures retained. Compare random independent split settings and a fresh random split followed by two equal splits.

* Carries and descents are established. [Borodin, Diaconis and Fulman, Eq. 5.1 and Theorem 5.1](https://arxiv.org/pdf/0904.3740#page=12), [published 2010](https://authors.library.caltech.edu/records/t77ej-t9r48), give the one-dependent descent process and its distribution. [Gölz, Peters and Procaccia, §4.2, Theorem 4](https://arxiv.org/pdf/2202.11061#page=13), [EC 2022](https://doi.org/10.1145/3490486.3538299), treat cumulative rounding under marginal and prefix constraints. Random starts and rounding are prior mathematics. Our question is when conservation forces this behavior and which errors preserve a record test.
* [Oberreiter and Gerhardt, pp. 4–5](https://arxiv.org/pdf/1411.3499#page=4), [Laser Photonics Rev.](https://doi.org/10.1002/lpor.201500165), discuss dead-time dependence of successive detector outcomes in photon randomness generation. This is a competing explanation of anticorrelation.
* [30Q](../Absorption/balance-proof.md) prices exchange between half-fed lamps. [67Z](bankswap.md) changes the wave adaptively. [68B](halfstore.md) and [68D](tiltedports.md) use a smaller reserve and two different analyzer choices with unspecified incident wave programs. Here the optical **amounts** on each path have a calibrated upper bound. No hidden source or detector independence beyond the first split and the initial budget is needed for the proposed ceiling.
* Search by detector memory, modular quantization, uniform sampling offsets, online rounding, descents and carries, including the subsequent indexed literature. This was not exhaustive. No priority assertion.

## Registered comparison

First analyze exact continuous random splits. Then allow initial accessible stores with arbitrary allocation and total at most $C=1.03$ on every three-launch block, with no subsequent extra supply or exchange. First fractions are bounded above by $q,1-q$ for a fresh uniform $q$ independent of this allocation. Each of the last two gates supplies at most half to either side. A credited gate takes at least $h=.99$ irreversibly out of the internal budget at one pad before the next input. Allow uncredited gates, discards, arbitrary instructions and ties. Score one only for three sole credited gates with the same pad on the last two. Test the sharp ceiling $\min(1,C+4-5h)$ in $1\le C$, $.8\le h\le1$. Look for a deterministic saturating policy and a failure when the split is known before provisioning.

Conventional independent recovered single photons give 1/2 ideally. For illustration require effective clean probability at least .90 per gate, independent and unbiased on clean balanced gates. With .015 directional allowance in score, reject the closed account above .22 in 200 independent three-launch blocks. Check both risks below .01, with this single primary rule. Log all missing, multiple and late payments. Compare to a reset receiver and detector dead time.

Use exact feasible interval unions computed from all eight possible words plus a separate direct sequential check. Include balanced, near-boundary, excess and insufficient reserve, a leaky program and a failure of independence. Check refinements to .0001 or an exact endpoint calculation, continuous sampling with seed 79020 and at least 250,000 bursts per named comparison (.005 on rates). Check the independent-split law by permutations and direct energy subtraction.

## Search log

~~~text
site:arxiv.org carries descents iid uniform fractional parts modulo 1 sum process descents permutation one dependent Borodin Diaconis Fulman
site:arxiv.org rounding modulo interval cumulative probabilities independence samples systematic sampling continuous Bernoulli marginals dependent rounding balanced selections
site:arxiv.org cumulative rounding voting marginal probabilities cumulative quota online systematic sampling random start uniform arrival proportion
site:arxiv.org detector quantization energy accumulator single photon beam splitter systematic rounding random phase memory coincidence anti correlation temporal threshold sequence
site:arxiv.org stochastic classical detector integrates threshold energy quantum detection field charge carried over beam splitter dichotomic memory anticorrelations beam splitter conservation
site:arxiv.org discrepancy minimization first order sigma delta modulation iid uniform input output bit anticorrelation carry wrap around spectrum threshold integrate and fire
site:arxiv.org Eulerian numbers sum uniform descents dependent process finite statistics carries negative autocorrelation modulo 1
site:arxiv.org distribution adjacent carried digits Eulerian law bounded noise stability sums dependent rounding 2026
"first-order" "sigma-delta" uniform random inputs "spectrum" bitstream stochastic dither quantization modulo accumulate fractional phase noise autocorrelation
"detector" "single photon" threshold detector temporal correlations adjacent counts stored energy local wave beam splitter energy accumulation afterpulse semiclassical theory
site:arxiv.org "Carries, shuffling, and an amazing matrix" "one-dependent" carries digits Borodin Diaconis Fulman descents
site:arxiv.org "On adding a list of numbers" carries one-dependent descent process Theorem Diaconis
site:arxiv.org "cumulative rounding" apportionment Gölz randomized dependent rounding prefix quotas random offset
"cumulative" "random shift" systematic sampling unequal inclusion probabilities cumulative sums interval threshold Madow 1949 quantization
site:arxiv.org measure of one-dependent processes carries descent indicator covariance consecutive permutation descents Borodin
site:arxiv.org "Better Randomness with Single Photons" adjacent correlations detector afterpulsing dead time probability
site:arxiv.org error diffusion integrate and fire neuron quantization constant input rates random initialization discrepancy modulo one carry process summation
site:arxiv.org threshold detectors wave model Bell test single photon splitter storage energy action charging discharge accumulation current stochastic emission Khrennikov
"integrate-and-fire" "quantization" uniform dither modulo initial state cumulative rounding spiking conservation of charge step threshold
"randomized" "rounding" systematic sampling "partial sums" random uniform offset online discrepancy prefix voter cumulative quota Knuth
"Balanced Sampling" systematic random start circular interval sampling rounding quota cumulative sum uniform threshold power quantization arxiv
site:arxiv.org cumulative rounding apportionment lottery fair representation changing house sizes quota method monotonicity randomized
site:arxiv.org joint antipodal settings repeated photons beam splitter energy presence threshold anticoincidence continuous input single parameters random analyzer energy conservation
site:arxiv.org threshold charge integrate and fire initial state modulo energy detector dead time pulses optical quantum interference anticorrelation antibunching memory test
"uniform" "detector" optical source initial energy accumulation threshold beam splitter two successive pulses same detector classical antibunching Grangier
site:arxiv.org one dependent carry process uniform fractional sum descent consecutive independent process light splitter correlations phase accumulation
"On adding a list of numbers" Borodin Diaconis Fulman doi Electronic Journal Probability 2010
site:arxiv.org optimal stopping additive threshold stochastic cumulative weights uniform energy detector sigma delta input error accumulator modulo independent increments
"Better Randomness with Single Photons" double clicks afterpulses dead time temporal beam splitter detector correlation optical Markov 2026
~~~
