# 81H · When an early record would be too accurate

[Index](README.md) · [Prior work and test design](oneblind-protocol.md) · [Program](oneblind.py) · [Data](oneblind-data.csv) · [Rank checks](oneblind-checks.csv) · [Receivers](oneblind-receivers.csv) · [Strength](oneblind-weak.csv) · [Trials](oneblind-trials.csv) · [Precision](oneblind-risk.csv) · [Replay](README.md#replay)

**The receiver can keep a copy of the early reading, rotate the wave, use a larger memory and consult the reading again. There is still a limit.** Send one known test signal. On other launches, secretly substitute signals for which the right answer to one of the questions is certain. The receiver cannot both predict every answer to the test signal before the question and correctly identify all the substitutes.

Count two kinds of error. With two right-angle directions the sum of the error rates must be at least **7.612%**. The best compromise misses 3.806% of each. It needs no clever early measurement. Always predict the common sign, and turn each measuring direction halfway toward the direction that makes that prediction certain.

![Independent random receivers and the exact relation between calibration errors and wrong predictions. The cross requires a leak outside the input model.](oneblind.png)

## A five-input test

Use [81G's directions](priceofchoice.md) in Bloch coordinates. Write $c=1/\sqrt2$, $s=(0,0,1)$, $u=(c,0,-c)$ and $v=(-c,0,-c)$. A plus sign means the positive eigenvalue in the chosen direction. Only the **incoming** qubit is trusted. No auxiliary description of the current preparation reaches the receiver. No restriction on what happens inside it. Fresh input labels and the later setting are private independent random choices. All receiver records and actions may depend on earlier history.

* Send the target $s$ one third of the time. Send each of $u,-u,v,-v$ one sixth of the time.
* Record two classical guesses before the setting. One possible rule from the stores is plus for the first question if $A>h$, plus for the second if $B>h$, with $h=(1+c)/2$. Otherwise guess minus. The proof permits **any** rule fixed before the late choice. Keep all credit levels and external controls the same across preparations at a given setting.
* Ask $u$ or $v$ with a fair coin. On target launches compare the actual sign with the early guess for that question. Call the mean disagreement $d$. On calibration launches where the setting matches the prepared axis count a wrong sign as an error, with conditional rate $e$. Retain unmatched calibration launches with zero score. Never condition on a click.

The sharp boundary for $0\le d\le l=(1-c)/2$ is
$$
 \boxed{e\ \ge\ l+c\big[d-\sqrt{d(1-d)}\big].}
$$
No error on the probes forces prediction error at least $l=14.645\%$. At the other endpoint exact prediction costs at least that much calibration error. An error-free qubit analyzer with a constant minus guess and an analyzer that measures $-s$ for either question attain the two endpoints respectively.

This removes [81G's assumption](priceofchoice.md) about a qubit isolated **after** reading the stores. It changes what is tested. [The chord controller](balanceaxis.md) uses both the prepared state and a position on a chord. Supplying the state label or its split fractions to the controller gives a second input. With that information the controller can implement both target thresholds and answer every matched calibration perfectly. The experiment tests whether one can dispense with that information while retaining the early record. It cannot rule out a hidden coordinate that leaves no accessible clue.

## Why one untested direction makes a difference

A collection of measurements is **compatible** when one measurement can supply a list of answers, from which any later setting simply selects its entry. The list is called a parent measurement. The following result concerns possible implementations of specified final outcome probabilities on *every* input. It does not prescribe an implementation of an already fixed internal device.

**Claim.** Consider finite-dimensional inputs, finitely many questions $j$ and answers $b$, and the same target density matrix $\rho$ for all questions, each asked with positive probability. Let $B_{b|j}$ be the effective measurement operators on the input, positive and summing to identity for each $j$. Perfect early classical prediction on the target is possible exactly if there are positive operators $C_g$ indexed by lists $g$, and positive $D_{b|j}$ supported on $K=\ker\rho$, with
$$
 B_{b|j}=\sum_{g:g_j=b} C_g + D_{b|j}.
$$
In particular $\sum_b D_{b|j}=I-\sum_g C_g$ is independent of $j$. The residual need not be a scalar times identity.

**Proof.** As in [Schlösser et al., Eqs. 3–8](oneblind-protocol.md), collect early records into their lists of guesses, including any independent random guesses. Joint probabilities of the recorded list and later outcome correspond to positive effects $G_{g,b|j}$ with $\sum_b G_{g,b|j}=E_g$ independent of $j$ and $\sum_g E_g=I$. The effective measurements sum over $g$. If a positive effect has zero probability on $\rho$, it kills its entire support. Thus $\sum_{b\ne g_j}G_{g,b|j}$ is supported on $K$ and lies below $E_g$.

There is a **greatest** part $T_g$ of $E_g$ supported on $K$. With $R=\sqrt{E_g}$ let $P$ project onto $R(\operatorname{supp}\rho)$. Then $T_g=R(I-P)R$. Indeed $0\le W\le E_g$ can be written $RHR$, $0\le H\le I$, by inverting $R$ only on its range. If $W$ kills the support of $\rho$, $H$ kills its image under $R$. Hence $H\le I-P$. This is the standard shorted operator construction. Subtract $C_g=E_g-T_g$ from the correct effect in each branch. What remains is positive and sums over answers to $T_g$, so summing these remainders over $g$ supplies $D_{b|j}$.

Conversely first measure the effects $C_g$ and the leftover $L=I-\sum_g C_g$. On a list, record it and answer accordingly. On $L$, record any guess and use the state after applying $\sqrt L$. Later measure $L^{-1/2}D_{b|j}L^{-1/2}$ on its range. This branch has zero probability on the target. It restores the required responses on all other states. This proves the equivalence.

**Consequences and failures.**

1. Full rank gives the [known equivalence](oneblind-protocol.md) with compatibility. If $\dim K=1$, each residual is a scalar multiple of $L$. A single lottery over lists with those normalized marginal probabilities supplies a parent for this part too. Thus even for **one pure qubit target**, perfect early prediction is possible exactly for compatible measurements. Compatibility of the final measurements does not require the original recorded list itself to be their parent on other inputs.
2. With two or more unused directions, put a constant answer on the target support and sharp, noncommuting spin measurements on a two-dimensional unused sector. The target is perfectly predictable. A parent would restrict to a parent of those two sharp measurements, which is impossible by the commutation criterion. A pure three-level example already suffices.
3. Compressing all measurements to a single tested ray always gives ordinary numbers. That shortcut would incorrectly allow even two sharp perpendicular qubit analyzers. Another failed extension changes the target with the question. Choosing the positive eigenstate of each question separately makes a constant plus guess perfect. The theorem needs a common target.

## Technical appendix — an exact noisy comparison

Let $P_s=(I+Z)/2$ and $S_j=c(\epsilon_j X-Z)$, where $X,Z$ are Pauli matrices and $\epsilon_1=1,\epsilon_2=-1$. For each early list $g=(g_1,g_2)$ with entries $\pm1$, put $F_{gj}=G_{g,+|j}-G_{g,-|j}$. The only constraint for each contrast given the early effect is $-E_g\le F_{gj}\le E_g$. Expanding the two errors from the five inputs gives for any $w\ge0$
$$
 e+wd=\frac{1+w}{2}
 -\frac18\sum_{g,j}\operatorname{tr}\!\left[(S_j+2w g_j P_s)F_{gj}\right].
$$
For fixed $E=E_g$ each trace is at most $N_j=\|\sqrt E(S_j+2wg_jP_s)\sqrt E\|_1$, by factoring $F_{gj}$ through a Hermitian contraction. Choosing its spectral sign attains this value.

Here is the key two-by-two estimate. Write $p=E_{11},q=E_{22},z=\Re E_{12},a=c(q-p)$, and $E'=\operatorname{diag}(p,q)$. The trace and determinant of a Hermitian two-by-two matrix give
$$
 N_j^2=(a+2\epsilon_j cz+2wg_j p)^2+4\det(E)(1-2cwg_j)_+.
$$
Use $\det(E)\le pq-z^2$ and $(1-2cwg_j)_+\le1+2cw\,{\bf 1}_{g_j=-1}$. Subtract $T=(a-2wp)^2+4pq(1+2cw)$ from the average of these two upper bounds. Expanding gives

| List | Difference from $T$ |
|---|---:|
| $--$ | $-2z^2-8cwz^2$ |
| $++$ | $-2z^2-8cwp^2$ |
| $+-$ | $-2z^2-4cw(p-z)^2$ |
| $-+$ | $-2z^2-4cw(p+z)^2$ |

Thus $(N_1+N_2)/2\le\sqrt T=\|\sqrt{E'}H\sqrt{E'}\|_1$ for $H=S_1-2wP_s$. Splitting $H$ into positive and negative parts bounds this last trace norm by $\operatorname{tr}(E'|H|)$. Sum over lists. Since $\sum_g E'_g=I$ and $H$ has eigenvalues $-w\pm\sqrt{1+2cw+w^2}$, we obtain
$$
 \boxed{e+wd\ \ge\ \frac{1+w-\sqrt{1+2cw+w^2}}{2}.}
$$

One branch $E_{--}=I$ with final contrasts $\operatorname{sign}(S_j-2wP_s)$ realizes equality. Its prediction error is $d=[1-(c+w)/\sqrt{1+2cw+w^2}]/2$. This sweeps the entire stated curve, including $d=0$ by a limit. Eliminating $w$ gives the formula at the beginning. At $w=1$ each analyzer is rotated through $\pi/8$ on the Bloch sphere and $e=d=\sin^2(\pi/16)$. The answer follows from the geometry of two dimensions and positivity. No law of propagation or pulse energy entered.

## Checks and one proposed test

Run `python3 LocalExchange/oneblind.py` with the [pinned environment](README.md#replay), seed 81008. The checks compare the projected square-root factor with block elimination including singular effects, dimensions 2 to 8, 24 replicates per row. A first implementation took a fresh square root of a numerically singular residual. It failed the $10^{-9}$ check at $5.21\times10^{-9}$. Reusing the original factor avoids amplifying rounding error. The largest residual is now below $8\times10^{-14}$.

The receiver search draws 2,304 random early measurements and optimizes the later signs by diagonalization. A separate strength scan uses fixed sharp final axes. Direct conditional sampling on 360,000 starts per case gives .03866 matched error and .03724 prediction error for the equal-weight optimum. Supplying the state label to the receiver achieves zero on both, a deliberately invalid control. Only the bound is a proof.

**Preselected test.** Use $w=1$ and 50,000 independent launches. Score one for target disagreement or a wrong matched calibration, zero otherwise. Log every launch. The mean is at least $(1-\cos(\pi/8))/3=.0253735$ under the input model, versus zero for a perfect controller with the extra label. Give missing or ambiguous relevant records one when testing the lower bound and zero when testing the ideal zero prediction. Compare each respective mean to .0126867. Below this rejects the qubit input comparison, above this rejects the perfect predictor with perfect calibration, with the respective adverse assignments. If ambiguity straddles the threshold draw neither conclusion. A total adverse systematic allowance .004 gives each one-sided Hoeffding error below .00053. This is the only primary statistic. Other weights explain the curve.

Use five privately randomized spin or single-excitation preparations, with an independent check of the incoming states **including any side modes**. A mean trace distance at most .002 from the specified preparations with the same auxiliary state changes any binary score by at most .002. Allow at most another .002 for timing, random choices, label leakage and logging errors together. These are requirements for using the stated error budget, not achieved tolerances. Use an independent source monitor and check distinguishability in timing, spectrum and power, including vacuum and multiple excitations. Block advance notice, log dark events and recovery, and classify missing or multiple signs in a fixed readout gate. Record an independent controls-off run. Moving the trusted boundary to the source leaves an important vulnerability. An unmonitored tag can identify which preparations are probes.

**Decision.** The test prices access to a private prediction. It places no limit on how a receiver turns a recorded sign into energy. The geometric account still has to explain how it knows the prepared state. The next question is how well the test tolerates a side mode that marks the target only partially.
