# 79I · Can a decision based only on the two arriving shares use a small tilt as efficiently?

1 January 2027 UTC · [Source 776a93be](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/776a93bee203cd71db19d5b9f76e782bd47c1675) · [Plan](../RESEARCH_PLAN.md)

## Question and nearest results

In [79H](almostaligned.md) the rule knows the actual tilt and analyzer direction relative to a preparation axis. Remove every cue to the **new setting** except the pair of arriving shares. Permit arbitrary pre-choice detector memory independent of the random new axis. The response may depend on this memory. Compare with a common scalar response on every trial. Require all launches, fixed incident action and independent uniform settings. Aim for a test using the setting height, pre-transfer shares and binary record only. The visible classical inputs distinguish this question from a model of single-photon counters.

* [Prior qubit examples](hiddenplans-protocol.md) include the Kochen–Specker hemisphere, random threshold and clipped scalar rates. The [angular test of 32F](../Receivers/hemisphere-proof.md) bounds motion for arbitrary response with the setting available. [Dimming a wave](dimming-the-light.md) distinguishes a two-photon fringe from a particular classical scalar-meter account. Here there is a different observable involving one shot's meter input and its decision.
* This uses the familiar single-index conditional structure. See [Eq. 1 and discussion of Li and Duan, pp. 2–3](https://arxiv.org/pdf/1001.4802#page=2), 2010 manuscript. Conditioning a spherical vector on one projection gives a linear conditional mean. The derivation here can average a circle directly and includes a binary output. [The classical qubit transmission protocol, Theorem 1 of the supplemental material](https://arxiv.org/pdf/2207.02244#page=8), [PRL 2023](https://doi.org/10.1103/PhysRevLett.130.120801), instead uses shared random directions and the measurement description. [Symmetry obstruction, Theorem 1](https://arxiv.org/pdf/1303.2834#page=11), [PRA 2013](https://doi.org/10.1103/PhysRevA.88.032111), assumes dimension at least three.
* For size control use the elementary product of nonnegative factors, cf. [Waudby-Smith and Ramdas, Eq. 23](https://arxiv.org/pdf/2010.09686#page=13), 2022 manuscript version. Searches on nonlinear response, spherical harmonics, classical simulation, polarization tests, betting and subsequent work did not locate the specific optical moment constraint or equivalent two-pad test. This does not establish priority.

## Checks and test frozen before runs

Write $z=n_3$, $t=2q-1$ from the actual arriving plus share $q$, and $Y=\pm1$ for the final answer. Put $S=Y(t-z)/2$. Check the proposed one-sided null $E S\le1.5 E S^2+E(1-|r|^2)/8$ without assuming any answer rates. Try to break the constraint by using nonmonotone scalar rules, unequal polarizations or hidden memory. Show what it implies for the transfer with calibrated rates and for a fixed response on unit-length inputs. Seek an intermediate pure example using a Legendre zero and an odd cubic, and identify any failure of monotonicity.

One primary classical test with 2,048 independent launches. Bound mean impurity by .004 using separate calibration and the per-shot error in $S-1.5S^2$ by .001. Multiply factors $1+.35(S-1.5 S^2-.0015)$, starting at one. Reject above 100 at the fixed end. Use the .99-aligned single ring and the reference-aware rule of 79H as a specified alternative. Analyze false alarm and miss probabilities. These are design assumptions. Treat failed readings as failures to certify the test if their worst cases exceed the allowances. Compare ordinary wave and pure photon separately.

Seed 79009. Check rates on independent and held-out directions and angular moments on at least 150,000 simulated launches per mechanism, .006 tolerance. Validate a cubic response by deterministic integration to $10^{-8}$, use separately refined angular resolution and include wrong ring or illegal analyzer controls. Run at least 500 independent batches per primary control without tuning the rejection threshold to them.

## Search log

~~~text
site:arxiv.org independent random detector threshold polarization qubit simulation single detector response convolution spherical Legendre coefficients monotone Malus cosine distribution kochen specker
site:arxiv.org qubit hidden state rotational invariance covariant preparation model measurement sphere Kochen Specker uniqueness convolution hemispheres monotonic ontological models
site:arxiv.org hidden variable qubit ontological model symmetric maximally nontrivial distributions qubit hemisphere uniqueness Montina Aaronson sphere rotational symmetric
site:arxiv.org qubit model classical detector threshold hidden measurements Aerts uniform noise polarization convolution clipping Malus law hemisphere
site:arxiv.org classical simulation single qubit covariant protocol stochastic response azimuthal model support cap purity conditional photon detector analyzer simulation shared randomness
site:arxiv.org classical optics deterministic Malus law detector response scalar angular distribution Legendre coefficients threshold convolution hidden polarization wave action redistribution
site:arxiv.org covariant quantum model rank one responses qubit ontic states geometric Bloch sphere spherical cap POVM zonal convolution Legendre qubit
site:arxiv.org Legendre polynomials root bounded cubic monotone hidden variables model qubit convolution Legendre functions single analyzer Malus response
site:arxiv.org hidden variable model angular smearing rotationally symmetric hidden polarization scalar response Legendre two detectors reproducing quantum correlations Santos
site:arxiv.org psi epistemic symmetric models qubit finite communication covariant distributions measurement nonlinear sphere ontological maximally epistemic 2026
site:arxiv.org single index model spherical covariates linearity condition conditional expectation sliced inverse regression projection elliptical distributions OLS unknown link Brillinger
site:arxiv.org qubit simulation signal response cubic Legendre polynomial noisy threshold pure Born polarity ontological model measurement probability rotational symmetry
site:arxiv.org detector sees only intensity covariant model qubit universal response linear measurement Legendre coefficients orthogonality scalar function spherical convolution hidden variable amplitudes
site:arxiv.org classical cost qubit transmission 2026 Montina Kochen Specker measurement hidden substrate qubit simulation symmetry conditional independence
site:arxiv.org spherical hidden variable model arbitrary response polarization detector single index action energy conditional independence analyzer rotational symmetry Montina 2025
site:arxiv.org average alignment linearity condition spherical symmetric conditional expectation inverse regression projection elliptically symmetric Li Duan theorem 1989
site:arxiv.org bounded mean testing betting martingale nonnegative supermartingale Waudby Smith Ramdas betting bounded mean capital Ville fixed bet equation
"Regression analysis under link violation" Li Duan 1989 DOI linearity condition spherical theorem
site:arxiv.org observed covariate detector test qubit hidden variable conditional probability polarization strength unknown link moment martingale label minimum transfer
~~~

## Follow-up control after the first runs

The first seven mechanisms and the fixed batch test passed their registered numerical checks. While checking the equality conditions, I noticed a simpler control. Mix a known aligned threshold with the known hemisphere receiver, using one pre-choice source flag. Test the two edges of the action interval by reversing or retaining the hemisphere input while preserving its label. This supplementary test was added after examining the original simulations. It is separate from the fixed rejection rule and does not change it.

The prior components are [32F](../Receivers/hemisphere-proof.md) and the aligned threshold in [79E](hiddenplans.md). Convex randomization is elementary. Additional searches on exact mixtures and action costs produced no specific matching two-pad tradeoff. This says nothing about priority. Use seed 790091 for 200,000 trials per arm, absolute errors below .006 in alignment, selected fixed-angle rates and mean motion, with at least one off-center alignment.

~~~text
site:arxiv.org classical mixing Kochen Specker qubit hemisphere uniform threshold response pure polarization mixed strategies simulation minimize measurement energy transfer two detector outputs
site:arxiv.org local model convex mixture of Kochen Specker Bell hidden state single qubit epistemic visibility response distribution hemispheres prepare and measure randomness classical tradeoff 2026
site:arxiv.org affine combination two classical protocols simulate qubit Malus law measurement hidden states independent calibration cost communication two outputs exact simulation resource curve
~~~
