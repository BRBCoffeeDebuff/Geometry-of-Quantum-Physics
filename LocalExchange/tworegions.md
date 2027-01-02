# 72N · What two regions can both remember

[Index](README.md) · [Prior work and test design](tworegions-protocol.md) · [Program](tworegions.py) · [Data](tworegions-data.csv) · [Boundary code](tworegions-code.csv) · [Trials](tworegions-trials.csv) · [Replay](README.md#replay)

**Two regions can both store a classical label. There is a price if both can read it arbitrarily well.** Suppose a common gain really does change from run to run. Each laboratory averages many noisy readings to guess whether the gain is high. Eventually they almost never disagree. If the same local histories could instead be prepared independently, they would still disagree often.

The step that makes this a contradiction is precise. The original vacuum must see every nonzero event on the joint laboratory algebra. A single independent preparation must be normal in the same representation, so a sequence of events becoming arbitrarily rare in that vacuum also becomes rare in the independent preparation. This requires **fixed regions** and ever more accurate estimates in those regions. It cannot be inferred from a high agreement rate in one finite experiment.

![Adding independent modes separates perfect sharing from a fixed one percent mismatch. The divergence depends on the direction of the comparison.](tworegions.png)

## A two-region lemma

Let $\mathcal A,\mathcal B$ be commuting von Neumann algebras of two separated bounded laboratories. On their join let the vacuum vector $\Omega$ be separating, meaning $D\Omega=0$ implies $D=0$. This makes its state $\omega$ faithful. Assume there exists **one normal state** $\varphi$ with
$$
 \varphi(AB)=\omega(A)\omega(B)\qquad(A\in\mathcal A,\ B\in\mathcal B).
$$
The [split property](tworegions-protocol.md) suffices. Commutation alone does not. We use neither a particular energy bound nor an assumption of a product vacuum.

For yes effects $A_n,B_n$ in those fixed regions, define the disagreement effect for the joint product measurement
$$
 F_n=A_n(I-B_n)+(I-A_n)B_n .
$$
If $\omega(A_n),\omega(B_n)\to p$ and $\omega(F_n)\to0$, then $p\in\{0,1\}$.

**Proof.** $0\le F_n\le I$ by the commuting product measurement. Hence $\|F_n\Omega\|^2\le\omega(F_n)\to0$. Since $\Omega$ is separating, its orbit under the commutant of the joint algebra is dense. Indeed the projection onto the closed orbit belongs to the joint algebra and fixes $\Omega$. On each orbit vector $C\Omega$ the norm is bounded by $\|C\|\|F_n\Omega\|$. Uniform boundedness gives strong convergence to zero everywhere, hence vanishing expectation in every normal state. But $\varphi(F_n)\to2p(1-p)$. This proves the lemma.

In [71A's same-space setup](onemeter.md) separation follows directly if a nonempty open region is spacelike to both laboratories. When $D\Omega=0$, form commutation with each such remote polynomial X gives $DX\Omega=0$ by testing against the polynomial domain. Local polynomial cyclicity gives $D=0$. The argument passes to weak limits of local products in the two fixed laboratories. On a larger representation separation must be checked independently.

## Application to a common scale

Assume each region supports arbitrarily many real unit packets, orthogonal in the free one-particle inner product within and between the lists. Such lists of smears exist in the free model by choosing successively in each infinite-dimensional real local space subject to finitely many real linear constraints. They give commuting quadratures. The physical ability to measure them all, including high-frequency packets, is an **extra** premise. In the conditional Gaussian realization at squared gain v, their vacuum results are independent centered Gaussians of variance v. Add independent Gaussian noise of known variance $s^2$. An absolute threshold $b>0$ has probability
$$
 r(v)=2\Phi(-b/\sqrt{v+s^2}).
$$
Take the continuous limit at zero when needed. This is strictly increasing. If v is nonconstant, choose a cut between two portions of its law with positive weight and no atom at the cut. In both regions compare the empirical fraction to the corresponding value of r. Conditional laws of large numbers and dominated convergence give a nontrivial limiting high probability with vanishing disagreement. This violates the lemma. Independence of the two estimates given v is unnecessary if each has vanishing classification error against the same label.

Thus a **readable** common gain must be constant under the two extra laboratory conditions. With $\mathbb E v=1$ this gives $v=1$ and removes the common multiplier in [70W](onecenter.md). The scale used to define the unit packet variance remains an input. The result does not select a value of Planck's constant. Nor do field polynomial moments alone imply the assumed law of all these bounded readings for indeterminate moments. In [72M](silentinputs.md) a whole space of different gain laws could be invisible to the apparatus.

## Two ways to escape the argument

1. **A boundary code.** Use [Harlow's example (5.23)](tworegions-protocol.md). Encode 0 as 00 and 1 as 11. Either qubit represents the same logical Z on the code. A local flip takes it outside the code, so neither side can implement a logical X alone. The code state has zero probability of disagreement even when each bit is fair. On the full two-qubit algebra this state is not faithful. On the restricted common-bit algebra there is no product state with fair marginals. Redundant reconstruction alone allows the label to fluctuate. This is a coding example, with no proposed gravitational dynamics.
2. **Almost perfect agreement.** With fair labels and fixed mismatch probability $\epsilon>0$ below one, all four bit pairs have positive probability. The abelian state is faithful, an independent product state exists, and both laboratories may estimate their own bits perfectly. Their disagreement tends to $\epsilon$. Thus no universal positive error threshold for all faithful states follows.

## A finite comparison

Take v equal to .05 or 1.95 with equal probability, $s=.2$, $b=.5$. Local crossing probabilities are .095581 and .723009. Classify high above their midpoint. With n packets the two conditional errors $e_0,e_1$ are exact binomial tails. In the simulation the noises and packets in the two labs are conditionally independent. For shared labels
$$
 q_n=e_0(1-e_0)+e_1(1-e_1)\le2e^{-n(r_1-r_0)^2/2}.
$$
For independent labels preserving the local distributions, put $u=(1+e_0-e_1)/2$. The disagreement probability is $p_n=2u(1-u)$. At n=64 these are about $1.14\times10^{-7}$ and .5. Ordinary correlated classical noise gives the same statistics.

For the complete classical records, the divergence **from the product law to the joint law** is at least
$$
 d(p_n\|q_n)=p_n\log(p_n/q_n)+(1-p_n)\log[(1-p_n)/(1-q_n)]
$$
by grouping records into agreement and disagreement and applying the log-sum inequality. This is the direction of [lautum information](tworegions-protocol.md). At 64 packets the lower bound is 7.30 nats, at 256 it is 28.62. The reverse binary divergence tends only to $\log 2$. Divergence growth alone does not contradict normality. A separate finite bound on this resource would be needed for a finite exclusion. The proof above uses vanishing event probabilities directly.

The code compares binomial tails with direct sums and simulates continuous noisy amplitudes. At n=64, 5,000 independent batches with seed 72014 gave disagreement fractions 0, .515 and .0112 for shared, independent and one-percent mismatched labels. Only the first two specified alternatives enter the decision at this size. Reject the independently drawn source for disagreement below .20. With .03 absolute error budget Hoeffding bounds the false alarm by $e^{-729}$ and the miss by less than $e^{-288.9}$. Verify the packet covariances, threshold, gain switching, path noise and independent electronics separately. Include missing records in the budget. A zero observed fraction is not proof of a zero probability.

**Decision.** The finite comparison tests two ways to drive an apparatus. It says nothing by itself about the existence of a different independent preparation. The infinite argument links the shared gain to a definite laboratory independence premise and explains why a boundary code alone does not fix it. The next question is whether the bounded detector model can be replaced by fewer calibrated field moments.
