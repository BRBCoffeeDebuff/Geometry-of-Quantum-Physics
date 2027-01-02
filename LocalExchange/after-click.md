# 61P · Where did the wave go after a click?

[Index](README.md) · [Prior work and test design](after-click-protocol.md) · [Program](after-click.py) · [Data](after-click-data.csv) · [Tests](after-click-tests.csv) · [Probes](after-click-probes.csv) · [Replay](README.md#replay)

Imagine a lamp that lights on one in eight launches. We have checked all combinations of four possible pulse times, including their relative phases. The chance really is the same for every input. When the lamp lights, can the rest of the receiver always end in **one identical state**, with no light coming out?

In a reversible apparatus starting from one pure state, the answer is no. **Four independent incoming waves need at least four independent places to go**, even though the lamp gives the same visible mark for each. The four states could be four arrangements of matter at the very same energy. A payment of that energy would say nothing about which arrangement was made.

If some light can leave, the answer changes. With only three places available in the completely absorbed sector, clicks accompanied by light must occur on at least one in 32 launches for this example, averaged over a balanced set of inputs. We can check that prediction by monitoring the outgoing beam as well as the lamp.

![Identical click rates conceal different probabilities of outgoing light. The conservative bound still allows a test at rate error 0.012.](after-click.png)

This is a conditional result of standard quantum measurement theory. The independent wave directions are perfectly distinguishable in principle in the **complete** apparatus. No accessible signal from a particular hidden component is implied.

## Assumptions and prior results

Use the $N$ older orthogonal unit pulses of [61O](dark-train.md). A single photon may occupy any superposition. We specify a finite optical subspace, a pure ready state including all other degrees of freedom, a closed isometry and two orthogonal outcome sectors. Let $K$ and $M$ be the maps obtained by projecting the isometry onto click and no click. Retain the entire output in each branch, including light, material, apparatus and environment. Then

$$
K^\dagger K=G,\qquad M^\dagger M=I-G,\qquad 0\preceq G\preceq I.
$$

The probability law for input $x$ is the standard squared norm $\|Kx\|^2$. No timing assumption is required until we use 61O to infer eigenvalues from two rates. A classical linear wave splitter has the same norm balances for energy. It needs a separate outcome law.

If every unit wave gives the same click probability $P$, polarization gives $G=PI$. For $0<P<1$ the two maps $K/\sqrt P$ and $M/\sqrt{1-P}$ are isometries. Each preserves all inner products, including relative phases of superpositions. A full observer can invert the corresponding isometry and keep the classical binary answer. At $P=0,1$ use only the branch that occurs. The [measurement reversal and no-hiding results](after-click-protocol.md) already cover this principle. A flat probability of one outcome cannot by itself determine the off-diagonal entries of a coherent pointer's density matrix. The branch argument works directly with the projections.

**Incomplete access.** In either branch map $|j\rangle$ to $|j\rangle_{\rm light}|b\rangle_{\rm rest}$, where $b$ is the binary result. Alternatively in the click branch use $|0\rangle_{\rm light}|b,j\rangle_{\rm rest}$ with orthogonal residual states and leave the silent branch unchanged. Multiply by the corresponding square roots of probabilities. Both are isometries after stacking the branches. The first keeps the optical state. The second sends vacuum on every click. In the latter case no operation on that vacuum and the binary result can recover an unknown input. The extra information may be distributed among a large number of inaccessible systems. A transparent instrument may need a separate supply for its mark. These isometries specify no control work or energy scale.

### Imperfect flatness

Suppose the extreme eigenvalues of $G$ are $a\le b$. With a branch label and coherent access to its full output the optimal **unconditional** probability of an exact flagged reversal, keeping all other attempts as failures, is

$$
R_{\rm full}=a+(1-b)=1-(b-a).
$$

A successful reversal of a branch on every unknown state, including entangled inputs, must act as a scalar times the identity channel. For each successful Kraus operator the composed map takes each input vector to its own multiple. Applying linearity to sums shows that multiple is constant. The positive effect of these successes is bounded above by the branch effect, so their total probability is at most its smallest eigenvalue. A singular value decomposition gives a contraction undoing each positive singular value $s$ with factor $s_{\min}/s$ and inverting the isometries. A branch with zero minimum contributes zero. This is the [known optimum](after-click-protocol.md), with rectangular outputs allowed. It assumes arbitrary control of all those systems. Proving existence of a recovery does not construct it from click frequencies.

Under the optical ordering in 61O, pulse translation and known throughput, let $[\ell,u]$ be the necessary eigenvalue interval inferred from $F,P$, clipped to $[0,1]$. It gives $R_{\rm full}\ge1+\ell-u$. With the uncertain rates used below this is 0.79876. The number is a lower bound on an ideal optimum. No laboratory recovery was attempted.

## Where does the wave fit?

Let $\Pi$ project in the click branch onto a specified accepted final sector. For example, require vacuum in all monitored outgoing modes. Count the **total** number $k$ of orthogonal directions available in that sector, including every unmonitored degree of freedom. If that total is unknown, formulate the claim directly as $\operatorname{rank}(\Pi K)\le k$. A cap on the number of display labels does not impose it. Restrict $0\le k\le N$ since higher values impose no constraint.

For fresh independently randomized signs the input density matrix is $I/N$. The joint leakage rate, per launch, is

$$
L=\Pr(\text{click and outside the sector})
=\frac1N\operatorname{Tr}\big(K^\dagger(I-\Pi)K\big).
$$

The map $\Pi K$ has a kernel of dimension at least $N-k$. On that kernel the leakage form equals $G$. Extend an orthonormal basis of an $(N-k)$-dimensional part of the kernel to the whole input. Discard nonnegative terms outside it. By the [Ky Fan principle](../Absorption/room-protocol.md), or by weighting the eigenvalues with the diagonal of this projection, the smallest possible partial trace is the sum of the lowest $N-k$ eigenvalues. With eigenvalues in increasing order,

$$
\boxed{L\ge \frac1N\sum_{i=1}^{N-k}\lambda_i(G)\ge \frac{N-k}{N}\,\ell.}
$$

The first inequality is sharp given only $G$ and available output dimensions. Send the first $N-k$ singular directions out of the accepted sector and the rest into it. Supply the missing norm in the no-click branch. For a flat response the second inequality is also sharp with $\ell=P$. These constructions on the train can include an orthogonal reference output outside the accepted sector for the separate reference probe. Taking the full effect diagonal with entries $(F,wF,\ldots,wF)$ satisfies the compressed time comparisons. Arbitrary extra conservation, coupling and locality constraints might prevent an extremizer.

At exactly $P=1/8$, four modes and $k=3$, this gives $L\ge1/32$. The mean click probability alone can conceal that fraction. If instead a selected material energy is to count as the payment, **measure** it in addition and use the joint projector for that energy and vacuum, assuming compatible readouts. A finite energy window can contain infinitely many directions. Neither a unique microscopic state nor an energy eigenvalue follows from the public lamp. Compare [30J](../Absorption/room.md) and [30K](../Absorption/width.md).

## Proposed direct comparison

Take a single-excitation source and programmable time slots as in [61O](dark-train-protocol.md), $w=1/4$. Independently randomize two groups of 40,000 probes each, a recent reference and a four-pulse sign train. Record $F$ on reference trials and the total click rate $P$ and joint click with outgoing light rate $L$ on train trials. Keep misses, dark events, recovery failures and silent launches. The two train frequencies are correlated. No independence between them is needed. Independently bound effects of multi-excitation contamination, missed outgoing photons, time coverage, backgrounds, bias of the sign distribution, mode mismatch and unclassified events by an absolute 0.002 per rate. This is a demanding calibration premise, especially for declaring vacuum. Propagate transmission uncertainty by taking the smallest admissible $w$.

Sampling allowances of 0.01 per rate make the total error allowance 0.012. The union bound on sampling failure is $6e^{-8}<0.00202$ for one experiment. Compute 61O's interval with $P_+=\widehat P+0.012$ and $d_-=w\max(0,\widehat F-0.012)$. Reject the combined premises of ordering, the calibrated model and $k\le3$ if the reference is inconsistent ($d_->P_+$), or if $\widehat L+0.012<\ell/4$. At nominal $F=0.5,P=0.125$ the eigenvalue interval is $[0.05543,0.25667]$. Its leakage floor **0.01386** just clears the 0.012 allowance for zero observed leakage. A change in calibration can close that margin.

| Device | Joint leakage | Simulated rejection fraction |
|---|---:|---:|
| Pass the photon on every click | 0.125 | 0 |
| Three absorbed directions, one passed | 0.03125 | 0 |
| Four absorbed directions | 0 | 0.99905 |
| One absorbed direction, hidden phase, order fails | 0 | 0.99935 |

The last device is the [coherent imitation](dark-train.md) with one sign reversed. Its click effect has eigenvalues $0,0,0,1/2$ on the four inputs. It matches the grouped reference, sign mean, all-positive and leakage probabilities of the full absorber. It violates optical order and has optimal reversal probability $1/2$. The proposed comparison alone **cannot assign the reason for a rejection**. A direct characterization of $G$ can replace the ordering premise. The four simulations are controls for a single design, with no search over thresholds.

[Program](after-click.py) and [probes](after-click-probes.csv) use seed 613912 and 20,000 fresh synthetic experiments per model, no injected bias. It enumerates all 16 sign patterns, propagates through stacked isometries, applies the recovery to random states and checks the rank bound by [direct projections](after-click-tests.csv) on 160 complex ordered matrices per size at 2, 3, 4 and 8 modes. Independent polynomial comparisons and roots agree on the decision checks. The [flat table](after-click-data.csv) includes the extreme cases of zero and full absorption. Identity tolerance $10^{-8}$.

**Decision.** The click statistics constrain a full reversible receiver under strong assumptions and leave the observed post-click wave undetermined. A mixed ready state can be purified for the proof only if its purifying system is counted as well. It may lie outside the physical receiver. The next question is how much room remains necessary in the device itself if the starting state is mixed.
