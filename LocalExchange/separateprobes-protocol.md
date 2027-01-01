# 81J · How similar can four different checks look to the target?

1 January 2027 UTC · [Source 449b2cbb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/449b2cbbbe30825aaeb5ee929bcb3c4f082a6997) · [Plan](../RESEARCH_PLAN.md)

## Claim to test

Keep [81H's private target and calibration protocol](oneblind.md). Give each of the four eigenstates its own auxiliary mode, in a product with the corresponding qubit. No assumption about the dimension or purity of these modes. What upper bound on the **mean squared overlap** with the target mode holds if both the early prediction and all matched calibrations are perfect? Try the squared cosine of $\pi/8$. Require only the target prediction to be perfect, not an early record for all inputs. Derive a version with finite errors. Try attaining it, breaking it with a shared mode, and checking whether the attaining receiver also reproduces the target sign rates.

## Prior work

* [Heinosaari, Miyadera and Tukiainen, Example 2, inequality 27 and Fig. 2](https://arxiv.org/pdf/1610.07319#page=14), [DOI](https://doi.org/10.1007/s11128-017-1541-y) already prove an optimal root fidelity $1/\sqrt2$ between programs of orthogonal sharp spin measurements with classical postprocessing. [Heinosaari and Tukiainen, Example 4, Eq. 26](https://arxiv.org/pdf/1412.0419#page=13), [DOI](https://doi.org/10.1007/s11128-015-1025-x) explicitly program spin observables with nonorthogonal states. For two pure programs the largest average squared overlap with a third state is immediately $(1+1/\sqrt2)/2$. Treat the program example as known. Here the receiver can wait, act differently after the choice and use four different tags rather than two programs. Test the arbitrary-receiver bound and the distinction between predicting and matching a fixed marginal.
* [Qubit calibration review, §7.1, Eq. 58](https://arxiv.org/pdf/1512.00104#page=22), [DOI](https://doi.org/10.1088/1751-8121/aac729) concerns joint qubit calibration. [Postmeasurement discrimination, Theorem 1](https://arxiv.org/pdf/1811.08089#page=5), [DOI](https://doi.org/10.1103/PhysRevA.99.020102) and [Chefles et al., Theorem 3](https://arxiv.org/pdf/quant-ph/0307227), [DOI](https://doi.org/10.1142/S0219749904000031) concern fixed measurements or transformations. Use standard fidelity monotonicity.
* [Bargmann invariants, Theorem 1](https://arxiv.org/pdf/2109.10006#page=2), [2026 photonic preprint, Theorem 1](https://arxiv.org/pdf/2610.06736#page=5) and [60D](angles.md) explain why general state reconstruction can need phase loops. Here try a bound without reconstructing the input. [81I](targettime-protocol.md) covers timing, side channels and two-photon calibration. These searches include cited and subsequent work where accessible and cannot establish priority.

## Registered comparisons

Try transferring the exact error curve to hypothetical checks that carry the target mode. Justify averaging before using any angle. Use a two-qubit measurement, direct spinors, random complex tags, phase changes, and independently optimized later answers, seed 81010. Verify operators within $10^{-9}$ and frequencies within .004. Compare perfect guesses with matching the actual target probabilities. Use an independently chosen calibration probe and an independent overlap run, scoring every trigger. Choose one finite-error rejection rule at .01, without optimizing the primary test on simulation results.

## Search log

~~~text
site:arxiv.org state exclusion post-measurement information two bases Gram unambiguous distinguishability exclusion trusted state guessing preparation calibration arbitrary pure input
site:arxiv.org state discrimination with postmeasurement information perfect distinguishability Gram criterion arbitrary states two subensembles compression linear independence quantum state exclusion
site:arxiv.org semidefinite program characterize state transformations of multiple pure states Gram matrix probabilistic instrument Chefles Jozsa Winter
site:arxiv.org prepare and measure quantum state overlap constraint Gram matrix SDP random number generation nonorthogonal source states fidelity 2026
site:arxiv.org HOM measurement only pairwise overlaps Gram phase distinguishability characterization pure quantum states classifying relational information cycle test Bargmann invariants
site:arxiv.org overlap bound pure states Gram phase interference antidistinguishability exclusion measurements qubit pairwise Gram phase uncertainty
site:arxiv.org semi-device independent randomness generation state dependent overlap Gram matrix loss tolerance prepare measure untrusted multiple calibrated signals discrimination 2026
site:arxiv.org "Quantifying randomness with measurement incompatibility" source noise Gram matrix imperfections leakage measurement calibration
site:arxiv.org novel tradeoff uncertainty quantum measurement guessing delay reference auxiliary mode side information quantum coin measurement tomography three states}
site:arxiv.org state exclusion "Gram matrix" multistate perfect strategy error prepared states antidistinguishability phase overlap interference common tag
site:arxiv.org prepare measure characterization qubit leaking side channel timing basis distinguishability quantum state Gram matrix exact guessing probability bound imperfect test state source auxiliary degrees of freedom
site:arxiv.org "measurement incompatibility" state discrimination "post-measurement" subensembles unambiguous discrimination optimal success probability pure states 2026
site:arxiv.org semi-device independent quantum randomness certification multiple probe states distinguishability state overlap classical untrusted measurement states leak robustness simultaneous perfect guessing 2026
site:arxiv.org multidimensional optical auxiliary modes distinguishability unambiguous discrimination basis information nonorthogonal quantum states imperfect source Gram matrix bounds
site:arxiv.org "commuting" qubits "anticommuting" observables tensor product two pauli joint measurement Bell measurement joint unsharp observables dilation noisy qubits
site:arxiv.org simultaneous measurement orthogonal qubit observables Naimark dilation joint measurements single ancilla two orthogonal spin observables Bell basis
site:arxiv.org quantum programming joint measurement approximating orthogonal Pauli observables ancilla program state CNOT Bell basis joint unsharp
site:arxiv.org measurement incompatibility "programming" qubits joint measurement Bell measurement seed state approximate position momentum uncertainty Pauli measurements approximate programmable measurement quantum
site:arxiv.org programming orthogonal spin directions nonorthogonal quantum program states measurement optimal compatibility fixed apparatus different postprocessing outcomes
site:arxiv.org prepare measure qubit input common calibration branch measurement two basis dependent source leakage auxiliary state joint premeasurement perfect prediction
site:arxiv.org "state-dependent" quantum measurement error eigenstates calibration distance squared overlap purified distance triangle inequality quantum measurement error bound fidelity
site:arxiv.org "programming" "post-processing" sharp observables fidelity nonorthogonal programming vectors bound Heinosaari Tukiainen examples MUB optimal qubit
site:arxiv.org "programming" "post-processing" qubit spin observable optimal angle nonorthogonal states multimeter fidelity bound distance programmable measurements Pauli Bell basis
site:arxiv.org universal measurement apparatus covariant phase space observables seed state programs nonorthogonal two mutually unbiased bases postprocessing programming quantum measurements upper bound fidelity two program states
site:arxiv.org post-processing assisted quantum programming optimal maximum fidelity program states mutually unbiased bases Z X Bell measurement 2026
~~~
