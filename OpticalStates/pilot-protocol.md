# 39P · How much can one unknown pulse tell a controller?

29 December 2026 UTC · [Source 68a63e2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/68a63e2113758ad7c5c472d5885e9561c8880fc2) · [Five-bit comparison](message.md)

## Prior art before calculating

* [Katz, Samorodnitsky and Kochman, IEEE Transactions on Information Theory 2024](https://doi.org/10.1109/TIT.2023.3333414), [Theorem 2(1), p. 9 and Theorem 3, pp. 12–13](https://arxiv.org/pdf/2311.02366#page=9). The optimal posterior loss for two pure states with a cost convex in the Bhattacharyya function is established, including an ideal coherent detection limit. Squared error on a sign is in that class. Followed the [Allerton version](https://allerton.csl.illinois.edu/files/2022/12/2022-178-paper_5866.pdf) and its Dolinar references to the expanded version. [Rubio and Dunningham, Eqs. (6)–(9)](https://arxiv.org/pdf/1906.04123#page=2) give the quadratic estimation approach via the Bayesian observable, tracing back to Personick.
* [Van Enk, Phase measurements with weak reference pulses, 2002 manuscript](https://arxiv.org/pdf/quant-ph/0207142#page=1), Eqs. (1), (5), (9)–(10), treats the same opposite signs, shared unknown phase and coherent reference. The criterion there is decision error. [Bai et al., December 2026 preprint](https://arxiv.org/abs/2612.01825), Eqs. (1)–(6), considers shared phase diffusion and a finite transmitted budget. The device and criterion differ. [Berry et al., Eqs. (2.12)–(2.15)](https://arxiv.org/pdf/1409.7877#page=3) use binary testing and fidelity to bound waveform estimation.
* Screened public search, arXiv text and citation trails backward and forward. The binary discrimination and estimation principles are prior work. Apply them to the logarithmic return objective and compare a finite reference with an external clock. No claim of priority for a finite-reference formula. The search is incomplete and journal full text was not required where manuscripts were available. Query 7 returned no entries. Some queries returned only irrelevant material.

## Fix the comparison

1. Keep the price, waveform ball and absolute cost tolerance of 39O. A receiver sees a coherent state, has no source record, and chooses a classical reply. Allow all measurements and unlimited reply descriptions to get a lower bound, even granting access to the complete incoming mode. Compare an ideal external phase standard, a finite coherent reference sharing a uniformly random global phase and no reference. The target is in the sender's frame. Separate strict guarantees, chance of exceeding tolerance, and worst-case expected excess.
2. Start with either sign of the unit step reversal used in 39O, then require the same test on **every** common amplitude from zero to one. Work in received photon units for the strongest inputs. Compare a mean of one photon in the signal with an equal reference, an ideal reference, two and four independent preparations or scaled energies. Hold out a 3 to 1 imbalance at fixed total budget. Include loss, a missing phase standard and a hard sign decision as controls. Do not assume that measuring a whole mode is physically possible by the cut. Distinguish an optical encoding of a classical label from a compactly supported physical field.
3. Enclose the return cost coefficient with the existing residual argument. Check the quantum result by a separate finite calculation using number states and the quadratic estimation equation. Require absolute agreement to $10^{-8}$ in normalized risk after bounding truncation. For a realizable balanced example report observable probabilities, calibration, a precision or trial target and what the comparison could refute. All numbers are predictions.

## Queries

~~~text
1 quantum hypothesis testing minimax waveform estimation coherent state binary mean square loss optimal estimator Personick binary
1 quantum Ziv Zakai waveform estimation coherent pulses fidelity Tsang two point lower bound distortion signal reconstruction
2 quantum state discrimination optical coherent pulses BPSK general receiver homodyne detector phase reference Helstrom equations Dolinar finite phase reference
2 site:arxiv.org Helstrom coherent state BPSK mean square error discrimination MMSE optical communications Dolinar 2026
3 one copy coherent waveform estimation finite message feedback controller regret optimal optical pulse shaped energy time boundary inverse frequency norm quantum measurement
3 quadratic loss finite quantum Bayesian cost two pure states exact minimax squared error binary fidelity Helstrom Personick prior zero one cost
4 binary pure quantum state estimation MMSE fidelity quantum channel Personick squared error Helstrom mean square bitcoin
4 site:arxiv.org binary pure-state quantum channel mean squared error fidelity binary MMSE observable
5 site:arxiv.org discriminating optical coherent states finite local oscillator phase reference twirling BPSK optimal discrimination |alpha> |−alpha> Helstrom global phase
5 site:arxiv.org coherent states of light finite phase reference discrimination photon-number sectors BPSK minimum error
6 quantum estimation binary quantum channel MMSE pure-state fidelity equal prior Renes Reeves Pfister
6 discrimination binary phase shift keying without shared phase reference finite size local oscillator coherent reference average error photon numbers twirl
7 site:arxiv.org "MMSE" "binary" "pure states" classical quantum channel estimation binary symmetric cq pure-state fidelities
8 site:arxiv.org binary quantum states minimum mean squared error discrimination "Personick" binary parameters quantum hypothesis testing fidelity binary cost function
9 site:arxiv.org "phase reference" "coherent states" binary relative phase discrimination optical quantum reference frame phase randomized common photon number minimum probability error van Enk
10 minimum conditional entropy pure binary quantum states squared loss MMSE fidelity single measurement optimal general class costs distinguishability arxiv
10 "Phase measurements with weak reference pulses" optical BPSK van Enk citation discrimination global phase twirling 2026
11 quantum channel optimal bit estimation pure binary states minimum mean squared error quadrature cost dichotomy quantum channels general cost Dolinar adaptive measurements BPSK Bhattacharyya
12 BPSK binary coherent states optical arbitrary cost function error probability optimal binary discrimination squared posterior variance Dolinar general costs Guha Shamai
13 "binary" pure-state "posterior" "Dolinar" convex cost Bhattacharyya optimal measurements problem two pure states filtering Renyi general cost functions
14 "weak reference pulses" van Enk phase exact solution 2002 mixed states optimum phase discriminating binary reference coherent phase randomized Helstrom Fock blocks 2005 2025
15 Katz Kochman optimal discrimination two pure states Bhatta posterior convexity Theorem renewed 2026 site:arxiv.org
15 2026 cited "Katz" "Kochman" Dolinar posterior probability BPSK optical receiver fidelity discrimination arxiv
16 "Optimal Discrimination Between Two Pure States" 2025 Katz DOI IEEE
16 site:arxiv.org posterior variance Dolinar binary coherent "Kochman" 2026 relative conviction fidelity optical pulses reference
17 binary phase-shift keying reference finite energy twirled coherent states total photon number "van Enk" optimum measurement phase randomized state reference pulse interference unambiguous 2026
17 site:arxiv.org reference pulse phase averaging coherent BPSK exact error probability "total photon number" weak pulses van Enk discrimination Fock
18 "minimum mean square error" "phase reference" binary coherent state discrimination finite local oscillator Helstrom BPSK MMSE optical energy allocation phase-averaged common phase
~~~

## Extension before any computation

A receiver told the magnitude in each binary test has extra information. For the whole amplitude interval compare the best possible single measurement with an ideal homodyne reading and a finite reply table. At full amplitude one pulse carries mean one signal photon. Count copies that the source prepares with the same amplitude, allowing collective measurement and an ideal external phase reference. Try to resolve the integer threshold at the same **expected** excess. Use a uniform proof if successful. Test a deliberately uncorrected linear readout and separate real versus quantized outputs.

* [Bickel 1981, Annals of Statistics, abstract and main asymptotic result](https://doi.org/10.1214/aos/1176345646) already studies the bounded normal mean with quadratic loss and the cosine-squared prior. Only the abstract was available for the initial screen. [Mukhopadhyay et al., review manuscript, Eqs. (8)–(10)](https://arxiv.org/pdf/2411.03850#page=4) surveys quantum van Trees. Use one joint observation in those equations. The interval and coherent displacement task require finite constants at the specific threshold. Record any numerical search for a sufficient receiver separately from its proof.

~~~text
19 site:arxiv.org van Trees bound cosine squared prior bounded parameter quantum phase estimation quantum Fisher information homodyne displacement minimax bounded intervals π^2
20 site:arxiv.org minimax bounded Gaussian mean interval cosine prior Fisher van Trees linear shrinkage estimator quantum estimation of coherent state amplitude displacement homodyne
21 bounded parameter van Trees inequality sinusoidal prior particle in box minimal classical prior Fisher quantum optimal coherent displacement cos squared minimax prior knowledge
22 minimax bounded normal mean estimator cosine prior tangent prior minimax gaussian limited interval exact risk estimator Casella Strawderman Bickel 1981 large bounds
23 bounded normal mean restricted Gaussian parameter minimax tan estimator van Trees prior asymptotic Bickel risk estimate interval cos^2 correlated shrinkage
~~~
