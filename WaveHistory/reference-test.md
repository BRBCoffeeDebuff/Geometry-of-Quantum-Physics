# 27T · What two stations can actually check

[Reader](reference.md) · [Proof](reference-proof.md) · [Comparison fixed before calculation](reference-protocol.md) · [Numerical code](reference.py) · [Figure code](reference_plot.py)

## A local pair experiment first

Prepare a reference and a wave with two controlled modes, with joint state
$$
\sqrt p\,|0\rangle|0\rangle+\sqrt{1-p}\,|1\rangle|1\rangle,\qquad p=0.70.
$$
Use distinguishable systems, for example two two-level registers with a separately calibrated entangling rotation. The amplitudes and their relative phase are preparation inputs. The number $p$ is fixed by that rotation, not fitted to any of the marginals below. The ideal reference reads either the label ($Z$) or the balanced sum/difference ($X$). On the wave choose a meter $M$ testing the first component or the auxiliary $Y$ sorter with basis $(|0\rangle\pm i|1\rangle)/\sqrt2$. Here $Y$ labels the wave measurement, separate from any reference axis. Randomize settings independently. Retain both signs, times and failure flags per launch. These are dimensionless binary readouts, with no assumption of photon counts or a specified light energy.

Both sorted reference rays $\sqrt p|0\rangle\mp i\sqrt{1-p}|1\rangle$ give path-plus probability $p$ and sum-plus probability $1/2$. Any relative frequency of the two groups leads to those same reference predictions. Under the standard squared rule the full joint tables, with reference rows and wave columns ordered plus then minus, are

$$
ZM=\begin{pmatrix}p&0\\0&1-p\end{pmatrix},\qquad
XM=\frac12\begin{pmatrix}p&1-p\\p&1-p\end{pmatrix},\qquad
ZY=\frac12\begin{pmatrix}p&p\\1-p&1-p\end{pmatrix},\qquad
XY=\frac14\begin{pmatrix}1&1\\1&1\end{pmatrix}.
$$

Even an ordinary local classical sampler matches these tables. Draw a shared bit of bias $p$, use it for $Z$ and $M$, and use independent fair bits for $X$ and $Y$. Such a sampler does not establish the claimed waves or conditional preparations. This is a consistency experiment, not a Bell test.

## A free weight and a forced discrepancy

Replace only the direct probability of the meter event on a unit vector $f$ by $|\langle0,f\rangle|^4$. Assign the complement the remaining probability. The labeled pole responses remain one and zero. On the two rays labeled by $X$, the event probability is now $p^2$, independent of either label's frequency.

Allow the actual $Z$ plus weight at $M$ to be any $w$. Compare two directed differences of **unconditioned** probabilities,

$$
D_R=\Pr(Z+\mid ZY)-\Pr(Z+\mid ZM)=p-w,\qquad
D_W=\Pr(M+\mid ZM)-\Pr(M+\mid XM)=w-p^2.
$$

These are separate row and column totals over all launches at each joint setting. Their sum is $p(1-p)$. The best choice $w=(p+p^2)/2$ gives $\min_w\max(D_R,D_W)=p(1-p)/2=0.105$. It is also optimal for absolute discrepancies. Setting $w=p^2$ or $p$ hides the effect at one station, doubling it at the other. The ordinary rule replaces $p^2$ by $p$ and permits zero throughout. The product endpoints $p=0,1$ are blind. [Other preparations and linear programs](reference-gaps.csv) confirm the formula.

If a fraction $m$ of the **sorting results** is unidentified and only the identified groups are stipulated to prepare the two reference rays, the possible path-plus marginal at the sorter ranges from $(1-m)p$ to $(1-m)p+m$. This is a relaxation allowing arbitrary behavior in the unidentified subgroup. The least possible maximum absolute discrepancy becomes $\max(0,(1-m)p-p^2)/2$ by projection onto that interval and taking the midpoint. It vanishes from 30% missing onward for the chosen state. No amount of sampling restores that inference. This differs from independent erasure of an already generated binary record.

### Two ways to restore both marginal equalities

These are counterexamples for the specified four choices. They make no claim about arbitrary other sources or a physical mechanism.

* Change the **reverse** conditioning at the sorter. Use $w=p^2$, assign both sorting groups path-plus probability $p^2$ and sum-plus probability $1/2$ on the reference. The meter responses retain the prescribed fourth powers. The reference groups disagree with the stated directly prepared rays.
* Change the **forward** conditioning at the meter. Use $w=p$, keep both sorter predictions and let the meter in the two $X$ groups respond with probability $p$. This fails the direct fourth-power response on those two rays.

Use equal sorter frequencies for these tables and fair $X$ tags. All four marginal checks now pass. Neither conditional identity follows just from the absence of signalling.

## Fixed error analysis

The main simulated comparison uses complete binary records. A second control independently erases each station's sign with probability 0.02. Give a missing sign a separate cell and count it as zero for the **plus indicator**. Under independent equal erasure rate $e$ both expected differences scale by $1-e$. The detailed [tables](reference-cells.csv) have cells 0, 1, 2 for plus, minus, missing respectively. They include both-lost trials. The full quantum sampler calculates the joint amplitudes in each product basis. The alternatives use explicit probability tables. The optimization is not used to drive the quantum sampler.

With $n$ independent launches per joint setting, count a discrepancy if
$$
\max(\widehat D_R,\widehat D_W)>0.005+\sqrt{\log(200)/n}.
$$
Each difference is a difference of two independent Bernoulli means. One-sided Hoeffding gives $e^{-nt^2}$ for error $t$. The two differences share a sample, so use a union bound, which needs no independence between them. The familywise size is at most 1%. If one true difference is at least $d=(1-e)p(1-p)/2$, then with a 0.005 adverse allowance under each model, a sufficient count for 95% power is
$$
n\ge\frac{(\sqrt{\log200}+\sqrt{\log20})^2}{(d-0.010)^2}
$$
for $d>0.010$. [Power table](reference-power.csv) gives **1,802 per setting** for complete records and 1,885 with independent 2% erasure. The four settings include the additional diagnostic $XY$. One source and one preselected pair of differences are confirmatory. Other settings of $p$, loss cases, numerical matrices, half-samples and mismatches are controls.

In [100,000 synthetic launches per setting](reference-trials.csv) with 2% erasure, the ordinary maximum directed difference was 0.00075. The best compromise under the altered rule gave 0.10599 versus a 0.01228 threshold. The two mismatched controls give 0.00261 and 0.00128. Inspect both remaining marginal differences in the table too. These are synthetic results only. The simulator contains no propagation time or recovery process.

Source drift, phase errors, basis leakage and readout cross-talk can fake these differences. Independently verify each conditional preparation with a separate calibrated apparatus, calibrate the sorter and the tag on known states, swap detector labels, interleave controls and monitor the marginal rates, time distributions and failures at both stations under the remote choices. A prospective 0.005 budget per difference could reserve 0.002 for source and setting drift, 0.002 for misclassification and 0.001 for residual loss imbalance. Bound the *combined* effect on each difference, including uncertainty in $p$, by separate calibration. A statistical calibration requires its own confidence allocation. Do not use these nominal powers if nuisance bounds fail. A positive marginal change calls first for an apparatus and causal-order audit. A null within this sensitivity constrains this altered response **with** preparation matching and the stated loss model. It cannot establish a universal probability rule.

## Independent basis checks and a failed numerical variant

[All 263 sources](reference-bases.csv) include 256 seeded complex matrices and seven explicit controls. Project the coefficient vectors of the two traceless matrices onto their common perpendicular and diagonalize its Pauli matrix. Test sorting probabilities 0, 0.11, 0.5, 0.71 and 1. Separately reconstruct the two pure reference rays with the required coordinates $(m_Z,m_X,\pm\sqrt{1-m_Z^2-m_X^2})$, pull them back by solving a linear system and check orthogonality and the third components. Skip this inverse check for smallest singular value at most $10^{-5}$, marked by a blank. In the random sample the maximum conditional bias error was below $9\times10^{-14}$ and the independent check below $1.3\times10^{-13}$. The smallest random branch squared norm was 0.000204 rounded. These norms are conditioning diagnostics, not observed branch rates.

The first implementation used the diagonal difference of the two floating-point entries of $K_A$ and a singular-vector calculation. In the added small-branch stress case with rows proportional to $(1,0),(i,2\times10^{-5})$, a squared branch norm of about $10^{-10}$ amplified the conditional error to $3.74\times10^{-7}$, above the $10^{-9}$ target. The original result remains in the column `first_attempt`. For columns $r_j$ of $R$, let $w_j=\|r_j\|^2$ and $a_j=r_j^\dagger A r_j$. Compute the first traceless entry by $(w_1a_0-w_0a_1)/(w_0+w_1)$ and use a cross product for the common perpendicular when nondegenerate. Error fell below $3\times10^{-16}$ on that case. A branch with exactly zero norm was excluded from conditioning. This numerical remedy gives no uniform experimental stability as a branch vanishes.

For the diagonal 70/30 control the least unnormalized residual over real directions is 0.42, the smaller singular value of the restricted coefficient map. Requiring one basis to fix all three reference coordinates also gives minimum 0.42. These are residual norms for the traceless diagonal entries, not probabilities.

Run using [the recorded versions](README.md#reproduction), seeds 272000 and 272001.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B WaveHistory/reference.py
python3 -B WaveHistory/reference_plot.py
~~~
