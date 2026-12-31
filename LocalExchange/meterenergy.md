# 69D · What the same record can cost

[Index](README.md) · [Prior work and test design](meterenergy-protocol.md) · [Program](meterenergy.py) · [Data](meterenergy-data.csv) · [Levels](meterenergy-levels.csv) · [Random](meterenergy-random.csv) · [Trials](meterenergy-trials.csv) · [Replay](README.md#replay)

**The same record can sit at different energies, even in one fixed meter.** Imagine a register with sixteen evenly spaced levels. Keep its lowest level fixed and exchange its upper levels in reverse order. All the interference seen by anyone looking only at the pulses stays the same. The amount of route information stays the same. A reader can undo the permutation. An energy meter sees the difference.

For the [four-route example](routebits.md), the least mean excitation at the full 0.0532 bits is $0.01577025\,D$, where D is the calibrated energy spacing. After the reversal it is $0.05614875\,D$. Both preparations leave the register in its ground level on 99.5505% of energy readings. Even the *average* payment is undetermined by the route geometry. An energy reading on its own reveals no route in these examples because only the phases depend on the route.

![Two independent constraints on information and two very different excited level histograms with identical interference](meterenergy.png)

## What is assumed and what changes

Use the ideal uniform train of [69B](routeguess.md). A fresh meter starts pure in its ground state. An externally driven operation controlled by the m middle route bits x writes a normalized vector $\eta_x$ into the meter without changing x. It has no other output. Assume arbitrary coherent controls over the whole word. We ask for the energy **stored in the register before reading it**. The drive must supply energy. The work and heat of preparation, control, reading and reset require their own physical dynamics.

The result is an application of the [ordered energy principle of Piccione et al.](meterenergy-protocol.md). We need to check that the interference is one of the two costs and that the optimal wave has the prescribed equal probabilities.

## Two matrices with one spectrum

Write $d=2^m$ and introduce an auxiliary vector $|\Psi\rangle=d^{-1/2}\sum_x |x\rangle|\eta_x\rangle$. This is an accounting device, independent of the rank of the physical train. The reduced states are $K_{xy}=\langle\eta_y|\eta_x\rangle/d$ and the average meter state M. They share nonzero eigenvalues p. The Holevo information is $H_2(p)$, the Shannon entropy in bits, since the conditional markers are pure.

The mean negative sign is $e=\mathrm{Tr}(KL)$ with $L=(I-\sum_i T_{f_i}/Q)/2$ from [69B](routeguess.md). Indeed $G_i$ is positive on the ideal support and changes x to $x\oplus f_i$. Moving it through the controlled write and using $G_i\rho=\rho$ gives the mean of $\langle\eta_{x\oplus f_i}|\eta_x\rangle$ over the uniform x. This is $\mathrm{Tr}(KT_{f_i})$, real by pairing the words. The other cost is $\mathrm{Tr}(M H_{\rm meter})$.

Order the eigenvalues of L increasingly as $u_j$ and the meter energies above ground increasingly as $E_j$. Use the first $r=\min(d,\dim M)$ of each, indexing from zero. In decreasing order of p the two mean costs are bounded below by $\sum_j p_j u_j$ and $\sum_j p_j E_j$. This follows by expressing diagonals in the cost bases as doubly stochastic mixtures of eigenvalues padded with zeros and using rearrangement.

These bounds are simultaneously attainable. For characters $k_j$ of L sorted by increasing cost, assign
$$
 |\eta_x\rangle=\sum_{j=0}^{r-1}\sqrt{p_j}(-1)^{k_j\cdot x}|E_j\rangle .
$$
The characters are flat and orthogonal, so every vector is normalized, every word keeps probability $1/d$, and both ordered costs are realized exactly. No optimization over controls is needed to establish existence. Each conditional state preparation can be extended to a unitary.

## Upper limits on mean sign error and energy

For caps $\epsilon,B$ take the largest entropy subject to the two linear costs. This is the classical optimization
$$
 \chi_{\max}=\inf_{a,b\ge0}
 \frac{a\epsilon+b B +\ln\sum_{j<r}\exp(-a u_j-b E_j)}{\ln 2}.
$$
The multiplier a is dimensionless and b has inverse energy units. Comparing any probabilities to the normalized exponential weights gives the upper bound by nonnegative relative entropy. The entropy maximization is concave, and for positive budgets a nearly localized distribution has strict slack. Thus the dual minimum applies, with weights proportional to the exponentials and inactive multipliers zero. They are already ordered. For zero budgets restrict to the relevant zero-cost support first. Equivalently let the corresponding multiplier tend to infinity. Degeneracies are counted with multiplicity.

With only the signs constrained and a sufficiently large register, the strict concavity of entropy gives unique ordered probabilities. They agree with [69C](routebits.md) because the costs are the same two lists of changes. **Pairing them with the lowest energies gives the least mean energy at that information ceiling.** The statement is conditional on reaching the ceiling. Observing only a low error rate permits an empty meter.

| Four routes with $\epsilon=.0015$ | Maximum bits | Least excitation for that maximum in D |
|---|---:|---:|
| 16 equally spaced levels | .053199 | .015770 |
| Same with budget .009 D | .050437 | .009000 |
| Same with budget .001 D | .011409 | .001000 |
| Two levels only | .041559 | .004500 |
| Two ground states with zero budget | .041559 | 0 |
| 16 degenerate levels | .053199 | 0 |

At .001 D even the sign constraint is slack. Conversely, a perfect record of every uniform word needs r equal to d and uniform probabilities. For this 16-level ladder that costs $7.5D$ on average and spoils half the signs. None of these means specifies an energy per event. Rescaling the Hamiltonian changes the energies continuously. A claim about action would also require a physical frequency or time and a dynamical relation.

## Attempts to break the calculation

* A permutation of excited levels alone changes the mean by $0.0403785D$ at the sign optimum. The [level table](meterenergy-levels.csv) gives each probability. Any meter unitary leaves all reduced pulse observations unchanged. The reversal uses a driven control. It is not a free operation on a nondegenerate ladder.
* Replace the initial pure superposition before writing the phases by its diagonal mixture of weights p. The conditional diagonal phase operations leave this mixture unchanged, so the meter has zero information. The overlap factors on the train are the same averages of signs. The initial state now carries excitation and entropy. Equating meter entropy with recorded information fails.
* Direct pulse and meter matrices through five interior routes check costs, uniformity and the reversal to $10^{-8}$. A separate 128 random complex markers test both lower costs. The first attempt at a separate simplex optimization accidentally omitted normalization, even giving over four bits in sixteen dimensions. It was discarded. With normalization enforced the two smallest four-route energy budgets returned line-search warnings. The [table](meterenergy-data.csv) retains the original flags. Eliminating the ground population and scaling the excited weights, with a solver tolerance of $10^{-9}$, gives convergence on all eight comparison cases within the preset $10^{-6}$ bit tolerance. The analytic dual and constructed states agree independently to $10^{-8}$.

## One measurement that distinguishes the two assignments

Use the calibrated ladder and sign-optimal preparation. Measure the level after writing on a separate arm, once on each of one million independently prepared identical trains. Below mean .035 D favor the increasing assignment, otherwise the reversal. With outcomes in $[0,15]$ in units of D and absolute bias at most .001 including missed reports, both wrong-classification probabilities are below .001. Divide by 15 and use the bounded-variable Chernoff bound $\exp[-nD_{\rm Ber}(t\Vert q)]$ in natural units at $t=.035/15$, with q equal to the biased mean nearest the threshold. This follows by bounding the exponential on the unit interval by its endpoint chord. The [simulations](meterenergy-trials.csv) use 12,000 batches, seed 69004 and five standard errors on the mean. The bound is conservative and assumes calibrated independent trials.

Use separate spectroscopy for D and a known-level response matrix for readout and any false ground reports. If missing-level ambiguity or preparation drift exceeds the bias allowance the stated error guarantee is lost. No rejection between arbitrary intermediate controls follows. A sign test alone cannot perform this classification, and calibration of the meter supplies the energy scale. Everything here is compatible with standard coherent dynamics.
