# 83L · A quiet port tests an entire response

[Index](README.md) · [Prior work and test design](darkprobe-protocol.md) · [Program](darkprobe.py) · [Data](darkprobe-data.csv) · [Rational witnesses](darkprobe-witness.csv) · [Splitter](darkprobe-check.csv) · [Controls](darkprobe-controls.csv) · [Earlier device](darkprobe-earlier.csv) · [Trials](darkprobe-trials.csv) · [Replay](README.md#replay)

**One port of a beam splitter can test all the input levels at once.** Make two correlated beams. Keep one as a reference. Send the other through the unknown device, then mix its output with the reference. Adjust the splitter so the intended device leaves one port empty. All we ask of a detector there is whether it saw anything.

This apparatus is [Bai and Chiribella's published test](darkprobe-protocol.md). We ask what a nearly empty port implies for a **different** experiment. Block the device input. How often could the device then emit exactly one photon?

With the light source specified below, a device giving exactly one on at least 98% of blocked inputs must put some light in the monitored port on **at least 0.7058%** of ideal test launches. A possible device comes within six launches per million of this limit. The bound covers all deterministic one-mode quantum channels, even those that occasionally emit enormous pulses. It requires neither the correct mean response nor a ceiling on emitted energy.

![Certified upper and lower bounds on the least probability of light at the test port versus three possible single-photon probabilities with the input blocked, at two source strengths.](darkprobe.png)

The test is much less sensitive near the expected 25%. At a true value of 50%, some devices would light the test port only about once in eight thousand launches. **Perfect silence identifies the entire channel. A quiet afternoon in the laboratory does not.**

## Apparatus and what is trusted

Prepare an ideal two-mode squeezed vacuum in matched modes $R,A$,
$$
 |\Psi_x\rangle=\sqrt{1-x}\sum_{i=0}^\infty x^{i/2}|i\rangle_R|i\rangle_A,\qquad 0<x<1.
$$
The source parameter is a probability ratio. The mean number per input is $x/(1-x)$. Keep $R$ inaccessible to the device. Use the same deterministic normal quantum channel $\Phi:A\to B$ with no setting label in both tests. Discard all its other outputs. The reference count law remains $r_i=(1-x)x^i$ with the phase convention above. Set
$$
 c=\frac{R-\sqrt x B}{\sqrt{1+x}},\quad d=\frac{\sqrt x R+B}{\sqrt{1+x}},
 \qquad \alpha=\frac{x}{1+x},\quad s=1-\alpha .
$$
In these expressions the mode symbols denote annihilation operators. Count photons in $c$ with the other port ignored. The primary setting is $x=1/2$, one photon per input on average. Let $D$ be the probability of vacuum in $c$ before detector loss. Separately define $p=\Pr(B=1\mid A\text{ prepared in vacuum})$. Under this preparation and channel it is also the conditional probability given a count of zero in the untouched $R$ before recombination. No such simultaneous measurement is required.

Everything quantum in [83J](secondprobe.md) concerning input and output modes remains a premise. We drop the response requirements on $\Phi$. A classical wave with a shared random amplitude can cancel perfectly. That observation by itself supplies neither this source preparation nor a photon counter.

## Exact silence

If $D=1$ the two output modes after the splitter are vacuum in $c$ times some state $\sigma$ in $d$, since a pure marginal factors. Undoing the splitter, the reference has undergone pure loss of transmissivity $\alpha$ from $\sigma$. For the symmetric Weyl characteristic function,
$$
 \chi_R(z)=e^{-(1-\alpha)|z|^2/2}\chi_\sigma(\sqrt\alpha\,z).
$$
This follows directly by splitting a displacement and taking the vacuum expectation. Since $R$ is thermal of mean $x/(1-x)$ and $\alpha>0$, it fixes $\sigma$ uniquely as thermal of mean $(1+x)/(1-x)$. Thus the full pre-splitter joint state is fixed including coherences. Its $i,j$ block on $R$ equals $\sqrt{r_i r_j}\,\Phi(|i\rangle\langle j|)$. All coefficients are positive. The finite matrices are trace-norm dense, so the entire channel is determined.

That channel is the familiar quantum-limited conjugator. Heterodyne $A$ with outcome $z$ and prepare $|\bar z\rangle_B$. The conditional reference is $|\sqrt x\bar z\rangle_R$ by expanding the source, giving exact cancellation. For a vacuum input the heterodyne law $e^{-|z|^2}d^2z/\pi$ gives output counts $2^{-k-1}$ and $p=1/4$. The amplifier in [83I](turnnoise.md) implements the same channel by another route. No internal implementation is identified. At $x=0$ the port sees just the empty reference and certifies nothing.

## The finite question is a distance between probabilities

Take a mixture $t=(t_n)_{n\ge0}$ of possible total photon numbers. Conditioning on an ideal dark port and total $n$ would split a bright-port number state into amplitudes
$$
 u_{in}=\sqrt{\binom ni\alpha^i s^{n-i}},\quad 0\le i\le n.
$$
Use a separate category for each $i\ge1$ in the reference. Split $i=0$ into “one in $B$” and “anything else”. Write $r^p$ for the probability vector with entries $r_0p,r_0(1-p),r_1,r_2,\ldots$. In the matrix $V$ of binomial probabilities $u_{in}^2$, split row zero the same way, putting $s^n$ into the first entry if $n=1$ and the second otherwise. Then
$$
 \boxed{\quad\sup_{\Phi:\,p\ {\rm fixed}}D
 =\sup_{t}\left(\sum_j\sqrt{r^p_j(Vt)_j}\right)^2.\quad} \tag{1}
$$
The square roots are unit vectors in ordinary Euclidean geometry. Maximizing their squared overlap asks for the closest allowed ray. The mixture $t$ is a mathematical comparison state. The real device need not generate it.

**Upper bound.** Purify the channel by retaining its environment. The squared length of the projection of the resulting vector onto the dark subspace is $D$. It is the greatest squared overlap with a unit vector in that subspace, including any environment. Every such unit vector has a total count distribution $t$ and the category probabilities $Vt$ before the splitter. Both sides have orthogonal categories. Applying Cauchy–Schwarz within each gives (1) as an upper bound.

**Attainment as a supremum.** For any $t$ attach a different orthogonal environment flag $e_n$ to each total $n$ of the comparison state. Its amplitudes are $\sqrt{t_n}u_{in}$ on $|i,n-i,e_n\rangle$ in $R,B,E$. Multiply these amplitudes in each category $j$ by $\sqrt{r^p_j/(Vt)_j}$. For any unoccupied comparison category needed by $r^p$, fill with new orthogonal flags at allowed counts. The reference rows are orthogonal because equal flag and equal $B$ number imply equal $i$. Their squared norms are precisely $r_i$. Divide each row by $\sqrt{r_i}$ to obtain orthonormal images of the input number basis. This defines an isometry on the whole input. Its overlap with the comparison vector attains the proposed expression. The projection probability is at least that overlap squared. Together these prove equality of suprema. The same argument applies to any fixed coarse partition of the $i=0$ row.

## Controlling an infinite tail without an assumed photon ceiling

A witness for the lower endpoint is an explicit finite mixture $t$. Omitting positive terms above reference row $M$ only decreases its overlap. For an upper certificate choose any strictly positive list $g_j$. Another weighted Cauchy–Schwarz gives
$$
 D\le\left(\sum_j r^p_j/g_j\right)
 \sup_{n\ge0}\sum_j g_j V_{jn}.
 \tag{2}
$$
Use weight $1/10$ for all reference indices $i>M$. Check columns through $N$ directly. For every larger $n$ bound the weighted sum by $1/10+\max_j g_j\,\Pr(\mathrm{Bin}(N+1,\alpha)\le M)$ by monotonicity. The first factor includes the full geometric tail $10x^{M+1}$. It is nonincreasing in $p$ if the first weight is at least the second. This verifies the 98% statement for the whole one-sided alternative.

### Independent checks

* With $x=1/2$, $M=20$ and $N=170$, (1)–(2) give $0.99293566375\le\sup_{p\ge.98} D\le0.99294124991$. The first attempt with $M=8,N=70$ gave the useless upper bound 1. At $x=1/4$ our final enclosure is $[0.99669620177,0.99669625197]$. At $p=.25$ the exact optimum is 1. See the [complete table](darkprobe-data.csv).
* The program generates candidates by multiplicative updates of the mixture and a separate constrained optimization of the positive weights. Only the [integer witnesses](darkprobe-witness.csv) matter. Normalize the mixture column to sum to one. Divide the dual integers by $10^{13}$ in the order of the two split categories followed by $i=1,\ldots,20$. Blank dual entries are unused. Recheck using exact fractions and round square roots down to multiples of $10^{-15}$. The solver stopping messages do not enter either certificate.
* [Independent splitter dynamics](darkprobe-check.csv) exponentiates the two-mode rotation generator at fixed total on the smaller witnesses. At $p=.98,x=1/2$ the directly computed dark probability contribution through the retained rows is .990093156 against the constructive lower bound .990093143. Destroying coherence between the reference levels gives only .465510 there. For the [ideal benchmark](darkprobe-controls.csv), 96 total levels plus zero leave less than $8\times10^{-13}$ mass outside at $x=1/2$. Randomizing the reference drops the result to .522233. This is a check on preparation as well as the device.
* The [specific $H=99$ device](darkprobe-earlier.csv) of 83J gives $D=.756546$ at $x=1/2$. This is much easier to reject than the worst case. Its 80-level reference truncation gives a probability error bound $2x^{81/2}$ by bounding the norm of the omitted vector. The new optimization allows devices that fail the earlier mean-field conditions. No random sampling enters these tables.

## A prospective experiment without a photon ceiling

Select $x=1/2$ and test only the hypothesis $p\ge.98$. A nonempty port must produce a report with probability at least .80 for any positive occupancy, conditional on the specified mode. Suppose the total adverse error in the click rate is at most .0002 and the ideal channel's report probability is at most .0002. The conservative click floor for the alternative is $.80(1-.99295)-.0002=.00544$. On 2,048 independent resets reject this high-single-photon hypothesis if **at most two** reports occur, counting unresolved gates against rejection. The [binomial risk](darkprobe-trials.csv) is below .001054 and power at the adverse ideal rate exceeds .9915. Other settings are diagnostic.

Calibrate the source state, independence, phase, matched bandwidth, splitter, false reports, saturation and recovery across the tested regime. Loss or drift in the reference path changes the physical comparison. A small error in the angle alone does not imply a uniform probability error for arbitrary bright states. The stated budget is a sufficient assumption, not an achieved precision. The test covers a single channel unchanged when the source is blocked. A device with access to the reference or an external input label could defeat that inference.

**Decision.** One fixed, previously known interference test replaces the impractical exact number calibration in a different question about blocked-input statistics. Exact cancellation and the reference marginal fix the map. The finite bound uses ordinary overlaps of probability vectors and positivity, with no alternative quantum dynamics. The critical physical premise has moved to a trusted correlated source. Examine how much of that source must really be assumed.
