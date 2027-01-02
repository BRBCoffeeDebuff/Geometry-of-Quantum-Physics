# 73C · How much must a receiver remember?

[Index](README.md) · [Prior work and test design](keeporder-protocol.md) · [Program](keeporder.py) · [Data](keeporder-data.csv) · [Controls](keeporder-controls.csv) · [Threshold](keeporder-threshold.csv) · [Power](keeporder-power.csv) · [Trials](keeporder-trials.csv) · [Replay](README.md#replay)

**Imagine two equally energetic inputs, red and blue labels on otherwise identical pulses.** Either can leave the same blank after depositing its energy in a receiver. Send red then blue, or blue then red. Does the receiver end in the same state?

If the two successful storage operations commute, there is a cost. At a gap of $\log 4$ thermal units the mean success probability cannot exceed **87.5%**, even when the receiver has infinitely many levels and hidden degrees of freedom. A receiver that keeps the order of arrivals can approach 100%. The ideal comparison requires the right energy to be transferred on success. There is also a finite test of that requirement.

![For the same gap and thermal preparation rule, symmetric occupation storage saturates at 87.5 percent, while the receiver storing ordered sequences approaches one. The second panel varies temperature.](keeporder.png)

These are different possible quantum receivers. A reversible classical memory can also store a sequence. The result concerns what the successful operations do. It says nothing about whether light consists of distinguishable particles. In particular a device made of bosonic modes can have interactions sensitive to order.

## The comparison

Use a probe with m orthogonal labels $1,\ldots,m$ at a common gap $\Delta$ above a separate blank 0. The receiver, including all inaccessible memory, starts in a faithful thermal state $\rho=e^{-\beta H}/Z$. Write $s=\beta\Delta>0$, $r=e^{-s}$, $\lambda=mr$. A single repeatable unitary U acts on both. It does not change with the input label. The probability of a final blank, averaged over equally likely inputs, is
$$
 a=\frac1m\sum_i\operatorname{Tr}\rho B_i^\dagger B_i,\qquad
 B_i=\langle0|U|i\rangle,\qquad \sum_i B_i B_i^\dagger\le I .
$$
The last inequality is the blank row of unitarity. All other final probe states count as failures. A common blank of rank one is essential. A hidden label retained at the output would have to be included in the receiver or it changes this model.

In the exact test each successful transition raises the receiver energy by $\Delta$. The failed transitions can be arbitrary. For a repeated comparison there is no free evolution or reset between probes except as incorporated in the same U. The hypothesis of interest is $B_iB_j=B_jB_i$ on the receiver. Identical observed mean deposits do not imply that hypothesis.

## What perfect transfer would require

For exact success $a=1$, faithfulness and unitarity imply $B_i^\dagger B_j=\delta_{ij}I$ by restricting U to all incident inputs. Each $B_i$ preserves lengths. The images of different labels are orthogonal. If two distinct such maps commuted, the equal products would have orthogonal ranges and also preserve length, an impossibility.

Let $P=I-\sum_i B_i B_i^\dagger$. Repeated splitting gives orthogonal copies of the bottom space P indexed by all finite words of labels. At depth n the remaining ranges are at least $n\Delta$ above the energy minimum, so their intersection vanishes. H preserves the bottom and acts on each copy by adding $\Delta$ per letter. Summing the Gibbs weights therefore requires
$$
 \sum_{n\ge0}m^n r^n<\infty,\qquad \beta\Delta>\log m.
$$
This is the standard [thermal erasure bound and word-space construction](keeporder-protocol.md) in the fixed-gap setting. It specifies energy accepted by a receiver. It does not imply that energy has already been dissipated as heat. Equality at the temperature threshold cannot give perfect transfer in a normalizable Gibbs density matrix.

Conversely on a basis of ordered words w swap $|i,w\rangle$ with $|0,iw\rangle$ and leave the blank with empty receiver unchanged. This is a unitary of disjoint swaps. At a finite maximum length L, leave the full inputs unchanged too. For a Gibbs receiver the occupation normalization is $Z_L=\sum_{n=0}^L\lambda^n$ and success is $(1-Z_L^{-1})/\lambda$. In the large-L limit this tends to $\min(1,1/\lambda)$. The upper bound follows directly from $\lambda a=\operatorname{Tr}\rho\sum B_iB_i^\dagger\le1$ at exact transfer energy. When $\lambda<1$, reversing the infinite model removes the last stored label first. At equilibrium each of the m first labels appears with probability r and an empty response with probability $1-\lambda$. This gives no selection of a detector from the geometry of a light path.

## A sharp restriction if order does not matter

**Claim.** Whenever the successful blocks commute and have exact transfer energy,
$$
 \boxed{\quad a\le a_{\rm sym}=\frac{1-(1-r)^m}{mr}.\quad}
$$
For two labels this is $1-r/2$. There is no restriction on the dimension, multiplicities, hidden interactions or number of distinct energy ladders.

Define the positive map $\Phi(X)=\sum_i B_i X B_i^\dagger$. At length n, stack all products $B_w$ into a row operator. Its squared output norm is controlled by $\sum_{|w|=n} B_w B_w^\dagger=\Phi^n(I)\le I$. Since the blocks commute, products with the same label counts are identical. This row vanishes on the orthogonal complement of the symmetric tensor space in the word coordinate. Its input support thus lies in the symmetric word space tensored with the receiver. There are $d_n={n+m-1\choose m-1}$ independent symmetric label directions. For any positive trace-class X,
$$
 \operatorname{Tr}\Phi^n(X)\le d_n\operatorname{Tr}X .
$$
Indeed the row's adjoint times the row is bounded by that symmetric projection tensored with the identity. Trace against $I_{\rm words}\otimes X$. The same argument works if permutations of any given product differ only by scalar phases, using one weighted direction per occupation.

The next identity separates statistical assumptions from the geometry. Define the self-adjoint trace-class operator $D=\rho-r\Phi(\rho)$, its negative part $D_-$ and $\nu=\operatorname{Tr}D_-$. Then
$$
 \rho=\sum_{n\ge0}r^n\Phi^n(D),\qquad
 1\le (1-r)^{-m}\operatorname{Tr}D_+
 =(1-r)^{-m}(1-\lambda a+\nu).
$$
The finite sum telescopes. The remaining trace is at most $r^{n+1}d_{n+1}$ and tends to zero. Positivity and $\sum d_n r^n=(1-r)^{-m}$ give the inequality. In fact the n=0 term subtracts exactly $\nu$, so
$$
 1\le(1-r)^{-m}(1-\lambda a+\nu)-\nu,
 \qquad a\le a_{\rm sym}(1+\nu).
$$
At exact transfer energy $r B_i\rho B_i^\dagger=\sqrt\rho B_i B_i^\dagger\sqrt\rho$, hence $D\ge0$ and $\nu=0$. This proves the claim. The proof uses the number of independent ways to store labels, not a postulate of how many states the receiver must have.

**Saturation.** Use a basis of m occupation counts $\mathbf n$ with $N=\sum_j n_j$, energy $N\Delta$, and
$$
 B_i|\mathbf n\rangle=\sqrt{\frac{n_i+1}{N+1}}\,|\mathbf n+\mathbf e_i\rangle .
$$
The factors telescope under permutation, and $\sum_i B_i B_i^\dagger=I-P_{\rm vac}$. These are the standard normalized symmetric shifts. On the occupied outputs the row is a coisometry. Swap its initial subspace isometrically with the corresponding blank subspace and leave both orthogonal complements unchanged. The matched subspaces have equal energy. The vacuum probability is $(1-r)^m$, giving equality. Truncate by setting all outward links at total occupation L to zero. Commutation survives and the finite normalization becomes $\sum_{n=0}^L d_n r^n$.

An ordinary calculation for this specific receiver gives success $(N+m)/(m(N+1))$ on a given occupation, averaged over the m inputs below the cap. Thermal averaging yields the same limit. The geometric argument extends this calculation to arbitrary commuting contacts. A classical device keeping just the counts must also specify a reversible update and its failure outcomes. Merely calling a register a counter does not determine these probabilities.

## Testing imperfect energy matching

Use a second ensemble of independent launches. Choose each excited input with probability $r/(1+\lambda)$ and apply U, or the blank with probability $1/(1+\lambda)$ and apply its adjoint. Perform two-time measurements of the total uncoupled energy and read the labels. Flag only transitions between a label and the blank whose absolute dimensionless energy discrepancy exceeds h. Other transitions remain in the denominator. Let f denote this probability. Define the block rows
$$
 T=[\sqrt\rho B_i]_i,\qquad R=[\sqrt r B_i\sqrt\rho]_i,\qquad
 \varepsilon^2=(1+\lambda)f+\lambda(e^{h/2}-1)^2 .
$$
The [two-direction calculation](unknownreceiver.md) on each label gives $\|T-R\|_2\le\varepsilon$ by splitting energy pairs inside and outside the tolerance. We have $TT^\dagger\le\rho$, $RR^\dagger=r\Phi(\rho)$ and $\|R\|_2^2=\lambda a$. Trace the difference $RR^\dagger-TT^\dagger$ on the positive subspace of $RR^\dagger-\rho$. Expanding around R and dropping the negative square gives
$$
 \nu\le 2\|R\|_2\|R-T\|_2\le 2\sqrt{\lambda}\,\varepsilon .
$$
Thus a conservative commuting ceiling is $a_{\rm sym}(1+2\sqrt{\lambda}\,\varepsilon)$. The ceiling can become vacuous. A deliberately mistuned commuting three-step receiver reaches .90913 at the nominal two-label setting, above .875. Its energy flags occur on .50618 of trials. Without checking the energy, the nominal ceiling would lead to a false conclusion.

## A second way to see order

Compare the two label sequences coherently, with equal amplitudes and a minus port of an order interferometer. The joint probability of two blanks and the minus port is
$$
 \tfrac14\|(B_1B_2-B_2B_1)\sqrt\rho\|_2^2 .
$$
A controlled superposition requires extra phase calibration. In the [matrix controls](keeporder-controls.csv) at depth three the ordered and symmetric receivers give .4 and zero. Adding a phase $.18 n_1$ to storage of the second label gives .00308 without changing mean success. This phase control changes the commutator while leaving only one direction per occupation. A nonzero minus port need not imply full storage of distinguishable histories. Compare [68X](oddlevels.md) on different, route-preserving operations.

## Registered comparison and decision

For two labels and $s=\log4$, the eight-step ordered and symmetric models predict .998043 and .874967. With 100,000 independent trials per arm, the [simulated successes](keeporder-trials.csv) were .99797 and .87538 with zero energy flags. Use .02 reported cutoff with .005 instrument error except on .00002 of trials. Bound f at $h=.025$ by the one-sided binomial upper limit plus .00002. At zero flags this gives the conservative ceiling .893484. Reject commuting storage only if the sample success fraction minus .001 calibration bias and $\sqrt{\log(2000)/(2N)}$ exceeds the ceiling, here requiring above .900649. Allocate .0005 probability of error to each arm. The 5,000 pilot and three-label checks do not select this comparison.

The [power table](keeporder-power.csv) gives sufficient events for the fixed decision rule. At 100,000 per arm, at most ten flags and success above .90950 suffice. Even allowing the registered biases and independent Bernoulli launches, the joint power for the ordered control exceeds .99999. The 5,000-shot zero-flag threshold is .96404. A negative result would leave order sensitivity possible. An excess rejects the commuting model with these calibrations, including a common blank, independently verified temperature, gap, label identity, isolation, reverse drive, energy and failure accounting. It is an engineered comparison.

Run `python3 -B LocalExchange/keeporder.py` in the [recorded environment](README.md#replay), seed 73003. The program builds the couplings by singular value decomposition and exponentiates an explicit Hermitian generator for small receivers. Independent sector sums track truncation through depth 12 and [temperature dependence](keeporder-threshold.csv) through depth 80. Conserving models, added spectators, the dormant control, coherent energy rotations and attenuated couplings pass the stated tolerances. The pilot and main samples pass the five-standard-error plus .0001 check.

**Decision.** The phase geometry of the operations now gives a quantitative restriction on a physical record. This does not explain why one outcome is realized. Neither the gap nor the readout is derived. The next useful question is whether high success forces a measurable signal for a specific two-input experiment even without assuming perfect transfer.
