# 91P · One unused waveform and all the deadlines

[Index](README.md) · [Prior work and test design](unusedwave-protocol.md) · [Program](unusedwave.py) · [Data](unusedwave-data.csv) · [Slots](unusedwave-slots.csv) · [Unequal shapes](unusedwave-unequal.csv) · [Confidence](unusedwave-confidence.csv) · [Power](unusedwave-power.csv) · [Replay](README.md#replay)

**The unused wave serves as a reference.** Make eight mutually distinguishable patterns with the same brightness in each slot, and use only seven. A reader can add a multiple of the unused pattern to the one it wants to detect. This changes none of the overlaps with the seven preparations. If it cancels the end of the desired waveform, the reader can finish before the end. The longer the canceled part, the earlier a safe answer becomes possible.

This drawing uses a constant unused pattern. Shading shows how much of each example can be canceled by a constant. The two plots describe one photon distributed over eight slots. A minus sign is a phase reversal.

![Three final runs of constant signs and the earliest useful answers for two families](unusedwave.png)

For seven consecutive nonconstant Fourier patterns the earliest safe report is at slot seven. For seven Sylvester sign patterns in the displayed order, the first can arrive at slot four. A reader optimized for the shortest mean wait gives these results.

| Family | Mean answer slot | Answered by slot four | Answered before slot eight |
|---|---:|---:|---:|
| Fourier | 7.8750 | 0 | 12.50% |
| Sylvester | 7.6898 | 5.66% | 9.85% |

They both finish perfectly. The sign reader has a shorter average wait even though it leaves more trials until the last possible instant. A suitable reordering of the Fourier slots can improve its performance. Time order is a physical input.

## A scalar rule for all deadlines

Let $n=m+1$ and write a unitary as $[z,L]$. Use the $m\ge2$ columns of $L$ as orthogonal one-photon preparations. With modulus $1/\sqrt n$ throughout $L$, the remaining column $z$ has the same modulus by row normalization. More generally allow an arbitrary such unitary with **every entry in its last row nonzero**. There is no independent label. Vacuum in a prefix has positive probability for every preparation until completion, so it cannot justify a safe answer.

For signal $i$ define $b_i=L_{ni}/z_n$, $w_i=|b_i|^2$, and the first eligible slot
$$
 d_i=\max\{j:L_{ji}\ne b_i z_j\}.
$$
The set is nonempty by orthogonality. An answer assigned to the waveform $L_i-b_i z$ needs only slots through $d_i$ and is orthogonal to all the other used columns. Could a more elaborate receiver answer even sooner?

By [91O](twochances.md), at a deadline $k<n$ the diagonal matrix $D$ of cumulative error-free probabilities conditional on the inputs must satisfy $D\preceq I-V^\dagger V$, where $V$ consists of the still missing rows of $L$. Write $v_i$ for its columns and $u$ for the missing rows of $z$. All $D_{ii}=p_i<1$ since the final row is nonzero. Taking the Schur complement and using $VV^\dagger+uu^\dagger=I$ gives the exact equivalences
$$
 V(I-D)^{-1}V^\dagger\preceq I
 \quad\Longleftrightarrow\quad
 \sum_i\frac{p_i}{1-p_i}v_i v_i^\dagger\preceq uu^\dagger.
$$
Every term is positive. Testing vectors perpendicular to $u$ forces every contributing $v_i$ to be proportional to $u$. The last row fixes its multiplier to be $b_i$. This happens exactly when $k\ge d_i$. Thus the entire restriction before the last slot is
$$
 \boxed{\quad p_i(k)=0\ \text{if }k<d_i,\qquad
 \sum_i w_i\frac{p_i(n-1)}{1-p_i(n-1)}\le 1\quad}
$$
together with nonnegative, nondecreasing probabilities. The last precompletion budget suffices because the costs increase with $p_i$. At $n$ all final probabilities can reach one. The [causal isometry](twochances.md) implements any such schedule. For unequal envelopes the same construction works because vacuum cannot give a conclusive result and the Gram matrices already use the unnormalized arrived amplitudes.

In the equal-brightness case $w_i=1$. If $h$ labels are available at a deadline, concavity of $x/(1+x)$ distributes the budget equally among them. Each gets conditional probability $1/(h+1)$ for uniform priors. This optimum is unique for $h>0$. A single reader attains **all** deadline optima if and only if all $d_i$ agree. Otherwise an earlier answer would have to be withdrawn as the next labels become eligible. The binary case with three equal slots has only one matching final slot for each label, consistent with [91H](earliestcolor.md).

## How long to wait on average

Let $\ell_i=n-d_i$. Issue each early probability $p_i$ immediately at $d_i$. Under equal priors the reduction in mean slot is $\sum_i\ell_i p_i/m$. Writing the cost as $x_i=w_i p_i/(1-p_i)$ gives the increasing concave reward $\ell_i x_i/(w_i+x_i)$. Equalizing derivatives of positive allocations gives
$$
 p_i=\left(1-a\sqrt{w_i/\ell_i}\right)_+,\qquad
 \sum_i w_i p_i/(1-p_i)=1 .
$$
The scalar $a>0$ is uniquely determined. This uses one shape parameter per signal in the equal-brightness case, just the length of the final match. The conventional formulation would otherwise require one positive matrix check at every stop. This simplification is exact in a restricted geometry.

For the eight-slot signs the lengths are $4,2,2,1,1,1,1$ in descending order. The three nonzero conditional probabilities are .396447, .146447 and .146447. For Fourier order the ratios to the constant column change at every step, giving seven lengths of one. Omitting **two** columns changes the resource. Keep the last two columns of the four-slot Sylvester matrix. With one slot left, conditional probabilities $.5,.5$ are feasible by a direct Gram check. The single-column budget would charge two. The unused space now has dimension two.

## Error-tolerant experiment

Use the seven equally likely Fourier signals and the slot-four deadline. The [standard maximum-confidence test](unusedwave-protocol.md) has a short geometric form. Let $A$ be the four arrived rows of $L$. Every pure detection effect gives a row of amplitudes in the row space of $A$. Its squared fraction in coordinate $i$ is bounded by the corresponding diagonal of $A^\dagger(AA^\dagger)^{-1}A$. A sum of effects obeys the same bound, and vacuum guesses are correct only one seventh of the time. Since $AA^\dagger=I-\mathbf1\mathbf1^\dagger/8$ here, its inverse is $I+\mathbf1\mathbf1^\dagger/4$. Geometric summation gives
$$
 h=\max_{1\le l\le7}\left(\frac12+\frac{|\sum_{j=0}^3 e^{2\pi \mathrm i j l/8}|^2}{32}\right)
 =\frac12+\frac{2+\sqrt2}{16}=.71338835\ldots
$$
where the index in the phase runs over the seven nonzero Fourier frequencies. Consequently $(1-h)C-hW\le0$ for unconditional correct and wrong fractions. No selection on successful trials is needed.

By slot four the sign control can devote its entire budget to the single eligible label, giving $C=1/14,W=0$, a mean score .02047. That reader differs from the mean-optimal one in the table. In 100000 independent trials reject the specified Fourier model only for mean score above .00614700, allowing .001 upward bias at one-sided risk .005. Independently characterize residual within-slot labels, arrival order, slow switching, phase modulation, loss, extra photons, recovery, gate timing and dark counts. Score silence zero and ambiguous or corrupt records wrong. With ideal single input and efficiency $\eta$, probabilities of true singles scale by $\eta$, the rest are silent and there are no doubles. [Forecasts](unusedwave-power.csv) replace a fraction of all trials by wrong records. With .95 efficiency, power against the sign control fell from all 20000 simulated runs at .2% corruption to .00015 at 2%. Linear classical waves give the same routed fractions. Direct noiseless comparison of classical phases would give a different observer much more information.

## Independent checks

Run **python3 -B LocalExchange/unusedwave.py** in the [pinned environment](README.md#replay), seed 91016. Compare last matches with the first prefix row spaces containing each coordinate. Optimize a separate upper bound using only those eligibility times and the final precompletion matrix. Verify attainment by every prefix matrix and check random probabilities. [60 flat cases](unusedwave-data.csv) include row shuffles, 12 and 16 slots. [20 nonuniform cases](unusedwave-unequal.csv) use independently generated unitaries. All timing predictions agreed within $10^{-8}$. [Confidence checks](unusedwave-confidence.csv) explicitly build the attaining detection directions.

**Decision.** A single unused dimension reduces many constraints to one. The missing waveform describes freedom in choosing a detection mode. No physical signal has to propagate backward from a future boundary. The proof assumes standard single-excitation measurement and an ideal memory. It supplies no action quantum.
