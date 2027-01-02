# 76Q · How many inputs can a closed memory hide?

[Index](README.md) · [Prior work and test design](roomforlabels-protocol.md) · [Program](roomforlabels.py) · [Data](roomforlabels-data.csv) · [Controls](roomforlabels-controls.csv) · [Trials](roomforlabels-trials.csv) · [Replay](README.md#replay)

**To hide two arbitrary binary inputs completely, a closed apparatus needs at least four memory states.** If it only needs to make each outgoing pulse look random, it can keep reusing the same secret setting indefinitely.

Take two bits. Toss one coin and either flip both bits or flip neither. No single output says anything about its input. But the answer to “were the two bits the same?” survives without error. The quantum version adds a second shared coin to scramble the phase as well. Even a reference entangled with the input cannot reveal anything from a single outgoing pulse. A joint reader still learns the parity and can use it to fake the phase signal of [76O](swapsupply.md).

![The minimum dimension inferred from an exchange measurement stops growing as a buffer fills. One cell and a shared key both give zero score. Two fresh cells give 3/16.](roomforlabels.png)

The right panel is an experiment on **two independent copies of the entire device use**. Keep a reference for each input. Exchange the references between copies and record the sign. Do the same with the returned systems. If the reference sign is positive score zero. Otherwise score twice the returned sign. A positive mean rules out one closed two-state memory under the conditions below. It cannot by itself certify complete erasure.

## What must disappear?

Let $X$ be a train of $n$ systems with $d\ge2$ levels each, $L=d^n$. A single unitary maps $XC$ into $YZ$, with dimensions $L,m,L,m$ respectively. The closed memory $C$ starts in any independent state $\sigma$. Count all inaccessible, interacting degrees of freedom, including any random setting, in $m$. A noninteracting purification is harmless. The channel $\Phi$ returns $Y$ and withholds $Z$. Any sequential circuit of this kind is included.

Require zero [signed response](flagbudget.md) $S$ for all joint inputs of a diagnostic three-level system $A$ and $X$ with $(\rho_A)_{02}=0$, and every fixed binary effect on $AY$. Scan only $A$ as before. This is equivalent to **constant output** $\Phi(x)=\operatorname{tr}(x)y$ on the whole input space.

* Sufficiency follows by linearity on the matrix blocks of $A$. All old correlations with the returned train disappear.
* For necessity, with equal chances attach $(|0\rangle\pm|2\rangle)/\sqrt2$ to two different inputs. Use a binary effect that tests the optimal output distinction and accepts when its guess matches the observed sign on $A$. The two even settings retain the sign and the two odd ones exchange it. Thus $S=\|\Phi(x_+)-\Phi(x_-)\|_1/4$. Any distinction suffices. The experiment can use a classical label for these two preparations.

## The smallest possible closed memory

Probe $X$ with half a normalized maximally entangled state, keeping $R$. Let $J$ be the resulting state of $RY$, $y=\Phi(I/L)$, and write $P_v=\operatorname{tr}v^2$. By the input matrix blocks of $J$, replacement is equivalent to $J=I_R/L\otimes y$. Its squared Frobenius error is exactly $P_J-P_y/L$.

Purify $\sigma$ with an isolated $E$. The final $RYZE$ is pure. Apply the [partial trace identity](trainpurity.md) in two directions,
$$
 P_J=P_{ZE}=\frac{P_\sigma}{m}+
 \|\rho_{ZE}-I_Z/m\otimes\rho_E\|_F^2,\qquad
 \frac{P_\sigma}{L}=P_{YZ}=\frac{P_y}{m}+
 \|\rho_{YZ}-y\otimes I_Z/m\|_F^2 .
$$
The second left side is conserved by the unitary on $XC$. Eliminate the unknown initial purity. This gives an observable lower bound
$$
 m\ \ge\ \sqrt{L P_y/P_J}.
$$
In particular replacement requires $m\ge L$ or $n\le\lfloor\log_d m\rfloor$. At equality for replacement both squared errors above vanish, and $\sigma$ and $y$ have the same spectrum by unitarity. Exchanging the inputs one at a time with $n$ independent cells attains the bound. To supply a prescribed correlated train one can initialize the cells jointly in that state. The old train then occupies the cells. Reversing all operations returns the original inputs, undoing the replacement.

**Later literature check.** The equal-size spectrum statement also follows from [Lie and Jeong, Proposition 1](energyranks-protocol.md), after exchanging output roles.

**Independent rank check.** Let $s,r$ be the ranks of $\sigma,y$. A positive joint state lives on the support of each marginal tensored with the other space. Thus $Ls=\operatorname{rank}\rho_{YZ}\le rm$. Also $Lr=\operatorname{rank}J=\operatorname{rank}\rho_{ZE}\le ms$ under replacement. Multiplication gives the same bound, including for singular initial states.

**Finite error.** A residual false signal is possible of size at least
$$
 \frac12\sqrt{\frac{L(LP_J-P_y)}{L^2-1}} .
$$
Indeed, for a random pure input the mean squared distance from $y$ is $(LP_J-P_y)/(L+1)$ by the [channel purity formula](roomforlabels-protocol.md). Directly, the second input moment is $(I+\mathrm{Swap})/[L(L+1)]$. Tracing the output against exchange gives $(L^2P_y+L^2P_J)/[L(L+1)]$ before subtracting $P_y$. In each orthonormal basis the average squared pair distance over distinct entries is $2L/(L-1)$ times its average squared distance to the center, by expansion. Some pair meets the resulting mean. The trace norm of a traceless Hermitian difference is at least $\sqrt2$ times its Frobenius norm by separating positive and negative eigenvalues. Apply the sign test above. This is an existence guarantee. A particular phase meter can miss the sign.

**Energy adds a different constraint.** For $n$ supplies with energies $0,\ldots,D$ in units of $\Delta$, the extreme inputs differ by $nD\Delta$. For replacement their returned mean energies agree. Additive endpoint conservation with the same memory Hamiltonian requires memory range at least $nD\Delta$, attained by matching cells. Returning the memory to its original state for every input would violate mean balance. A large degeneracy alone can provide space for labels but cannot supply that range. The shared Pauli example uses degenerate energies.

## Readout, comparisons and failure tests

Use $L=4$. Independent, identical preparations and calibrated coherent exchange measurements on $R$ and $Y$ give signs $s,t$ with joint law $(1+s/L+tP_y+stP_J)/4$ by multiplying the commuting projectors. Include every pair. Map missing signs to score zero and include any shift in the systematic allowance. For $m\le2$, the score $t(1-s)$ has mean $P_y-P_J\le0$. Two fresh maximally mixed cells give $1/4-1/16=3/16$. With 8,000 independent pairs, reject the closed one-cell model for a mean above
$$
 .01+\sqrt{8\log(1000)/8000}=0.093113\ \text{(rounded)}.
$$
For range $[-2,2]$ Hoeffding bounds sampling risk by .001 and the miss probability at the fresh target by .00081, conditional on absolute mean bias at most .01. Require independent qualification of probe fidelity, device independence, bypass and known exchange standards, losses and joint readout errors with total calibration risk .001. Correlated copies or unbounded drift invalidate this calculation. This is one declared test. The [20,000 simulated campaigns per control](roomforlabels-trials.csv) include adverse constant shifts. Removing both-minus results falsely rejects even the one-cell case in every campaign. A pass also permits shared randomness, leakage into a larger apparatus or other memory.

The [program](roomforlabels.py) evolves actual amplitudes, compares two-copy permutations with reduced-state purities through $L=4$, checks excitation balance in the buffers and compares finite complete sets of mutually unbiased bases in dimensions two and three with the random-pair calculation. It tests arbitrary complex unitaries and both pure and mixed memories. Identity tolerance $10^{-9}$, seed 76017, no fitted parameters. Run **python3 LocalExchange/roomforlabels.py** under [replay](README.md#replay). In the [controls](roomforlabels-controls.csv) the best computational pair can underperform the guarantee for an optimized pair.

A classical reversible permutation already gives the same counting limit for classical inputs. With old memory support $s$ and output support $r$, there are $Ls$ occupied inputs and at most $rm$ destinations, while a fixed input produces at most $s$ distinct outputs so $r\le s$. A common coin realizes the parity example. Standard quantum mechanics gives both purity identities directly. Compared with [68W](trainpurity.md), asking for input independence adds references and a second exchange sign and removes the unknown memory purity. No time coordinate, independent action unit or new detection law follows. The next physical question is whether a device of minimum size must carry an exact copy of the incident energy spectrum.
