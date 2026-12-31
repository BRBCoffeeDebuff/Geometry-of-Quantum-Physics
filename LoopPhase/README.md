# 29 · Phase, time and the size of a transfer

[Research plan](../RESEARCH_PLAN.md) · [Earlier oscillator study](../Recoil/README.md) · [The area objection](../TemporalPaths/action.md) · [The splitter and meter route](../Fields/ladder.md)

Can a measurable area and a working clock explain a discrete energy exchange? Read the findings first, then the proofs. These are mathematical results, simulations and proposed instrument tests. Each entry below links its search record and decision. The next assignment is at the top of the [plan](../RESEARCH_PLAN.md).

## Replay

Run with Python 3.12.14 from the repository root. Pinned numerical versions are in [requirements.txt](requirements.txt). Use a disposable environment. The [verifier](verify.py) copies only Python sources, regenerates every CSV and PNG in a temporary folder and compares their SHA-256 digests to the tracked results. Plot bytes depend on font and rendering versions. Run the named scripts directly only in a disposable copy because they write their tables and plots beside the source.

~~~sh
python3 -m venv /tmp/phase-replay
. /tmp/phase-replay/bin/activate
python3 -m pip install -r LoopPhase/requirements.txt
python3 -B LoopPhase/verify.py
~~~

## 29A · The area and the energy ruler

28 December 2026 UTC · [Source 27b2d65](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/27b2d6515314ca9207d113aaafa533e3978b9740) · [Frozen comparison e5612ba](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e5612ba12a9d8e2cf4493141f8a446c5010efd29) · [Closest result and search log](loop-protocol.md) · [Finding, derivation and test](loop.md) · [Data](loop-data.csv) · [Solver](loop.py) · [Plot](loop_plot.py)

[Proof and failures](loop-proof.md) · [Exposure and score](loop-energy.csv) · [Finite calibration](loop-finite.csv) · [Truncation](loop-cutoff.csv)

The regular representation theorem (Dereziński, Theorem 4) and the one-plane Williamson reduction are prior work. A measured area and the determinant of a mean energy ellipse give a coordinate-independent candidate energy. Sharp readings confined to the prepared clock space and a full quadratic mean law force exactly this spacing. A classical phase connection, a hidden two-state meter and a sharp nonlinear calibration reproduce different subsets of the data. They defeat stronger claims. Neither the action scale nor one physical record was derived. A separate cosine reading would distinguish the three named models in 49 independent trials under the stated tight calibration. Next screen a joint clock and energy measurement that can bound mismatches with no sharpness premise.

Run <code>python3 -B LoopPhase/loop.py</code> and <code>python3 -B LoopPhase/loop_plot.py</code>. No random sampling. Nominal tolerance $10^{-9}$. Isolated replay reproduced four tables and one figure.

## 29B · Check the answer on the same trial

28 December 2026 UTC · [Source 42b386f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/42b386f955d6c0db9f470715d4176d39fa254271) · [Frozen comparison 7dfeeeb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7dfeeeb70138f8b5d6cd167fcbbd4e9aefcba4c0) · [Closest result and search log](clock-protocol.md) · [Finding, derivation and test](clock.md) · [Data](clock-data.csv) · [Solver](clock.py) · [Plot](clock_plot.py)

[Continuous score and trial data](clock-data.csv) · [Sampling](clock-sample.csv) · [Timing grid](clock-grid.csv) · [Rate error](clock-rate.csv)

Hofmann (4)–(7) and Guerlin et al. (1) supply the feedback and the conditional cosine. At random angles, twice the alarm probability equals the dephased integer disagreement even for a destructive device. The exact half-turn average needs continuous times or a bounded range with a finite quadrature. Four choices cover errors of 1 to 7. With bias at most .005 use 290 trials and reject at eight alarms for the stated 1% null. A coherent three-level example gives an impossible error estimate above 100%. Next find the sharp conclusion that survives without dephasing.

Run <code>python3 -B LoopPhase/clock.py</code> and <code>python3 -B LoopPhase/clock_plot.py</code>. Simulation seed 2912026. Quadrature order 16 and 96 against joint-state evolution with absolute tolerance $10^{-9}$. Isolated replay reproduced eight tables and two figures.

## 29C · The coherent range

28 December 2026 UTC · [Source 143d360](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/143d3608ebebc22d899611b3c8b48f04f96a4017) · [Frozen comparison 36d821c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/36d821c72333b91bf6ff139c2462ee6f9954ca23) · [Closest result and search log](coherent-protocol.md) · [Finding, derivation and test](coherent.md) · [Data](coherent-data.csv) · [Solver](coherent.py) · [Plot](coherent_plot.py)

[Sharp proof](coherent-proof.md) · [Attained boundaries](coherent-range.csv) · [Trial costs](coherent-cost.csv) · [Optional independent optimization](coherent_sdp.py)

Ozawa Theorem 7.3 covers perfect state-dependent correlation. The ordered overlap is known. For one rotating probe branch the exact range of sequential error now includes arbitrary effects, degenerate clock levels and extra labels. Three input and output levels with 25% alarms allow 33⅓% to 75% wrong on the sequential test. At bias .005 the proposed 1% versus 10% test needs 4,000 trials with the specified thresholds, compared to 290 for the chosen randomized design. Retain the coherent test for phase sensitivity. Next inspect whether the underlying translation algebra had to be assumed.

Run <code>python3 -B LoopPhase/coherent.py</code> and <code>python3 -B LoopPhase/coherent_plot.py</code>. Seed 291203. Direct tolerance $10^{-9}$ and isolated replay of 11 tables and three figures. For the optional verification add CVXPY 1.7.5, Clarabel 0.11.1 and SCS 3.4.0 in a separate environment. Run <code>python3 -B LoopPhase/coherent_sdp.py</code> and repeat with <code>--solver SCS</code>. The solver tolerance against analytical endpoints is $10^{-6}$.

## 29D · One input and two orders

28 December 2026 UTC · [Source e359124](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e359124e79685138a9d0889b528f4e14a83f6eec) · [Frozen comparison 9e601b6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9e601b6690aa2d25facc56cb26d03739c54f139c) · [Closest result and search log](order-protocol.md) · [Finding, derivation and test](order.md) · [Data](order-data.csv) · [Solver](order.py) · [Plot](order_plot.py)

[Proof](order-proof.md) · [Path and convergence](order-path.csv) · [Local stability](order-local.csv) · [Trial cost](order-cost.csv)

Digernes and Varadarajan §3.2 supply the standard multiplier result. Here only one ray is tested. With two continuous unitary groups, unit visibility of every order pair forces a signed area law on the accessible span. Finite measurements can bound a specified journey. A grating passes every integer calibration and gives 49.87% dark at a half step, versus zero for the linear mask. The eight-trial test assumes one percentage point of total bias. Ordinary coherent optics predicts both outcomes. Next ask when an independently characterized input could extend the implication from a local window.

Run <code>python3 -B LoopPhase/order.py</code> and <code>python3 -B LoopPhase/order_plot.py</code>. Deterministic spatial refinement from 128 to 2,048 cells per width. Error $3.97\times10^{-10}$ against a $10^{-9}$ target. Isolated replay reproduced 15 tables and four plots. Corrected the section number of the Białończyk reference after freezing.

## 29E · A distance that limits the next reading

28 December 2026 UTC · [Source 78cc935](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/78cc935aa8724144cd93f59c9f2b51778c4ae319) · [Frozen comparison a23e516](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a23e51627488df327c8633bbb6001e323f1c8345) · [Closest result and search log](reach-protocol.md) · [Finding, derivation and test](reach.md) · [Data](reach-data.csv) · [Solver](reach.py) · [Plot](reach_plot.py)

[Proof](reach-proof.md) · [Tail counterexample](reach-tails.csv) · [Second construction](reach_precision.py) and [results](reach-precision.csv) · [Bias](reach-bias.csv) · [Pulse errors](reach-noise.csv) · [Spectator](reach-spectator.csv) · [Counting cost](reach-cost.csv)

Neeb Theorem 5.2 supplies exact analytic continuation of the two return orbits. Almost perfect scans can fail at distant shifts. For a finite grid with exact order agreement, the ordinary linear prediction variance (Bingham, Durbin–Levinson recursion) is the sharp largest possible next dark fraction. Two explicit continuous pulse groups attain every intermediate value. Three half steps with Gaussian overlaps allow 0 to 4.5923%. The conservative noisy comparison with 30% needs 292 million heralds including calibration. No inference of one outcome or fixed action. Next test whether measuring the difference field directly can reduce this cost.

Run <code>python3 -B LoopPhase/reach.py</code>, <code>python3 -B LoopPhase/reach_precision.py</code> and <code>python3 -B LoopPhase/reach_plot.py</code>. Seeds 291205 and 291206, tolerance $10^{-9}$. Absolute error below $4.3\times10^{-14}$ in the independent Gaussian check resolved 16 ill-conditioned cases. Retain the original failures. Isolated replay of the series reproduced 22 tables and five plots.

## 29F · Subtract before counting

28 December 2026 UTC · [Source c8c61d4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c8c61d461b2ce861db47e46a19474beea622a406) · [Frozen comparison 3a721c2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3a721c2b040b2854905c434211526f88fe68390e) · [Closest result and search log](null-protocol.md) · [Finding, derivation and test](null.md) · [Data](null-data.csv) · [Solver](null.py) · [Plot](null_plot.py)

[Proof](null-proof.md) · [Counterexamples](null-fail.csv) · [Random tests](null-random.csv) · [Count design](null_cost.py) · [Gates](null-cost.csv) · [Systematics](null-summary.csv)

Guyon et al. Eq. (2) and the linear combination method of Childs and Wiebe supply the optics. The power relative to the last path alone bounds the squared residual, even with unknown scalar weights. Full collection is essential. At .00005 absolute hit-rate bias the planned direct test needs 1.44 million heralds versus 11.75 million for the best of eight separate-overlap designs. At .00015 the ranking reverses. Excludes prior detector characterization. Nothing fixes the energy of an individual event. Next examine an independent equilibrium constraint.

Run <code>python3 -B LoopPhase/null_cost.py</code>, <code>python3 -B LoopPhase/null.py</code> and <code>python3 -B LoopPhase/null_plot.py</code>. Seed 2912061, tolerance $10^{-9}$. Isolated replay reproduced 27 tables and six plots.

## 29G · Two temperatures and one mean

28 December 2026 UTC · [Source a6ace2a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a6ace2a233ad137ec222e55dd4f760052fcfede0) · [Frozen comparison 8a759b9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8a759b96d38ae067974b8bd22af84ed34ab44079) · [Closest result and search log](thermal-protocol.md) · [Finding, derivation and test](thermal.md) · [Data](thermal-data.csv) · [Solver](thermal.py) · [Plot](thermal_plot.py)

[Proof and experimental gates](thermal-proof.md) · [Sampled trials](thermal-trials.csv) · [Continuous energies](thermal-continuous.csv) · [Moment programs](thermal-moment.csv) · [Pair counts](thermal-cost.csv) · [Energy calibration](thermal-mean.csv)

Shirts Eqs. (4)–(6) give the thermal tilt and Pinelis Theorem 2.1 covers separate tails. A single score and a cold mean force the equilibrium step with a true zero anchor. The sharp two-sided bound gives a finite error test. The binary warm empty fraction is .20 for a fixed step versus 1/6 in the split example. The 17,352-pair comparison needs .002 control of the directional probability. A drifting clock copies this gap. A hidden empty-state energy and an unrelated late report defeat wider claims. Next use two deliberately prepared mixtures to examine a late report directly.

Run <code>python3 -B LoopPhase/thermal.py</code> and <code>python3 -B LoopPhase/thermal_plot.py</code>. Seed 291207, $10^{-9}$ analytical tolerance. Four mesh spacings, final optimization gap below $1.17\times10^{-6}$. Isolated replay reproduced 33 tables and seven figures.

## 29H · Two brightness settings and a later report

28 December 2026 UTC · [Source 63097b9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/63097b9e138ecc19db8612a495d5b706685286a1) · [Frozen comparison a54a7b8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a54a7b8289c0fdbe8a888299a1785914e1dcbde3) · [Closest result and search log](pulse-protocol.md) · [Finding, derivation and test](pulse.md) · [Data](pulse-data.csv) · [Solver](pulse.py) · [Plot](pulse_plot.py)

[Proof](pulse-proof.md) · [Linear programs](pulse-lp.csv) · [Fock simulation](pulse-fock.csv) · [Coherence failure](pulse-coherence.csv) · [Trials](pulse-trials.csv) · [Costs](pulse-cost.csv)

Kanamori et al. §2.2 give the squared-loss identity. The two calibrated Poisson preparations measure a transformed analog error and give a sharp uniform linear penalty for misassigned integer reports. A fixed-phase counterexample matches both histograms and fails 74.12% of the time on the randomized target. A .0002 score budget and 924,200 launches distinguish perfect reports from at least 10% wrong. The single score cannot separate 1% from 10%. Prefer 29B where feasible. A correct label can still lack any corresponding energy transfer. Next use forward and reverse heat currents to test the physical debit.

Run <code>python3 -B LoopPhase/pulse.py</code> and <code>python3 -B LoopPhase/pulse_plot.py</code>. Seeds 291208 and 291209, nominal tolerance $10^{-9}$. Isolated replay reproduced 39 tables and eight plots.

## 29I · Endpoint energy changes and reported destinations

28 December 2026 UTC · [Source fdda740](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/fdda74015320f381ee2619035f098f978f3ab2d6) · [Frozen comparison 985fabb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/985fabb91f767f4d30a6ba3da65435e5c8bd3d80) · [Closest result and search log](exchange-protocol.md) · [Finding, derivation and test](exchange.md) · [Data](exchange-data.csv) · [Solver](exchange.py) · [Plot](exchange_plot.py)

[Proof](exchange-proof.md) · [Work and label controls](exchange-controls.csv) · [Omitted mode](exchange-hidden.csv) · [Loose bounds](exchange-random.csv) · [Primary cost](exchange-cost.csv) · [Simulated batches](exchange-trials.csv) · [Simpler two-device test](exchange-label.csv)

Andrieux et al. Eq. (28) supplies the finite exchange identity. Otsubo et al. Eq. (9) gives a related variational score. Under complete thermal accounting and reversible labels, exact equality for three independent temperature rows fixes the actual endpoint changes. Equal receiver temperatures alone miss a quarter diversion in a resonant model. Cooling A alone changes reverse B rates to 4.97% and 3.02%. A two-device test needs 2,018 preparations at .001 probability bias. The broader aggregate design needs 12.69 million at .001 score bias and the random error bounds were vacuous. An unobserved thermal mode can hide 39.32% source changes. Next include the memory that makes the record.

Run <code>python3 -B LoopPhase/exchange.py</code> and <code>python3 -B LoopPhase/exchange_plot.py</code>. Seeds 2912091 and 2912092, nominal tolerance $10^{-9}$. Isolated replay reproduced 46 tables and nine figures.

## 29J · Reversing a written record

28 December 2026 UTC · [Source bbc43f7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bbc43f75861f7c9870bbe9740ae268f5b2c71475) · [Frozen comparison 31092a6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/31092a602ee0447a213c3ff2bee021d23a361880) · [Closest result and search log](memory-protocol.md) · [Finding, derivation and test](memory.md) · [Data](memory-data.csv) · [Solver](memory.py) · [Plot](memory_plot.py)

[Proof](memory-proof.md) · [Missing codes](memory-support.csv) · [Five-state memory](memory-counter.csv) · [Random gates](memory-random.csv) · [Sample size](memory-cost.csv) · [Simulated batches](memory-trials.csv)

Murashita et al. Eq. (12) and Funo et al. Eqs. (96)–(99) cover the support correction. A fresh reverse blank can hide all actual exchanges from label frequencies and energy means at every temperature. A random bit distinguishes the two specified devices with return rates 50% and 54.482%. The design uses 2,160 launches under a .001 error budget. Full energy histograms also separate them. The five-code counter works with a fresh reverse blank by symmetry. The smallest maximum weight can increase variance. The event rule and a physical reverse remain inputs. Next test whether the reverse can be implemented just on the visible states.

Run <code>python3 -B LoopPhase/memory.py</code> and <code>python3 -B LoopPhase/memory_plot.py</code>. Seeds 2912101 and 2912102, tolerance $10^{-9}$. Isolated replay reproduced 52 tables and ten figures.

## 29K · The wave that has to survive

28 December 2026 UTC · [Source ea6fc81](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ea6fc8135a3b96f197666572405792af4c1db4bd) · [Frozen comparison 4dd8a54](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4dd8a541745114a1240480aff63fd6409c7eebc5) · [Closest result and search log](reverse-protocol.md) · [Finding, derivation and test](reverse.md) · [Data](reverse-data.csv) · [Solver](reverse.py) · [Plot](reverse_plot.py)

[Proof](reverse-proof.md) · [Broken promise](reverse-broken.csv) · [Entangled checks](reverse-reference.csv) · [Hidden phases](reverse-hidden.csv) · [Thermal scores](reverse-thermal.csv) · [Sample size](reverse-cost.csv)

Zhu et al. §III A give the channel transpose by projection, Quintino et al. Theorem 2 the unitary optimum, and Song et al. Eq. (14) the thermal use of a mixed input. For one use of an arbitrary instrument, exact transposition within disjoint groups costs a normalization equal to dimension times largest group times maximum flag weight. Replacing the input proves necessity. Forward joint scores reproduce both earlier thermal gaps. One contradiction gives a 115-launch design under .001 calibration for the quarter model only. No individual selection or universal step follows. Next check overlapping arrival windows.

Run <code>python3 -B LoopPhase/reverse.py</code> and <code>python3 -B LoopPhase/reverse_plot.py</code>. Seeds 2912111 and 2912112, tolerance $10^{-9}$. Isolated replay reproduced 58 tables and eleven figures.

## 29L · A ring of overlapping arrivals

28 December 2026 UTC · [Source 319a28e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/319a28e8764362ec6f2c464b718d5566ae059ab4) · [Frozen comparison f3eaa8a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f3eaa8aa19d48947d7bd3f3177bd04bb0c85c2a8) · [Closest result and search log](overlap-protocol.md) · [Finding, derivation and test](overlap.md) · [Data](overlap-data.csv) · [Solver](overlap.py) · [Plot](overlap_plot.py)

[Proof](overlap-proof.md) · [Distant error](overlap-distant.csv) · [Cut links](overlap-links.csv) · [Sign and phase controls](overlap-sign.csv) · [Joint gates](overlap-gates.csv) · [Design](overlap-cost.csv) · [Synthetic batches](overlap-trials.csv) · [Follow-up screen](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/36439b33a57641b9c268e6a932d00ea6056bc2fc)

Tiranov et al. Eq. (6) uses positivity for unobserved fringes. The cycle spectral gap gives the opposite-pair bound. In 32 bins a .961% neighboring error permits complete reversal half a turn away. At exact agreement connected components fix the universal scaling. A Fourier allocation gives the optimal one-use normalization at finite tolerance for the replacement comparison. For eight bins the ordinary Holevo–Helstrom sign test gives 65.089% unmarked versus 75% marked, with 377 trials at .002 bias. Restricting phases to two invalidates this test. Half-filling failed for odd clocks. Next ask what a separate observer could learn about the arrival.

Run <code>python3 -B LoopPhase/overlap.py</code> and <code>python3 -B LoopPhase/overlap_plot.py</code>. Seeds 2912121 and 2912122, tolerance $10^{-9}$. Isolated replay reproduced 65 tables and twelve figures.

## 29M · How well could the surface identify an arrival?

28 December 2026 UTC · [Source 4dde301](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4dde30114ecfb91dd2ac1cba4bb5be6307b3ede2) · [Frozen comparison 3723638](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3723638044e123010ce72bd6f582f87165d80129) · [Closest result and search log](arrival-protocol.md) · [Finding, derivation and test](arrival.md) · [Data](arrival-data.csv) · [Solver](arrival.py) · [Plot](arrival_plot.py)

[Proof](arrival-proof.md) · [Independent optimizer](arrival-position.csv) · [Asymmetric tests](arrival-random.csv) · [Loss](arrival-loss.csv) · [Failures](arrival-failures.csv) · [Profile comparison](arrival-distance.csv) · [Example](arrival-example.csv) · [Sample size](arrival-cost.csv) · [Simulated batches](arrival-trials.csv) · [Profile screen](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6fbd0895858b43954e47bf702a96dfcc6433c533)

The Tomamichel–Renner uncertainty theorem, Eldar and Forney Theorem 4, and Ilyin et al. Eq. (2.25) supply the central methods. The finite cycle bound includes arbitrary auxiliary records and misrouting with an unconditional score. At 1% error across 32 bins a separate observer can guess at most 19.959%. A phase change can give just 3.125%. Perfect contrast after discarding 80% of inputs hides 80.625% guessing in the explicit absorption model. A design uses 198 probes at .002 bias to exclude half-correct guessing. Combining the two circular directions gives the optimal pointer. This limits accessible information and leaves the individual outcome rule unresolved. Next distinguish many correlated copies from independent registration.

Run <code>python3 -B LoopPhase/arrival.py</code> and <code>python3 -B LoopPhase/arrival_plot.py</code>. Seeds 2912131 and 2912132, tolerance $10^{-8}$. One optimizer non-success retained. Independent spectral and measurement checks pass. Isolated replay reproduced 74 tables and thirteen figures.

## 29N · The cost of two reports

28 December 2026 UTC · [Source e7a4ff2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e7a4ff2b43aae6c7d65e6f4b233ea8f420beb504) · [Frozen comparison 22247e9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/22247e94edf8ec22ee00edf0bda0c12cca29bf79) · [Closest result and search log](witness-protocol.md) · [Finding, derivation and test](witness.md) · [Data](witness-data.csv) · [Solver](witness.py) · [Plot](witness_plot.py)

[Proof](witness-proof.md) · [Independent fits](witness-opt.csv) · [Device comparison](witness-modes.csv) · [Random channels](witness-random.csv) · [Nonuniform links](witness-controls.csv) · [Failed controls](witness-bias.csv) · [Missing records](witness-trials.csv) · [Design](witness-cost.csv) · [Samples](witness-samples.csv)

Uffink and Hilgevoord Eq. (8) gives the overlap idea. Ozawa Theorem 1 does not cover arbitrary noisy answers. A sharp two-site bound shows that simultaneous optimal observers must agree for interior errors. Conditional independence excludes saturation. Two channels with identical signal and individual report statistics can have 15.26% or 100% agreement. A 611-pair test of a 20% shared answer mixture at .002 bias uses no hidden labels. A shared offset can imitate the effect. An exploratory search over identical independent markers gave no improvement over a cyclic profile. It supplies no proof. Next resolve the unrestricted product problem.

Run <code>python3 -B LoopPhase/witness.py</code> and <code>python3 -B LoopPhase/witness_plot.py</code>. Seeds 2912141–2912143. Tolerance $10^{-8}$. Isolated replay reproduced 83 tables and fourteen figures.

## 29O · The best two independent records

28 December 2026 UTC · [Source ed005d0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ed005d02984c4621bd0b3948c875259e32f9c2c5) · [Frozen comparison cf712ef](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cf712ef3960a56cd33066a588c77b2a7c577408a) · [Closest result and search log](independent-protocol.md) · [Finding, derivation and test](independent.md) · [Data](independent-data.csv) · [Solver](independent.py) · [Plot](independent_plot.py)

[Proof](independent-proof.md) · [Cycle matrices](independent-matrix.csv) · [Random checks](independent-random.csv) · [Search](independent-search.csv) · [Controls](independent-controls.csv) · [Rational certificate](independent-cover.csv) · [Test cost](independent-cost.csv) · [Synthetic batches](independent-trials.csv)

Mori Eq. (42) gives the single-loop variance factor. With weights chosen in proportion to the observed neighboring affinities the matrix bound controls their root mean square, yielding the optimal two-reader curve even at uneven resolution. At eight slots and 1% error mean accuracy is at most 21.53% under conditional independence, compared with 25.69% for copies. The one-report design needs 49,119 trials with .0005 bias. It cannot distinguish the matched devices of 29N. A biased prior defeats the bound. Next test higher multiplicity.

Run <code>python3 -B LoopPhase/independent.py</code> and <code>python3 -B LoopPhase/independent_plot.py</code>. Seeds 2912151–2912153 and 305, tolerance $10^{-8}$. Clean replay reproduced 91 tables and fifteen figures.

## 29P · What can a crowd remember about one arrival?

28 December 2026 UTC · [Source 83a7bbf](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/83a7bbf974d00851e0e8c81adee5619374b6f7bd) · [Frozen comparison 8dd07fc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8dd07fcc26394f389307abdf68972b48ce7b5663) · [Closest result and search log](many-protocol.md) · [Finding, derivation and test](many.md) · [Data](many-data.csv) · [Solver](many.py) · [Plot](many_plot.py)

[Proof](many-proof.md) · [Three readers](many-counter.csv) · [First correction](many-sharp.csv) · [Graphs](many-graph.csv) · [Stress test](many-random.csv) · [Phase control](many-agreement.csv) · [Design](many-cost.csv) · [Batches](many-trials.csv)

Hunter's tree comparison and the classical overlap bound in Fuchs and van de Graaf Eq. (43) give a finite upper bound and the sharp many-reader limit at a fixed graph of probes. Three readers already defeat the translated guess. On eight slots and average contrast 1/4, six distinguishable groups attain the limiting 75%. Compare uniform and concentrated interference with 480 independent same-edge pairs, rejecting the calibrated uniform device at 282 agreements. Shared drift spoils this test. Random phase masks can give the same pattern with no recorded time. Full conditional factorization was assumed. Next remove it.

Run <code>python3 -B LoopPhase/many.py</code> and <code>python3 -B LoopPhase/many_plot.py</code>. Seeds 2912161–2912163, tolerance $10^{-8}$. Clean replay reproduced 99 tables and sixteen figures.

## 29Q · Eight readers who fool every pair check

28 December 2026 UTC · [Source b5828ec](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b5828ec1ac9c3b9c85da15dd42b0802cd048a9db) · [Frozen comparison 6babbd2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6babbd24a95580870e99eb17c6096eb35cb8af8a) · [Closest result and search log](votes-protocol.md) · [Finding, derivation and test](votes.md) · [Data](votes-data.csv) · [Solver](votes.py) · [Plot](votes_plot.py)

[Proof](votes-proof.md) · [Optimization](votes-checks.csv) · [Pair marginals](votes-pairs.csv) · [Stress tests](votes-stress.csv) · [Asymptotic check](votes-asymptotic.csv) · [Two clock links](votes-clock.csv) · [Costs](votes-cost.csv) · [Batches](votes-trials.csv)

Feller et al. Eqs. (3)–(4) already separate pairwise from mutual independence. Applying Fleming's bound (Grübl and Ostermann Eq. (26)) to summed signs preserves the group limit. At fixed binary agreement and contrast the sharp finite bound uses just two adjacent absolute vote margins. All pairs of eight reports can have matching probability tables while the bright fraction changes from 53.125% to 66.667%. Require at least 2,441 successes in 2,911 named launches and 263 bright results in 424 probes to reject a product, conditional on the fixed channel and .002 bias budgets. Shared noisy copies can also pass. The time of a physical choice remains open.

Run <code>python3 -B LoopPhase/votes.py</code> and <code>python3 -B LoopPhase/votes_plot.py</code>. Seeds 2912171–2912172. Identity tolerance $10^{-10}$, optimization tolerance $10^{-7}$. Clean replay reproduced 107 tables and seventeen figures.

## 29R · Reversing a surface with one patch missing

28 December 2026 UTC · [Source c8852b0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c8852b05e8647824aa50bd9bd036a7e61213e05e) · [Frozen comparison 58ec5fc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/58ec5fcf5729a0936da17b842104d6cd8b6d8188) · [Closest result and search log](patch-protocol.md) · [Finding, derivation and test](patch.md) · [Data](patch-data.csv) · [Solver](patch.py) · [Plot](patch_plot.py)

[Proof](patch-proof.md) · [Basis and rank](patch-random.csv) · [Unrestricted optimizer](patch_sdp.py) · [Optimization results](patch-optima.tsv) · [Thresholds](patch-cost.csv) · [Controls](patch-trials.csv)

Miatto et al. Eq. (4) gives pair recovery, Nuradha et al. Eq. (5.27) the complete-graph optimization. For the stated two-sector cycle one binary state comparison gives the sharp common reversal. Identical raw signals and all the pair optima allow 71.875% or 78.738% ideal bright fraction with one patch inaccessible. In the calibrated upper device at least 749 bright in 1,036 trials challenges a perfect irreversible time record made independently on at least a quarter of launches. A corresponding phase kick duplicates every accessible prediction. No date for a choice follows. Next specify how a geometric selection rate could change recovery.

Run <code>python3 -B LoopPhase/patch.py</code> and <code>python3 -B LoopPhase/patch_plot.py</code>. Seeds 2912181–2912183. Identity tolerance $10^{-9}$ except the $10^{-8}$ rank-one endpoint check. Optional CVXPY/SCS cross-check 18 cases within $10^{-6}$. Clean replay reproduced 111 tables and eighteen figures.

## 29S · Does distance alone set a reduction rate?

28 December 2026 UTC · [Source ddf046b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ddf046bee7577cbbf31382d71a56c347ef009079) · [Frozen comparison 19a4fb2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/19a4fb27cec01830a54e06877d81c64ed8964c28) · [Closest result and search log](distance-protocol.md) · [Finding, derivation and test](distance.md) · [Data](distance-data.csv) · [Solver](distance.py) · [Plot](distance_plot.py)

[Proof](distance-proof.md) · [Copies](distance-copies.csv) · [Powers](distance-powers.csv) · [Rotations](distance-random.csv) · [Steps](distance-step.csv) · [Sampling](distance-sampling.csv) · [Test](distance-cost.csv) · [Calibration](distance-calibration.csv) · [Controls](distance-trials.csv)

Three nonorthogonal qubit marks exclude a nontrivial continuous distance-only attenuation that also multiplies over independent patches. Schirmer and Solomon Eq. (26) gives the Markov rate precursor. Schoenberg's theorem and discrete infinite divisibility classify the surviving pure-mark semigroups. Random phases realize every one. A conditional 1,370-block design challenges multiplication at 733 positives, but independent bias calibration is expensive. A physical partition or a common interaction is additional input. Next bound the fraction of perfectly readable outcomes a given kernel permits.

Run <code>python3 -B LoopPhase/distance.py</code> and <code>python3 -B LoopPhase/distance_plot.py</code>. Seeds 2912191–2912194. Direct tolerance $10^{-9}$. Clean replay reproduced 120 tables and nineteen figures.

## 29T · How soon could the record be definite?

28 December 2026 UTC · [Source ba28d62](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ba28d62365e2fec6a0b982329f94c2e45ebf9472) · [Frozen comparison 0ec89a1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0ec89a1ca1cb372994da3368af78b1a12a0fe6fb) · [Closest result and search log](when-protocol.md) · [Finding, derivation and test](when.md) · [Data](when-data.csv) · [Solver](when.py) · [Plot](when_plot.py)

[Proof](when-proof.md) · [Scheduled attempts](when-sequential.csv) · [Resets](when-reset.csv) · [Means](when-means.csv) · [Simulation](when-sampling.csv) · [Extended comparison eb4656d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/eb4656d787a7dfd139037832638bdbfa5f116eb1) · [Staged instrument](when_stage.py) · [Precision](when-stages.csv) · [Channels](when-stagecheck.csv) · [Robustness](when-channels.csv) · [Test](when-cost.csv) · [Controls](when-trials.csv)

Chefles and Barnett Eq. (3.15) and Fill Lemma 5.2 and Theorem 5.3 supply the one-time optimum and classical spectral construction. The coherent residual instrument reaches all scheduled checks. A separate staged device with controlled access to the wave realizes the entire law from launch. For eight times, after four inverse-rate units only 10.98% can be perfect reports. At most 18 opposite outcomes in 829 launches challenges 40% correct with at most .1% wrong under the calibrated assumptions. Phase noise alone gives the same unread wave. The construction imports ideal instantaneous gates and a final measurement. Next bound the cost of the gates.

Run <code>python3 -B LoopPhase/when.py</code>, <code>python3 -B LoopPhase/when_stage.py</code> and <code>python3 -B LoopPhase/when_plot.py</code>. Seeds 2912201–2912203. Probability tolerance $10^{-9}$. The ordinary precision stage failure at 64 slots remains in the table. Clean replay reproduced 130 tables and twenty figures.

## 29U · How fast can the returning wave change?

28 December 2026 UTC · [Source 0efb691](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0efb691f5d3bd97c19d754b5c7169b07944e0a23) · [Frozen comparison cd7a971](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cd7a971cc28cdc741e4f40db8e18c99f2a5a52fb) · [Closest result and search log](speed-protocol.md) · [Finding, derivation and test](speed.md) · [Data](speed-data.csv) · [Solver](speed.py) · [Plot](speed_plot.py)

[Proof](speed-proof.md) · [Angles and propagation](speed-length.csv) · [Control](speed-clip.csv) · [Trial design](speed-cost.csv)

Dive et al. Eq. (16) and Fig. 2 already show why the initial peak diverges. Fung and Chau Eq. (52) give the endpoint cost. For a bounded joint generator the entire cyclic dephasing curve has a sharp worst error, attained by one schedule and witnessed on one input, for every peak at least the rate. At unit peak and eight times, at least 49 departures in 539 launches at s = .25 challenges the calibration and cap. Phase noise incurs no unique time label. Next charge the writing of a fixed blank pointer separately.

Run <code>python3 -B LoopPhase/speed.py</code> and <code>python3 -B LoopPhase/speed_plot.py</code>. Seed 2912301. Probability tolerance $10^{-10}$, schedule tolerance $10^{-9}$ and column tolerance $10^{-8}$. The coarse integration misses the target. Clean replay reproduced 134 tables and 21 figures.

## 29V · Can a label come for free?

28 December 2026 UTC · [Source df32e3d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/df32e3d5942c78c339beb37f460ac632050ade53) · [Frozen comparison ba1aa36](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ba1aa36d639e0b01df735036d2d1db75f7540d0c) · [Closest result and search log](pointer-protocol.md) · [Finding, derivation and test](pointer.md) · [Data](pointer-data.csv) · [Solver](pointer.py) · [Plot](pointer_plot.py)

[Proof](pointer-proof.md) · [Path checks](pointer-check.csv) · [Propagation](pointer-ode.csv) · [Controls](pointer-controls.csv) · [Trial design](pointer-cost.csv) · [Optional matrix optimization](pointer_sdp.py) · [Optima](pointer-sdp.tsv)

Uzdin and Gat Eqs. (8)–(10) price a lossy embedding. Nakahira et al. solve the unconstrained symmetric discrimination problem. With a fixed blank pointer, one extra constraint on the matched output gives both the minimum endpoint cost and the price of tracking a whole curve. Some wrong answers allow useful labels for no extra motion. At four slots and four units of exposure, six matched reports in 69 launches challenge a .01 radian overhead and its calibration. Reading a label once leaves its persistence unproved. Next examine repeated inspections.

Run <code>python3 -B LoopPhase/pointer.py</code> and <code>python3 -B LoopPhase/pointer_plot.py</code>. Seed 2912401. Pointer tolerance $10^{-9}$ and length tolerance $10^{-4}$. The coarse mesh and coarse propagation can miss. Clean replay reproduced 139 tables and 22 figures. The independent 24-case optimization uses the optional environment in the proof.

## 29W · An answer at the deadline or a history of answers?

28 December 2026 UTC · [Source b7cfe87](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b7cfe87279af95ba350017ea63807a1aaffbe71a) · [Frozen comparison 3db75a3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3db75a30b4e112262d58c74b76e2f0b9e2de29fd) · [Closest result and search log](survival-protocol.md) · [Finding, derivation and test](survival.md) · [Data](survival-data.csv) · [Solver](survival.py) · [Plot](survival_plot.py)

[Proof](survival-proof.md) · [Matrix evolutions](survival-check.csv) · [Reused pointer](survival-reuse.csv) · [Trial design](survival-cost.csv)

Facchi and Pascazio Eq. (2.7) give repeated survival and Ciccarello et al. §5.8 describe diverging coupling in collision models. For fixed blank checks, prescribed residual waves and error-free lasting labels, the angular price per interval is sharp. A smooth history costs order square root of the number of equal inspections. Delaying all reports until the last check keeps the total finite but demands a growing peak. In a binary run at peak two, at least 12 reporting launches in 25 over 16 checks challenge the budget and inspection assumptions. No individual occurrence has been derived. Next replace freely controlled labels with physical time translates under energy conservation.

Run <code>python3 -B LoopPhase/survival.py</code> and <code>python3 -B LoopPhase/survival_plot.py</code>. Seeds 2912501–2912502, matrix tolerance $10^{-9}$. Clean replay reproduced 143 tables and 23 figures. Prior reports copied into fresh storage work, while simply re-reading one coherent flag fails.

## 29X · Can a surface tell when a pulse arrived and give it back intact?

28 December 2026 UTC · [Source 60b8f21](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/60b8f21d9fedb69b9237084d7036a32a96a65747) · [Frozen comparison ac8c315](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ac8c3152decd62fdb61a15da55655590b383bec5) · [Closest result and search log](translate-protocol.md) · [Finding, derivation and test](translate.md) · [Data](translate-data.csv) · [Solver](translate.py) · [Plot](translate_plot.py)

[Proof](translate-proof.md) · [Time overlaps](translate-overlap.csv) · [Fluxes](translate-flux.csv) · [Unitary checks](translate-check.csv) · [Trial design](translate-cost.csv)

Wigner's example, Miyadera and Imai Theorem 2 and Hegerfeldt p. 240 supply the conservation and positive-energy precedents. With strict additive energy conservation, exactly returned translates of a lower-bounded signal cannot leave different marks, even at higher-order zeros of their overlap. For two frequencies the angle between joint histograms limits return fidelity. Aligned sectors attain the bound. At apparatus width two gaps, 1,976 or more scores in 2,280 mixed trials challenges the calibrated model. The ideal external controller violates energy conservation on the systems being counted. No physical click or energy unit was derived. Next optimize over the unknown energy distributions.

Run <code>python3 -B LoopPhase/translate.py</code> and <code>python3 -B LoopPhase/translate_plot.py</code>. Seeds 2912601–2912602. Matrix tolerance $10^{-9}$. Clean replay reproduced 148 tables and 24 figures.

## 29Y · How good could the best finite reference be?

28 December 2026 UTC · [Source 47ac65b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/47ac65b48b89528db00e8bf2832378f7140f6391) · [Frozen comparison 13d37c6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/13d37c6d555234b94a87e4e4d40820109f62e337) · [Closest result and search log](ladder-protocol.md) · [Finding, derivation and test](ladder.md) · [Data](ladder-data.csv) · [Solver](ladder.py) · [Plot](ladder_plot.py)

[Proof](ladder-proof.md) · [Designs](ladder-designs.csv) · [Controls](ladder-control.csv) · [Fractional widths](ladder-width.csv) · [Scaling](ladder-scaling.csv) · [Trial design](ladder-cost.csv) · [Optional cone optimization](ladder_cone.py) · [Cone results](ladder-cone.tsv)

Karasawa and Ozawa Eqs. (26)–(27) give the complete NOT endpoint, and Navascués and Popescu Eqs. (32)–(34) give the POVM sine profile. With partial exchange, the optimal error follows from two alternating sequences and one angle. Widths four and five gaps give exactly the same 1.456% error at 40% frequency change. The revised two-gap design challenges the model at 945 scores in 1,097 launches. It replaces the looser width test. No label required. Next determine whether an optimal reference can actually leave usable information.

Run <code>python3 -B LoopPhase/ladder.py</code> and <code>python3 -B LoopPhase/ladder_plot.py</code>. Seeds 2912701–2912702. Matrix tolerance $10^{-8}$, optional solver tolerance $10^{-6}$. Five solver warnings retained. Clean replay reproduced 154 tables and 25 figures.

## 29Z · The same returning wave can hide different answers

28 December 2026 UTC · [Source a843317](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a843317c0c6f87cfbacfa5d18be8cb661760ea54) · [Frozen comparison c455247](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c455247082ec5179442cb37fc765d402f69fa706) · [Closest result and search log](reader-protocol.md) · [Finding, derivation and test](reader.md) · [Data](reader-data.csv) · [Solver](reader.py) · [Plot](reader_plot.py)

[Proof](reader-proof.md) · [Near the optimum](reader-near.csv) · [Random devices](reader-random.csv) · [Trial design](reader-cost.csv)

Navascués and Popescu Eqs. (32)–(34) give the adjacent-level reference calculation. Heinosaari et al. Theorem 3 characterizes unrestricted Pauli compatibility. With an energy-invariant reader and the optimal 29Y wave score, two gaps allow no sign information while three permit 81.06% correct with an identical returned channel. Even a selected answer cannot be perfect at the optimum. Near it, rare perfect answers are possible. A score of at least 58,658 in 70,866 independent launches challenges the two-gap model and its calibration. Next remove the return constraint and price the energy left in an absorbing detector.

Run <code>python3 -B LoopPhase/reader.py</code> and <code>python3 -B LoopPhase/reader_plot.py</code>. Seeds 2912801–2912802. Probability tolerance $10^{-9}$ and kernel cutoff $10^{-11}$. Clean replay reproduced 158 tables and 26 figures.
