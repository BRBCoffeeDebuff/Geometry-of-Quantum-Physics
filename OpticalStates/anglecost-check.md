# 40G · A finite witness for the cost of coherence

[Reader](anglecost.md) · [Proof](anglecost-proof.md) · [Originality and tests](anglecost-protocol.md) · [Replay](README.md#replay)

## Test only one interference term

For an arbitrary controller under the same conservation law, let $p_k,q_k$ be the probabilities of number change $k$ on the zero and one inputs. Set
$$
c=\Re\langle1|\Phi(|0\rangle\langle1|)|2\rangle .
$$
Prepare $(|0,1\rangle+|1,0\rangle)/\sqrt2$ on the signal and a bypass reference. Apply the tested channel to the signal only. Resolve the two projections onto $(|1,1\rangle\pm|2,0\rangle)/\sqrt2$, reporting $+1,-1$ or zero on the entire remainder. The mean is $c$. These projections conserve total number, although a calibrated two-mode analyzer is still required. The reference must have no interaction with the controller.

For any integer $K\ge1$ the following holds without assuming the channel is exactly the desired one,
$$
\boxed{\displaystyle
\mathbb E B\ \ge W_K=
\sum_k\min(k_+,K)q_k+2c-0.4p_1-1.6q_1 .}
$$
**Proof.** Averaging over the initial stock phase leaves all three types of data unchanged. The coherence is an equal-shift matrix element. Let $x_b,y_b$ be the joint masses of starting stock $b$ and gain one for the two inputs, and $c_b$ its contribution to $c$. By positivity $c_b\le\sqrt{x_by_b}$. Subtract the mean positive gain on input one from mean initial stock. At $b=0$ both upward masses vanish. At $b=1$ the difference in this row is $P_1-y_1\ge(x_1-y_1)_+$. For $b\ge2$ the gain-one events leave at least one unused unit, giving at least $y_b$. The two scalar inequalities
$$
2\sqrt{xy}-0.4x-1.6y\le(x-y)_+,\qquad
2\sqrt{xy}-0.4x-1.6y\le y
$$
follow respectively from $2\sqrt{xy}\le x+y$ and $2\sqrt{xy}\le0.4x+2.5y$. Sum over $b$ and truncate the positive gain downward. This proves the witness using finite observations. No tomography or exact saturation assumption enters it.

At $t=1$ the random-angle channel gives $p_1=1/e$, $q_1=1/(2e)$ and $c=1/(\sqrt2 e)=0.26013005$. The full number-only construction of [40F](reserve-proof.md) with distinct tags has $c=0$. For $K=5$, $W_5=1.44292962$ for the phase-preserving target, strictly above the number-only minimum $1+1/e$. It is a lower bound, below the exact minimum for the channel.

## Prospective comparison

Predeclare three independent cohorts of 300,000 launches each, randomly interleaved. Record every trial. On vacuum input use the score $-0.4$ for output one and zero otherwise. On number-one input use $\min((m-1)_+,5)-1.6\,1_{\{m=2\}}$. For the entangled input take twice the signed projection score above. Sum the three sample means. Reject a claimed starting mean of **at most 1.368** if that sum exceeds 1.40, provided a total absolute score bias of at most 0.005 has been independently established.

The three score ranges have widths 0.4, 5.6 and 4. Hoeffding's bound for the sum of the three means gives $\exp[-2n a^2/(0.4^2+5.6^2+4^2)]$ for a one-sided deviation $a$ with $n$ launches per group. Using the worst shifts gives [size below 0.000101 and miss probability below 0.000000013](anglecost-test.csv) at the stated target. This is one confirmatory threshold. Calibrate the starting supply and conservation law separately, including hidden pumps, monitor losses, source purity, reference path phase, analyzer visibility, missed launches, dark events, dead time and leakage between trials. Errors of 0.0005 in total variation for each full record would together use the entire score bias allowance. A statistical calibration needs its own error budget. These are demanding assumptions. The witness tests available stock, without a measurement of heat, a unique outcome mechanism or a discrepancy with quantum physics.

## Reproduction and negative controls

Run [anglecost.py](anglecost.py) and [anglecost_plot.py](anglecost_plot.py) per the replay. Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. No random numbers or integration time step.

* In the [linear program](anglecost-grid.csv) the variables are the nonnegative starting masses assigned to allowed pairs $(b,k)$, averaged over the two inputs. The column sums equal $(p_k+q_k)/2$. Each stock row has zero inner product with $(p_k-q_k)/(p_k+q_k)$. Minimize the stock-weighted sum. This solver is independent of the analytic allocation. For truncated shifts through $K$, normalize each input probability law separately. The first run in plain probability units reported infeasibility at $t=0.1$ and $0.01$ for some cutoffs. Scaling masses by a million and dropping one redundant balance constraint removes this numerical artifact. The code checks the full unscaled residual, including the dropped row.
* Cutoffs 5 and 10 at $t=1$ gave cost errors of 0.01560 and $1.01\,10^{-6}$. At 18 and 32 the largest absolute cost error of the linear program across seven strengths was below $8.5\,10^{-13}$. The [explicit starting distribution](anglecost-stock.csv) is checked independently for normalization, balance and mean. For $k>K\ge2$ the missing terms in its mean are $k[p_k+g(q_k-p_k)]$ by the proof. Here $p_k\le1/k!$, $q_k\le(k+1)p_k$ and $g\le501$ at the tested strengths. Thus the omitted mean is at most $\sum_{k>K}k[1+501(k+1)]/k!$, bounded by twice its first term at $K\ge5$. At 32 it is below $2\,10^{-31}$. This truncation estimate applies to the explicit construction, not the roundoff of the separately normalized linear program.
* The [phase check](anglecost-phase.csv) exponentiates the finite oscillator generator, changes the angle uniformly and averages the outer products of the first two columns, retaining off-diagonal input data. Compare every entry against the sum over the explicit conserving isometries. At four angles distinct shifts coincide modulo four, giving errors as large as 0.2253. At 12 angles the maximum remains about 0.000185 even when increasing the oscillator basis from 16 to 32. At 64 angles and 32 levels the largest error is below $2.9\,10^{-14}$. A correct single contrast alone would have missed these aliases.
* [Omitting the drive](anglecost-data.csv) costs zero. On the normalized entangled input the trace distance to the target is $(1-w+\sqrt{(1+w)^2-d^2})/2$, where $w=(p_0+q_0)/2$ and $d=a_{00}+a_{10}$ with the second index the shift. This follows by diagonalizing the difference in the zero-shift block and adding the positive trace elsewhere. The other column is the uniform fidelity-based bound from the proof. At $t=0.001$ the entangled input error is about 0.002116. The stronger uniform bound $3t$ also tends to zero. No finite precision test here establishes the discontinuity at zero.
