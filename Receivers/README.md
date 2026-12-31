# 32 · How do receivers work together?

[Project index](../README.md) · [Current plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Earlier retention questions](../Retention/README.md)

A wave can spread over an entire surface. What stops two places making a mark? These studies change the partition, addressing and physical inputs of the receivers. Their evidence is mathematical and simulated. No real detectors were used.

## Replay

Use Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. In a clean copy from the repository root run

~~~sh
python3 -m venv /tmp/receiver-env
. /tmp/receiver-env/bin/activate
python3 -m pip install -r Absorption/requirements.txt
python3 -B Receivers/verify.py
~~~

The [verifier](verify.py) replays the notes here in a temporary directory and compares all generated CSV and PNG files byte for byte. Rendering can depend on installed fonts. Each direct script run rewrites its own tables or figure. For the input studies see the separate [retention replay](../Retention/README.md#replay).

## 32A · Ask two receivers at random

28 December 2026 UTC · [Source ae55cee](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ae55ceed15657625e26eb785f66718ee070e8855) · [Frozen comparison d5f9941](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d5f99412b8a3445e181d4cbeee453ff654e4540f) · [Closest result and search log](pair-protocol.md) · [Finding, derivation and test](pair.md) · [Data](pair-data.csv) · [Solver](pair.py) · [Plot](pair_plot.py)

[Proof](pair-proof.md) · Conditional bound under random ordered addressing. Liang et al. Eqs. (12)–(13) and Fontana and Semeraro Eqs. (3.2)–(3.3) handle a common table. Given distinct possible answers by arm, the two observed failure rates determine the minimum share of changed answers. A 55.82% share suffices for the example, with every local rate unchanged. An equal wave assumption is testable only together with restrictions on routing and hidden cues.

Run pair.py and pair_plot.py. Seed 3201001. Exhaustive identities to $10^{-9}$ and independent linear programs to $10^{-7}$. [Division](pair-split.csv) · [Models](pair-models.csv) · [Polygon](pair-curves.csv) · [Counts](pair-test.csv) · [Ordered routes](pair-routes.csv) · [Local rates](pair-local.csv) · [Power](pair-design.csv). Reject the common table above 70% singles among 16,384 launches with .010 systematic allowance. Size below $1.8\,10^{-8}$ if the assumptions hold. Next test whether a random wave transformation can limit distinguishability of arms.

## 32B · Can a blurred path label still help?

28 December 2026 UTC · [Source c531e3a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c531e3a91ddf0c2b9c04f5a9afcc305980f0618a) · [Frozen comparison 4e73ca7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4e73ca790a37f79c3c424da032726497261372bd) · [Closest result and search log](blur-protocol.md) · [Finding, derivation and test](blur.md) · [Data](blur-data.csv) · [Solver](blur.py) · [Plot](blur_plot.py)

[Proof](blur-proof.md) · Independent private controls, conditional on all shared seeds. For four stations the exactly-one ceiling stays at two thirds through arm distance .5 in total variation. The simulated quantum alternative at .2 predicts 73.78% with added loss. Common randomness in the two controls instead permits 100%. [30N](../Absorption/locality-proof.md) and [30O](../Absorption/shuffle-proof.md) were identified as close internal precedents after the initial search. They already contain the pair design and the optical scrambling operation, with partner labels and a different score. The exact formula here restricts dependence to the arm. Preserve the scope correction.

Run blur.py and blur_plot.py. Seed 3202001, direct enumeration $10^{-9}$, independent mixed-integer optimization $10^{-6}$. [Ceiling](blur-curve.csv) · [Loss](blur-loss.csv) · [Discrete settings](blur-discrete.csv) · [Test](blur-test.csv) · [Routes](blur-routes.csv) · [Power](blur-design.csv). Single decision above .70 in 16,384 trials with .010 systematic allowance. Size below $1.8\,10^{-8}$ conditional on the full-input premise. Next try to break this test with partner information and compare 30O at the same parameters.

## 32C · What if the local light gives a clue about its partner?

28 December 2026 UTC · [Source 555a4b5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/555a4b508e9f21d765b1c048d358bd1ce6c1e2cc) · [Frozen comparison a47345a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a47345a192f081fe77d451aa9cd02f48662edb21) · [Closest result and search log](partner-protocol.md) · [Finding, derivation and test](partner.md) · [Data](partner-data.csv) · [Solver](partner.py) · [Plot](partner_plot.py)

[Proof](partner-proof.md) · Negative result and conditional separation. Apply the vertex reduction of [30O](../Absorption/shuffle-proof.md) for variable double penalty. The old 32B single-report test fails for input laws varying with the other address at the same diameter .20. A classical strategy attains 77.33%. Subtracting doubles restores the earlier .660 ceiling compared with the .73486 reference. Neither test proves a carrier exists.

Run partner.py and partner_plot.py. Seed 3203001. Corner enumeration $10^{-9}$, exploratory numerical penalty $10^{-6}$. [Curve](partner-curve.csv) · [Optimization](partner-opt.csv) · [Failures](partner-stress.csv) · [Counts](partner-test.csv) · [All routes](partner-routes.csv) · [Station marginals](partner-local.csv) · [Power](partner-design.csv). One fresh decision above .70 in 16,384 launches, .010 score bias, size under .00063 and miss below .00633. Retire the singles-only shortcut under this relaxation. Next compare coherence and measured local energy on random launch samples, without assuming a photon ladder for the wave model.

## 32D · Can a dark port bound the energy available at one pad?

28 December 2026 UTC · [Source 0d20401](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0d204012ce2da06196c17424368487d64986574c) · [Frozen comparison e3d3b22](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e3d3b222810aca201e0c40f68923c04d15687e32) · [Closest result and search log](budget-protocol.md) · [Finding, derivation and test](budget.md) · [Data](budget-data.csv) · [Solver](budget.py) · [Plot](budget_plot.py)

[Proof and instrument](budget-proof.md) · Conditional sharp energy budget. Two-path visibility geometry plus the standard ordered coupling of [De Angelis and Gray, Theorem 2.1](https://arxiv.org/pdf/2111.03570) constrain a classical continuous field independently of the rule choosing the flag. Reproducing the nominal full records needs .441369405 units from outside the receiving arm per launch on average. A [cross-feed construction](budget-assisted.csv) attains it. This conclusion requires the same preparation, full energy accounting, a balanced mixer and quantitative calorimetry. A coherent state with discrete absorption also exceeds a raw wave budget.

Run budget.py and budget_plot.py. Seeds 3204000–1. [Field identities](budget-fields.csv) within $10^{-9}$, [transport LP](budget-check.csv) within $10^{-7}$. [Means](budget-model.csv) · [Scan](budget-scan.csv) · [Broken cases](budget-broken.csv) · [Coherent control](budget-coherent.csv) · [Quadrature](budget-quad.csv) · [Recorded cells](budget-cells.csv) · [Simulated test](budget-test.csv) · [Design](budget-design.csv). Reject mean assistance at most .10 for the adjusted capped difference above .20 at 4,096 independent launches per setting. Allow .01 bounded error per reading and .020 remaining bias. The simulated one-sided 99% lower limit is .27004. Next remove reliance on a trusted output measurement of all recombined wave energy by testing equivalent pads under rotations.

## 32E · Do identical calorimeters change the energy bound?

28 December 2026 UTC · [Source a1531fe](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a1531fe28832cb2ffdfe5e68e456e85f6622f5ba) · [Frozen comparison 52a5b25](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/52a5b25ad37c703af3ece5418f81b19fda19bcf8) · [Closest result and search log](axes-protocol.md) · [Finding, derivation and test](axes.md) · [Data](axes-data.csv) · [Solver](axes.py) · [Plot](axes_plot.py)

[Proof and uncertainty](axes-proof.md) · Use the classical Stokes constraint (Goldberg Eq. 15), the signed-sum bound of Evans and Wiseman Eq. (6) and [30M](../Absorption/triple-proof.md). With complete capture and redistribution in every basis the specified mixture requires .18645 energy units of transfer per launch. All three single-unit winner frequencies remain free. Excess hidden brightness and downstream loss defeat the uncalibrated test.

Run axes.py and axes_plot.py. Seeds 3205000–1. [Complex fields](axes-fields.csv), [sphere mesh](axes-mesh.csv), [numerical programs](axes-lp.csv), [models](axes-model.csv) and [figure values](axes-curve.csv). Identities $10^{-9}$ and optimization $10^{-7}$. [Trial readings](axes-trials.csv), [cells](axes-cells.csv), [controls](axes-test.csv), [power](axes-design.csv). Reject mean transfer at most .08 for measured score above .14, 8,192 independent launches, .01 downstream loss and .020 bias. Simulated one-sided 99% lower limit .14634. Next compare the continuous minimum to known hemisphere models.

## 32F · Does the minimum select the qubit's angular law?

28 December 2026 UTC · [Source 9797263](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9797263217d5a2851638f52bd698a3ddc87bb64f) · [Frozen comparison 0d07b2b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0d07b2b8887aff3bafc4e5e453341e84d6e29f59) · [Closest result and search log](hemisphere-protocol.md) · [Finding, derivation and test](hemisphere.md) · [Data](hemisphere-data.csv) · [Solver](hemisphere.py) · [Plot](hemisphere_plot.py)

[Proof](hemisphere-proof.md) · Apply the Kochen–Specker cosine model (Leifer Example 4.6) and the odd hemisphere transform (Gautier and Le Pennec Prop. 5). The pure target selects the ensemble among minimum-cost models. The cost alone leaves every ensemble possible. Physical identification of the direction would force mean polarization 2/3. With perfect alignment and the target rates the cost is 1/3 instead of 1/4.

Run hemisphere.py and hemisphere_plot.py. Seeds 3206000–1. [Mesh](hemisphere-mesh.csv) to .0005, [harmonics](hemisphere-spectrum.csv) to $10^{-9}$, [disk checks](hemisphere-disk.csv), [costs](hemisphere-curve.csv), [samples](hemisphere-test.csv), [design](hemisphere-design.csv). Reject exact minimum for absolute moment discrepancy above .080 at 16,384 independent launches per sample with .020 bias. Size below .00549 under the stated calibration. Next screen the three-port generalization against known impossibility results for symmetric state models.

## 32G · A forbidden brightest port

28 December 2026 UTC · [Source 0cee8f2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0cee8f2ccc567d7dbe623bb8476b78781a5aad28) · [Frozen comparison 1eeef99](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1eeef993219b9e3694a157a6d08e3dbe1bd5af0d) · [Closest result and search log](third-protocol.md) · [Finding, derivation and test](third.md) · [Data](third-data.csv) · [Solver](third.py) · [Plot](third_plot.py)

[Proof](third-proof.md) · [Fixed design](third-design.md) at [f9ebf9b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f9ebf9bb3e90db2895e8b7a9afb11045c5b537d7). Rudolph's §III already identifies forbidden outcomes for his cutoff family. A finite cover now excludes all setting-independent distributions of pure hidden waves choosing a largest share, including contextual ties and .001 per-port errors. A fully mixed pulse with programmed ties defeats the pure-field premise.

Run third.py and third_plot.py. Seeds 3207000–1. [Mesh and random challenges](third-challenge.csv), [failed angles](third-edge.csv), [Haar checks](third-haar.csv), identities within $10^{-9}$. [Counts](third-counts.csv), [controls](third-test.csv), [binomial limits](third-size.csv). Reject for at least 225 sole hits in 32,768 tests and at most 12 in 524,288 probes. Requires .95 conditional registration and .0005 propagated exception budget. Simulated photon counts 322 and 1, size bound .0000184 excluding calibration failure. Next allow partially coherent waves without programming exact isotropic ties.

## 32H · The third port with unresolved modes

28 December 2026 UTC · [Source 089ff6d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/089ff6d5a3b2a60490565f50d524ddfaec8b0419) · [Frozen comparison 2e6ef94](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2e6ef945962a63cce5cb30900078d6673868ad7f) · [Closest result and search log](mixed-protocol.md) · [Finding, derivation and test](mixed.md) · [Data](mixed-data.csv) · [Solver](mixed.py) · [Plot](mixed_plot.py)

[Proof](mixed-proof.md) · [Test](mixed-design.md) at [2afe607](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2afe6077ebd0cda124d323c80616bc884ddab10e). Allowing a general optical coherency matrix changes Rudolph's rank-one premise (§III). Four rank-two waves reproduce the earlier 65 settings with unique winners. With a scalar transverse block a second comparison bounds the ratio of winning arcs by .344042 versus the photon .465116. Unequal backgrounds evade it even when every dark outcome is excluded.

Run mixed.py and mixed_plot.py. Seeds 3208000–1. [Modes](mixed-states.csv) and [isotropic addition](mixed-noise.csv) to $10^{-9}$, [arcs](mixed-arcs.csv) to $2/n$, [curves](mixed-curve.csv), [failed extensions](mixed-controls.csv). [Records](mixed-records.csv), [scores](mixed-test.csv), [design](mixed-size.csv). At 524,288 launches per arm reject the equal-background rule for sole-hit score above .0045 under .001 bias and .95 conditional registration. Simulated photon score .00906. Next relax equality and test a uniform lower bound on both transverse deficits.

## 32I · What two random rivals require

28 December 2026 UTC · [Source 7cf9adc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7cf9adc94c3110473765aa029623841ad76c21ec) · [Frozen comparison 5ac73a8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5ac73a8345db6008f48aa70a4ea9691826ac7108) · [Closest result and search log](rivals-protocol.md) · [Finding, derivation and test](rivals.md) · [Data](rivals-data.csv) · [Solver](rivals.py) · [Plot](rivals_plot.py)

[Proof](rivals-proof.md) · [Fixed count design](rivals-design.md) at [2038ac9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2038ac97c9fdcae795ec279a7e9bc8f814582d98). Standard Haar diagonal laws (Lemma 2.1 in the protocol) give a conditional $3h$ ratio bound at a suitable binary amplitude. Every uniform positive transverse deficit fails for sufficiently small $h$. Fitting all settings requires arbitrarily small deficits and a coherence-to-contrast ratio with divergent second moment. A zero deficit can break the inequality.

Run rivals.py and rivals_plot.py. Seeds 3209000–1. [Cap](rivals-cap.csv), [boundary](rivals-edge.csv) and energy checks within $10^{-9}$. [Deficit scan](rivals-scale.csv), [counts](rivals-counts.csv), [test](rivals-test.csv), [size](rivals-size.csv). Under .95 conditional registration, .000020 propagated allowance and .001 contrast-relative error, reject the .35 deficit premise for at least 5,977 weak hits and at most 10,695 binary hits out of 4,194,304 and 1,048,576. Size below .000454 conditional on calibration. The simulated photon counts are 6,454 and 10,190. Next test an independent empty auxiliary input to avoid relying on small contrast.

## 32J · A divided exit and a controlled ancillary input

28 December 2026 UTC · [Source 28aebcd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/28aebcdd5e5ae294c9508ad2b08283d93ca7bde0) · [Frozen comparison cd23c4b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cd23c4bc88d25874d705941937d802cef7740106) · [Closest result and search log](divide-protocol.md) · [Finding, derivation and test](divide.md) · [Data](divide-data.csv) · [Solver](divide.py) · [Plot](divide_plot.py)

[Proof](divide-proof.md) · Apply the two-projector inequality of Miyadera and Imai, Theorem 2, to physical beam subdivision as in Note 20. A two-sign comparison bounds the combined rate at .5 for any distribution of two-path signal matrices paying a brightest final pad with an empty auxiliary. Photon rate .625. A .006 coherent leak or an earlier branch decision reproduces all three rates. No universal payment derived.

Run divide.py and divide_plot.py. Seeds 3210000–1. [Matrix and holdout](divide-check.csv), [refinements](divide-mesh.csv), [leakage](divide-light.csv), tolerance $10^{-9}$. [Failed extensions](divide-control.csv), [all patterns](divide-counts.csv), [trials](divide-test.csv), [error budget](divide-size.csv). Reject at 2,253 sole divided hits among 4,096 independent gates with .010 propagated allowance. Requires calibrated signal errors below .008 and auxiliary fraction at most .0004 on admitted trials. Simulated one-photon count 2,477. Next ask when an earlier branch decision is a physical record in a wider interferometer.

## 32K · Does early selection preserve a late phase?

28 December 2026 UTC · [Source 629abd0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/629abd0f24c1b46128703fe8338c8d528ff52593) · [Frozen comparison 2280d4f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2280d4ff736f522bcb603233e930635370a71e6f) · [Closest result and search log](deadline-protocol.md) · [Finding, derivation and test](deadline.md) · [Data](deadline-data.csv) · [Solver](deadline.py) · [Plot](deadline_plot.py)

[Proof](deadline-proof.md) · The common-fraction argument appears in the Wheeler delayed-choice manuscript pp. 2–3. Allow localization specifically on the losing first sign. The fixed-timing bound fails and the direct rate plus fresh phase response is at most 1.5. An inaccessible copy kills the response. A label that preserves the waves or a coherently reversed copy can pass.

Run deadline.py and deadline_plot.py. Seeds 3211000–1. [256 tables](deadline-vertices.csv), linear programs within $10^{-7}$, [memory check](deadline-memory.csv) within $10^{-9}$. [Patterns](deadline-counts.csv) · [models](deadline-test.csv) · [tails](deadline-size.csv). With .005 combined bias reject at 219,808 successes out of 262,144 gates. The simulated photon scored 220,835. A 1% vacuum component lowers the expected score below cutoff despite one passing draw. Next use direct energy accounting at an inverse to remove the timing categories.

## 32L · Changing the winning pad costs a perfect return

28 December 2026 UTC · [Source 5ed1999](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5ed1999c155801b7289b0ef4731e4bcfd56ed696) · [Frozen comparison cf70e09](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cf70e09fc6debbb6a9079fa6018966e8c077315d) · [Closest result and search log](returngap-protocol.md) · [Finding, derivation and test](returngap.md) · [Data](returngap-data.csv) · [Solver](returngap.py) · [Plot](returngap_plot.py)

[Proof](returngap-proof.md) · Guan, Fang and Ying Lemma 1 is the geometric inequality. For a calibrated inverse the sharp blue-payment coefficient is .158494 at the selected two-blue reference. The capped energy test allows arbitrary prior redistribution and brightness. A return meter that itself transfers everything to a brightest exit can hide all residual energy.

Run returngap.py and returngap_plot.py. Seeds 3212000–1. [Fields](returngap-waves.csv) within $10^{-9}$, [optimized inputs](returngap-optimum.csv) within $10^{-7}$, [mesh](returngap-mesh.csv), [curves](returngap-curve.csv), [controls](returngap-control.csv), [occupations](returngap-counts.csv), [simulations](returngap-test.csv) and [design](returngap-size.csv). Reject if the capped difference exceeds .016 at 32,768 launches per setting with .004 bias. The simulated photon difference was .03223. Next divide the matched return into extra physical ports.

## 32M · Test both decisions with the same three-path input

28 December 2026 UTC · [Source 5c2d55b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5c2d55bbf223fa61a1b14404e0957a27b00316a1) · [Frozen comparison a2084bb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a2084bb205f664268e3eda6b7d5ee0291434505e) · [Closest result and search log](fan-protocol.md) · [Finding, derivation and test](fan.md) · [Data](fan-data.csv) · [Solver](fan.py) · [Plot](fan_plot.py)

[Proof and detector](fan-proof.md) · Set-coherence Eqs. (6),(8) supplies the minimax geometry. A sharp threshold controls simultaneous wins for two optimized mismatched outputs and $k$ equal matched daughters. One auxiliary input suffices at small probabilities. In the tested six-pad version the ideal comparison is .50 versus .54. This replaces an analog meter with three controlled empty inputs. A coherent leak, an unoptimized basis or advance selection can each break it.

Run fan.py and fan_plot.py. Seeds 3213000–1. [Fields](fan-waves.csv) within $10^{-9}$, [grids](fan-mesh.csv), [optimization](fan-optimal.csv) within $10^{-6}$, [adversarial fields](fan-adversary.csv) and [auxiliary leakage](fan-leak.csv). [All patterns](fan-counts.csv) · [trials](fan-test.csv) · [confidence](fan-size.csv). With .010 amplitude-norm tolerance and .005 propagated exceptions, reject at 33,489 successes on 65,536 independent gates. The one-photon simulation gave 34,004. No measurements. Retire brightest-pad selection. Next revisit the unit itself with a phase-sensitive boundary comparison.

## 32N · Can a lasting electric change fix a radiation action?

28 December 2026 UTC · [Source 8ba444b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8ba444b519d590380968e622aad0e64ba0135aae) · [Frozen comparison b4dbf06](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b4dbf06961f96b8d46b78c7f18a536c7f1450032) · [Closest result and search log](memory-protocol.md) · [Finding, derivation and test](memory.md) · [Data](memory-data.csv) · [Solver](memory.py) · [Plot](memory_plot.py)

[Maxwell and quantum comparison](memory-proof.md) · [All-angle proof](memory-sky.md) · [Exploratory extension](memory-extension.md) at [aa684a7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/aa684a7540ef58d8fb5b88cd2dff9642347c1910). Artru Eqs. (3.1)–(3.3), Pasterski §4 and Stodolsky Eqs. (15)–(16) give the radiation background. Two prescribed charge histories match endpoint data, electric memory, first moment and angular energy. Their finite-band actions differ. A common brake gives finite full actions strictly ordered in every direction except the poles. The integer lower bound for the sky difference is .07072 in units of $Q^2/(16\pi^2\epsilon_0c)$. No fixed payment follows.

Run memory.py, [memory_sky.py](memory_sky.py) and memory_plot.py. Seed 3214000. [Time steps](memory-step.csv), [range](memory-range.csv), [spectrum](memory-curve.csv), [band](memory-band.csv) and [cutoffs](memory-ir.csv). Algebra tolerance $10^{-9}$, [full check](memory-full.csv) $10^{-5}$, [integer certificate](memory-certificate.csv), [sky estimate](memory-sky.csv). [Synthetic test](memory-test.csv) rejects equal mean band scores above .14 at 2,048 launches per motion and .03 bias per group. Extra drift can imitate the result. Next test a phase winding coupled to an actual charge reservoir.

## 32O · Does one turn guarantee one clean excitation?

28 December 2026 UTC · [Source 241a4ea](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/241a4ea5d2a9adcc8b85fc38fcc037a35a6fab59) · [Frozen comparison bf8350c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bf8350ce24a924d161d78de5ff6b9f958a9d2cd2) · [Closest result and search log](leviton-protocol.md) · [Finding, derivation and test](leviton.md) · [Data](leviton-data.csv) · [Solver](leviton.py) · [Plot](leviton_plot.py)

[Derivation](leviton-proof.md). Keeling et al. Eqs. (4)–(9), Dubois et al. Eqs. (6)–(8) and (17) and the Fourier degree formula give the ingredients. Degree counts net electrons in a free filled chiral sea. Harmonic disk cost counts particles plus vacancies on average. Equal voltage powers allow 0 versus .1296 probability of an extra pair. Units, exclusion and the reservoir remain inputs.

Run leviton.py and leviton_plot.py. [Refinement](leviton-step.csv), [finite sea and empty control](leviton-finite.csv), [synthetic test](leviton-test.csv). Tolerance $10^{-9}$, seed 3215000. Eight-level hole contrast above .06 rejects equal rates with .01 bias and 2,048 independent preparations per drive. The next count is in density modes.

## 32P · How many waves does a single electron make?

28 December 2026 UTC · [Source 9fc3ace](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9fc3ace9fb7636216898c3260c03583847366bc5) · [Frozen comparison df851a4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/df851a4c889fa2fc7f84652637f35f22e86cc507) · [Closest result and search log](ripples-protocol.md) · [Finding, derivation and test](ripples.md) · [Data](ripples-data.csv) · [Solver](ripples.py) · [Plot](ripples_plot.py)

[Proof](ripples-proof.md). Cabart et al. Appendix A, von Delft and Schoeller §§2, 4 and 7. The known coherent voltage rule gives identical joint counts for the matched pulses. The signs differ. One net charge can carry no neutral oscillator quanta. A passive resonant converter is an additional physical assumption.

Run ripples.py and ripples_plot.py. [Amplitudes by grade](ripples-level.csv), [tails](ripples-tail.csv), [refinement and broken signs](ripples-step.csv), [synthetic test](ripples-test.csv). Tolerance $10^{-9}$, seed 3216000. Over .40 silence rejects one fixed in-band quantum with .03 bias and 256 resets at .8 efficiency. Next remove the voltage restriction.

## 32Q · Which extra electron gives one wave quantum?

28 December 2026 UTC · [Source 8c5b481](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8c5b4814c77d958c1f30a4c0af0b031b638dce17) · [Frozen comparison d2796fe](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d2796febeccae3f08ee6fad48631fb03c11e9362) · [Closest result and search log](orbital-protocol.md) · [Finding, derivation and test](orbital.md) · [Data](orbital-data.csv) · [Solver](orbital.py) · [Plot](orbital_plot.py)

[Proof](orbital-proof.md). Schneider et al. Eq. (3) and Bradley et al. Eqs. (C1)–(C4) already contain the basis change. A single extra electron without original vacancies gives one wave quantum surely only one rung above the charged ground state. For eight equal harmonics the best exact yield is 2/9. A passive converter and a separately selected orbital are inputs.

Run orbital.py and orbital_plot.py. Seed 3217000, tolerance $10^{-8}$. [Hops and cycles](orbital-cycles.csv), [counts](orbital-grades.csv), [independent optima](orbital-target.csv), [synthetic test](orbital-test.csv). With .02 absolute bias and 256 independent grade-two launches, more than .15 two-or-more fundamental counts rejects a guaranteed single. Next allow every spectral shape for a fixed time gate.

## 32R · How much of a single quantum fits in a time gate?

28 December 2026 UTC · [Source 0b321e7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0b321e7cd1491ca57582191ea768d0460719e22f) · [Frozen comparison bad801d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bad801d9d95e0af51b2c0f6be23e88dcc8c871c8) · [Closest result and search log](arc-protocol.md) · [Finding, derivation and test](arc.md) · [Data](arc-data.csv) · [Solver](arc.py) · [Plot](arc_plot.py)

[Proof](arc-proof.md). Schneider et al. Eq. (3), Arcozzi et al. §2.3, Grebenkov (3.15)–(3.17) and Busch et al. (1)–(4). The exact positive-frequency restriction operator bounds all covariant clocks with faithful number selection. A three-term expansion isolates the imaginary contribution. At 1/16 numerics give 17.74%, with an analytic ceiling below 19.4% per launch under the no-hole source assumption.

Run arc.py and arc_plot.py. Seed 3218000. [Harmonics](arc-spectrum.csv), [cells](arc-time.csv), [narrow gates](arc-asymptotic.csv), [Gram controls](arc-readout.csv), tolerance $2\times10^{-5}$. [Synthetic test](arc-test.csv) rejects above .254 with .02 bias and 2,048 launches. Next impose a uniform bound on the mean input energy.

## 32S · Do two sources buy the same timing for the same mean energy?

28 December 2026 UTC · [Source 0ac8a4f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0ac8a4f48439be990ba30736d5bed45473cfa5c4) · [Frozen comparison eff4a89](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/eff4a890d49dc848df8f31740c66bceca3dee0b2) · [Closest result and search log](energygate-protocol.md) · [Finding, derivation and test](energygate.md) · [Data](energygate-data.csv) · [Solver](energygate.py) · [Plot](energygate_plot.py)

[Proof](energygate-proof.md). Ilyin et al. Theorem 2.1 and the critical torus expansion (3.15) supply the methods. The low-budget optimum uses the silent charged state. At two steps, the no-vacancy source gives at most three gate widths in probability. A directly prepared single has no uniform ratio bound at the same mean. [Exploratory question](energygate-extension-protocol.md) at [bb3ca82](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bb3ca82d82e35d0ec07c18be3cc895730a135d8f) fixes the higher-order comparison after the first control.

Run energygate.py and energygate_plot.py. Seed 3219000. [Optimization](energygate-search.csv), [widths](energygate-step.csv), [control](energygate-direct.csv), [refinement](energygate-extension.csv). Tolerance $10^{-7}$. [Synthetic test](energygate-test.csv) rejects above .13 with .01 upward error and 4,096 launches. Account for vacancies next.

## 32T · Can rare vacancies explain an excess in the gate?

28 December 2026 UTC · [Source b410d12](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b410d12e9b3a9f034f7eaaae77d6efe143a66dd3) · [Frozen comparison 398c999](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/398c9997126e440d580ead493545ba2303dd3ce9) · [Closest result and search log](vacancy-protocol.md) · [Finding, derivation and test](vacancy.md) · [Data](vacancy-data.csv) · [Solver](vacancy.py) · [Plot](vacancy_plot.py)

[Proof](vacancy-proof.md). Wood and Gambetta Proposition 1 and Landau–Pollak Theorem 1 in the cited formulation give the background. Vacancy population divided by gate fraction controls the asymptotic effect of preparation errors at fixed mean grade. A prior binary check can remove interference while preserving energy and keeping both records.

Run vacancy.py and vacancy_plot.py. [Hops](vacancy-hops.csv), [time resolution](vacancy-step.csv), [rare mixtures](vacancy-rare.csv). Seed 3220000, tolerance $10^{-8}$. [Test](vacancy-test.csv) rejects equal rates above .02 contrast with .005 bias and 32,768 launches per arm. An unmodeled disturbance can imitate this. Next test large rings and finite low-frequency detection.

## 32U · Does a sure wave quantum survive a long ring?

28 December 2026 UTC · [Source ba55bbb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ba55bbb4bbaeddb44147fed09c600497a1e20a40) · [Frozen comparison 372e9bb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/372e9bb4ca6200ae76af2168de467bba55a70c51) · [Closest result and search log](longring-protocol.md) · [Finding, derivation and test](longring.md) · [Data](longring-data.csv) · [Solver](longring.py) · [Plot](longring_plot.py)

[Proof and ties](longring-proof.md). Schneider et al. Eq. (3), Ford Theorems 1.1–1.2 and Finch pp. 1–2 give the prior laws. The optimal visible single approaches .8284995 at an energy ratio $1+\sqrt e$. The true single at that energy disappears. The distinction requires a sharp threshold with perfect collection above it.

Run longring.py and longring_plot.py. [Enumeration](longring-enum.csv) tolerance $10^{-10}$, [sizes](longring-step.csv), [limit](longring-limit.csv), [sample](longring-test.csv) seed 3221000. At first resolved index 64 reject above .8885115 with .02 upward bias and 2,048 resets. Next vary passive collection.

## 32V · Can passive loss improve the one-count rate?

28 December 2026 UTC · [Source 4668287](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/466828710f193f7feb7063c4b715c3759a48b7cf) · [Frozen comparison d8442dc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d8442dcac49998b1591f1a8e579d161c77430dd0) · [Closest result and search log](filter-protocol.md) · [Finding, derivation and test](filter.md) · [Data](filter-data.csv) · [Solver](filter.py) · [Plot](filter_plot.py)

[Proof](filter-proof.md). Ford Theorems 1.1–1.2 give the generating function and cycle law. At two steps, losing half the fundamental power raises apparent singles from .50 to .75. For modes above one third of the available energy, a threshold with one partial edge is optimal and its gain vanishes at large grade. A general upper bound excludes certainty. The unrestricted sharp maximum is unresolved.

Run filter.py and filter_plot.py. Seed 3222000, [partition and derivative checks](filter-check.csv) to $10^{-8}$. [Optimization](filter-opt.csv) and [synthetic test](filter-test.csv). A contrast above .12 rejects equality with .025 bias and 1,024 launches per arm. Next ask whether the single has a definite temporal mode.

## 32W · When does one count give a definite visible wave?

28 December 2026 UTC · [Source 148612e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/148612e42873ec65b579fcd61da4c98047a11ed1) · [Frozen comparison 0f296b6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0f296b6c1a999436339bdd9f468148bc31d991c1) · [Closest result and search log](purity-protocol.md) · [Finding, derivation and test](purity.md) · [Data](purity-data.csv) · [Solver](purity.py) · [Plot](purity_plot.py)

[Proof](purity-proof.md). Schneider et al. Eq. (3) and Knirsch et al. Lemma 2.1 imply a geometric amplitude tail for exact purity. At a sharp positive threshold the large-ring optimum is .52761 under this requirement. The unrestricted count optimum is .82850 and its maximizing grade has vanishing purity. Slow waves retain spectral information.

Run purity.py and purity_plot.py. [Finite checks](purity-check.csv) at $10^{-9}$, [curves](purity-curve.csv), [limit](purity-limit.csv). Seed 3223000. [Pair records](purity-record.csv) and [test](purity-test.csv) use 16,384 attempts per arm and .005 bias. A contrast above .03 rejects equal interference rates for common and independently randomized phases. Next bound approximate purity.

## 32X · Can high counts and high purity coexist within measurement error?

28 December 2026 UTC · [Source b5436bd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b5436bd63990b685bfda416d0eb1e864aaf79800) · [Frozen comparison 1ec79f2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1ec79f20296265cc11bdaa4e5df8076124da9ed3) · [Closest result and search log](ratepurity-protocol.md) · [Finding, derivation and test](ratepurity.md) · [Data](ratepurity-data.csv) · [Solver](ratepurity.py) · [Plot](ratepurity_plot.py)

[Proof](ratepurity-proof.md). Wei and Goldbart following Eq. (5) and Meyer-Scott et al. Eqs. (22)–(23) give the overlap background. A bound using orthogonal total-energy sectors survives arbitrary mixtures of vacancy-free orbitals. At first visible harmonic 64 and singles at least .820, purity is below .59123. Near the long-ring count optimum even coherent packets lose purity.

Run ratepurity.py and ratepurity_plot.py. Seed 3224000. [Rational calculation](ratepurity-certificate.csv), [challenges](ratepurity-check.csv) at $10^{-9}$ and [synthetic records](ratepurity-test.csv). For independent copies, .9 efficiency per output and .001 bias in each rate, reject if singles exceed .824 and opposite-output coincidences fall below .10731 per attempted pair. Use 524,288 launches plus 524,288 pairs. Next challenge the sharp threshold assumption.

## 32Y · Does the two-rate bound tolerate a gradual response?

28 December 2026 UTC · [Source dff1789](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/dff1789b5b4cc65e435e7bea819909e82e8b6d59) · [Frozen comparison 424dd68](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/424dd6849e9de916da50c73f5fc447f30b7f65da) · [Closest result and search log](ramp-protocol.md) · [Finding, derivation and test](ramp.md) · [Data](ramp-data.csv) · [Solver](ramp.py) · [Plot](ramp_plot.py)

[Proof](ramp-proof.md). Degiovanni et al. Eqs. (12)–(13) and Meyer-Scott et al. Eqs. (22)–(23) give the vacuum coupling and partial trace context. The separated energy array survives independent losses, including a lost and a collected quantum of the same frequency. A weighted transmission error of .001 still allows a bound. At .010 this method gives none.

Run ramp.py and ramp_plot.py. [Rational bound](ramp-certificate.csv), [binomial checks](ramp-check.csv) to $10^{-9}$, [packet tests](ramp-state.csv), [synthetic records](ramp-test.csv) seed 3225000. Reject when singles exceed .824 and coincidences fall below .09285 with .001 additional rate bias and 524,288 independent trials per estimate. This requires a tail calibration, energy cutoff or a further argument.

## 32Z · Calibrate a finite band

28 December 2026 UTC · [Source 7afb4f5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7afb4f5cb4c34ec498ffe1d197d84b8a71ccb52c) · [Frozen comparison 072d4a3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/072d4a33388afbba19ef375f33b3c85ff5bb9cfe) · [Closest result and search log](finiteband-protocol.md) · [Finding, derivation and test](finiteband.md) · [Data](finiteband-data.csv) · [Solver](finiteband.py) · [Plot](finiteband_plot.py)

[Proof](finiteband-proof.md). Ford Theorem 1.3 and Cantelli Theorem 2.1 as cited in the protocol bound high-grade counts after independent marking. The finite-band ceiling lies below the last term in the coherent purity estimate. No source energy bound is required. [A finite sample cannot bound the unrestricted mean](finiteband-outlier.csv).

Run finiteband.py and finiteband_plot.py. [Certificate](finiteband-certificate.csv), [recurrence and independent cycles](finiteband-stress.csv), [calibration](finiteband-calibration.csv), [partial channels](finiteband-partial.csv). Seed 3226000, moment tolerance $10^{-9}$. Same rejection as 32Y with an additional .001 simultaneous calibration risk, assuming number resolution and uniform post-herald efficiency. Next check where the quantum action scale enters the ring itself.
