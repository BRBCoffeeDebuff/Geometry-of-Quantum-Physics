# 76R · Where the incident energy goes

[Index](README.md) · [Prior work and test design](wheretheenergywent-protocol.md) · [Program](wheretheenergywent.py) · [Data](wheretheenergywent-data.csv) · [Populations](wheretheenergywent-controls.csv) · [Trials](wheretheenergywent-trials.csv) · [Replay](README.md#replay)

**The smallest closed memory that can make every input disappear from the returned signal must take its energy, level for level.** The origin of the two scales can differ. If the incident levels are 0, 1, 2, 3 and the memory starts its scale at 3, then the final memory must read 3, 4, 5, 6 respectively. This is a prediction about every sharp preparation, including the middle levels. Matching just the mean difference between the two extremes would be weaker.

Try a second question. If the memory gets the energy right every time, will it show the interference of a wave prepared across two levels? The right panel gives both possible answers.

![The four incident energies arrive with one constant offset. Ordinary exchange preserves a phase fringe, while an additional sign can flatten it.](wheretheenergywent.png)

In both examples start a binary memory equally mixed. Exchange the signal and the memory. In the second example also reverse the sign when both levels are high. This is an energy conserving operation. The outgoing signal always looks equally mixed. The extra sign reverses the fringe on half the shots, canceling it locally. A joint observer with more information could undo the operation. This distinction matters for [a hidden phase sign](swapsupply.md).

## Hypotheses and conclusion

Use [76Q](roomforlabels.md), a unitary $U:XC\to YZ$ with all four dimensions $L$. The independent memory $C$ starts in an arbitrary state $\sigma$ and the reduced output $Y$ is the same for every state of $X$. Suppose that for fixed finite Hermitian operators
$$
 (H_Y+H_Z)U=U(H_X+H_C),
$$
where identities on the other factor are implicit. This includes any additive conserved observable. No assertion about a transient interaction energy is needed. Write $\alpha=(\operatorname{tr}H_Z-\operatorname{tr}H_X)/L$. Then on the occupied input space $X\otimes\operatorname{supp}\sigma$,
$$
 H_Z U=U H_X+\alpha U .
$$
In particular $H_Z$ has the spectrum of $H_X+\alpha I$ **including multiplicities**. The statement concerns the observable. It places no preferred basis inside a degenerate eigenspace.

## A proof by four pairs of readings

**Remove one complication first.** If the memory is rotated by $e^{-itH_C}$, conservation says that its channel is
$$
 \Phi_t(x)=e^{-itH_Y}\Phi(e^{itH_X}x e^{-itH_X})e^{itH_Y}.
$$
This still replaces every input by a fixed output. Average over a long time to obtain the state $\bar\sigma$ with just the blocks of equal energy. In finite dimension this kills exactly the terms with nonzero frequency difference. Its support contains that of $\sigma$ since it is the sum of the positive diagonal blocks of $\sigma$. More explicitly a vector in its kernel has every energy component killed by $\sqrt\sigma$. This is a device for the proof and requires no laboratory dephasing.

Choose memory eigenvectors common to $\bar\sigma,H_C$ with probabilities $s_c$. Use energy eigenvectors for the other systems. Consider ordinary random variables $x,c,y,z$ equal to the four energy readings, with probabilities on the underlying indices
$$
 \Pr(i,j,k,l)=L^{-1}s_j\,|\langle k,l|U|i,j\rangle|^2 .
$$
Input and output labels need no simultaneous measurement of incompatible observables. Prepare the sharp inputs with these weights, then measure both outputs. Four pairs are independent.

| Pair | Reason |
|---|---|
| $x,c$ | Independent preparation |
| $x,y$ | The returned state is fixed for every input |
| $y,z$ | The second equality case in [76Q](roomforlabels.md) gives $\rho_{YZ}=\rho_Y\otimes I_Z/L$ |
| $c,z$ | The first gives $\rho_{ZE}=I_Z/L\otimes\rho_E$. Purify the dephased memory with a copy of its eigenvector index. Measuring that copy reads the prepared $c$. |

On every allowed transition $x+c=y+z$. Therefore
$$
 \operatorname{Var}(z-x)
 =\operatorname{Cov}(z-x,c-y)=0
$$
by expansion into four vanishing covariances. Both the incident and final memory indices are uniform. The constant is exactly $\alpha$, and the histogram of each eigenvalue has the same count on both sides after shifting. A forbidden transition has zero squared amplitude for every occupied $j$. Linearity gives the operator relation on the claimed space, even for the original coherent memory. The same proof gives $y=c-\alpha$ on this distribution.

With a fully mixed memory the channel condition implies unitarity under regrouping of indices. Indeed, the rows indexed by $(i,k)$ of the matrix with columns $(j,l)$ and entries $U_{kl,ij}$ are orthonormal by the matrix units of the constant channel. The matrix is square. This recovers the mechanism of the [known charge transport result](wheretheenergywent-protocol.md). The four-pair argument starts from a single prepared memory and needs no global regrouping assumption on its inaccessible states. It is also a classical probability proof once the four independences hold. **Classical replacement by itself does not supply the fourth independence.** For example, send two bits $(a,b)$ with energy $a$, give the memory two fair bits $(c,d)$ with energy $c+d$, and return $(c,b\oplus d)$ while storing $(a,d)$. The map is reversible, hides all classical inputs, conserves energy and gives a random offset $d$. It fails the quantum premise. Preparing the second bit as an equal superposition with plus or minus sign preserves that sign under a random bit flip, so a phase reader sees it.

## Controls and what can fail

* Equal binary energies, exchange, and sign-modified exchange give zero error in both the level and output tests. The latter unitary acts as $|i,j\rangle\mapsto(-1)^{ij}|j,i\rangle$. For balanced incident amplitudes the probability at the plus analyzer changes from $(1+\cos\theta)/2$ to $1/2$.
* One spare binary cell defeats the precise energy conclusion. Exchange into the first cell and leave the second in a fair mixture. The total memory energy for input $x$ is now $x$ or $x+1$. Replacement and conservation still hold. Flipping the final bit after ordinary exchange instead breaks conservation. Doing nothing preserves energy but leaves all the input visible.
* The four-level examples include degeneracy and a coherent mixture of two superpositions of disjoint pairs of energies. The exchange phases depend on the incident label and the parity of the old memory label. Putting the memory into a coherent superposition spanning both parities breaks replacement while preserving energy transfer. The converse therefore fails.
* A prior interchange of the unused states $|0,3\rangle$ and $|1,2\rangle$ preserves total energy. With memory supported on a superposition of 0 and 1 it changes no prediction. The [full matrix check](wheretheenergywent-data.csv) fails off support, so extending the theorem to arbitrary memory preparations would be wrong.

## What a device can test

On independent sharp preparations chosen uniformly, compare a calibrated energy label with the final **whole** memory reading, correcting a fixed offset measured from the two spectra. Use disjoint energy bins, count misses and ambiguous responses as failures, and fix the bins before looking. Separately qualify spectra, input preparation, cold starts between shots, readout and energy balance on standards. The exact joint claim predicts no wrong label. With a total apparatus error probability at most .01 except for .001 calibration risk, reject at **22 or more in 1,000**. The binomial upper tail is .000652 at .01. A 10% intrinsic error even attenuated to .09 gives a miss probability below $2\times10^{-19}$. One comparison. A rejection challenges the joint premises and instrument budget. Finite channel certification needs a robustness bound before one can blame a specific premise.

Run **python3 LocalExchange/wheretheenergywent.py**, [environment](README.md#replay), seed 76018. The [program](wheretheenergywent.py) checks a reference state against unreferenced populations for every sharp input, compares the weighted operator error with the second moment, and simulates 20,000 campaigns against exact binomial tails. Tolerance $10^{-9}$. No physical trials. These are consequences of ordinary quantum theory. The proof transfers an existing spectrum. It does not derive its spacing, explain the first definite reading or impose an extra direction of time.
