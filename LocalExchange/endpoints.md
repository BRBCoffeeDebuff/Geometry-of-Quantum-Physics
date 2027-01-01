# 74T · Two ends and one waiting reader

[Index](README.md) · [Prior work and test design](endpoints-protocol.md) · [Program](endpoints.py) · [Data](endpoints-data.csv) · [Quadrature](endpoints-quadrature.csv) · [Controls](endpoints-controls.csv) · [Trials](endpoints-trials.csv) · [Replay](README.md#replay)

**Two readers can test opposite ends of a ruler. The third waits.** Mark off lengths .61, .12 and .27 on a unit ruler. If a shared random point is in the left .61, the left reader reports early. If it is in the right .27, the right reader does. Those tests never compete. The middle reader needs no information about the other two shares. It plans a later report and cancels if it hears from either end.

Each length gets its fair chance. Shuffle the roles before each launch so that no particular arm is always late. One can even give every arm exactly the waiting curve of the [rotating wave](turnclock.md). For three arms the stop message may take up to **27.134% of the gate**. That is the exact boundary for a perfect single report in this timer model, numerically evaluated for this curve. No individual wave needs to turn through a quarter cycle to reproduce these first records.

![Three orders of the same lengths on a ruler and the probability that the late report survives the stop.](endpoints.png)

There is an important catch. Simply recording whether an end reader had a low threshold already reveals more about a preparation than a fixed detector of one excitation could. The classical device needs access to local normalized intensities as real numbers.

## Full triangle, exact zero-double boundary

Keep [74R's rules](stopdelay.md#what-is-local-in-this-comparison). Each of three stations receives only its local share and prearranged randomness, independent of the chosen division. There is no advance communication. A committed report may cancel another after delay $d$, perfectly at equality in the ideal design. Times are in gate units. The prescribed joint first law is $p_i F(t)$, where the CDF is continuous and strictly increasing from zero to one. Require the same apparatus for the entire closed triangle $\sum p_i=1,\ p_i\ge0$. Let $Q=F^{-1}$.

**Claim.** A perfect exclusive first record exists exactly when
$$
 d\le d_c=\min_{0\le u\le1}\{Q((2+u)/3)-Q(2u/3)\}.
$$
This means existence among the allowed local readers, with the fastest permitted veto. The condition is necessary by the three half-input pairs alone. Indeed the [inequality for observed times](stopdelay.md#proof-and-a-schedule-attaining-the-optimum) requires $F(s+d)\le 2/3+F(s)/2$ for $s\le1-d$. For $d>d_c$ choose an interior $u<1$ with gap below $d$. If $Q(2u/3)>1-d$, use $s=1-d$, otherwise use $s=Q(2u/3)$. Either choice violates that condition.

For sufficiency take independent uniform $U,V$ on $(0,1)$ and a uniform random ordering of arms $i,k,j$. Let
$$
 A=Q(2V/3),\qquad B=Q((2+V)/3).
$$
Reader $i$ plans $A$ if $U\le p_i$. Reader $j$ plans $A$ if $1-U<p_j$. Reader $k$ plans $B$ whenever $p_k>0$. All other times are infinite. Thus an exact boundary belongs to only one early reader. The middle interval has length $p_k$. If it is empty, the late reader stays silent. The first label has probabilities $p$ even at fixed ordering. Given the label, the ordering is still uniform and independent of $V$. Hence the first time is the mixture $(2F_A+F_B)/3=F$. Since $B-A\ge d$, a second report is always stopped. Permuting only the names **after** a recorded trial cannot do this. The permutation sets which reader waits.

For any $d$ the [shifted coupling](stopdelay.md#proof-and-a-schedule-attaining-the-optimum) replaces $V$ in $B$ with $(V+b)\bmod1$, where
$$
 b=\max(0,\max_{0\le s\le1-d}[3F(s+d)-1.5F(s)-2]).
$$
It preserves the first record and has $\Pr(B-A<d)=b$. On a profile with $r$ positive inputs, this design gives
$$
 D=(r-1)b/3.
$$
Indeed a stop is needed exactly when the late reader is nonempty and an end wins. Average $\mathbf1_{p_k>0}(1-p_k)$ over the three middle roles. At $d=.5$ for the three-mode rotation this gives 20.63% on an edge and 41.25% just inside. The jump comes from a plan keyed to **any** positive input. At $r=1$ there is never a second mark. The rate is optimal at the half-input obstruction. Optimality at a general interior input when $d>d_c$ remains unproved.

Could we sometimes skip planning $B$ for a small positive middle share $z$? For each fixed $z$ in $(0,1)$, let the other end share range over a countable dense subset of $[0,1-z]$ including its endpoints. The corresponding uncovered open intervals of length $z$ cover $(0,1)$. No misses on that countable family forces a middle report for almost every shared seed whenever its input is $z$, before hearing a veto. This applies to the fixed endpoint tests here. At $z=1$ the same conclusion follows immediately. Changing the early rule is a different question.

## Which part can a quantum instrument imitate?

For one occupied superposition and an arm detector, draw the delay independently from $F$. This gives the complete ideal time and arm record when $d\le d_c$. Even the random assignment of roles can be logged if the delay law is conditioned on the winning role. But log one more bit **before** arrival. At each end record whether its own threshold ($U$ or $1-U$) is at most $1/2$. Score one if the winner is an end with that bit set. Uniform assignment gives
$$
 P_{\rm bit}=\tfrac23\sum_i\min(p_i,1/2).
$$
The two preparations below have the same quantum density matrix $\mathrm{diag}(1/2,1/2,0)$.

| Equal lottery | Probability of that score in the classical plan |
|---|---:|
| $(|1\rangle+|2\rangle)/\sqrt2$ or $(|1\rangle-|2\rangle)/\sqrt2$ | $2/3$ |
| $|1\rangle$ or $|2\rangle$ | $1/3$ |

Here the notation inside the table denotes basis arms. Each component of the first lottery has half the intensity in each of two arms. A fixed one-excitation measurement including independent classical settings gives **equal** rates by linearity. This is also an instance of the [known restriction on joint measurements](endpoints-protocol.md). Extra physical signals conveying the preparation change the comparison. A literal laser pulse with a readable intensity is a different state.

**Prospective check.** Set $d=.10$. For a programmable receiver independently calibrate the two end comparisons, arrival windows, role independence, random signs, intensity fractions and veto latency. Use a fixed gate, retain every trial, score misses zero and declare any unresolved first tie by a fixed station ordering. Require contamination, loss, dark marks, imperfect shutters and timing errors together to bias each probability by at most .005, from separate characterization. Otherwise recompute the prediction or withhold the conclusion. With 1,024 independent launches per preparation compare the difference with $1/6$. The predicted values zero and $1/3$ lie on opposite sides. Each one-sided error is at most $\exp[-1024(1/6-.01)^2]<1.3\times10^{-11}$ under the respective assumptions. The 20,000 synthetic batches per case at adverse bias made zero classification errors. This tests access to a physical setting and a share. It supplies no evidence against quantum theory.

## Checks and decision

Run `python3 -B LocalExchange/endpoints.py` in a disposable copy. Seed 74020. Independent local schedules on 120,000 draws per setting reproduce the joint CDFs and multiple rates within .008, including .61/.27/.12, a nearly empty arm and both sides of the boundary. The uniform law has $d_c=1/3$, the rotation has $F(t)=1-\cos^4(\pi t/2)$ and $d_c\simeq.271340$. The second method sums interval lengths over all orders and integrates the clock on 128 and 4,096 quantiles. These grids have no sampling significance.

The [controls](endpoints-controls.csv) expose three different failures. Fixed roles preserve winner rates but the joint CDF error reaches .174. Using the same threshold at both ends produces early ties and about 17% multiple marks. An extra .6 gate delay on 5% of messages gives about 3.37% multiple marks with almost unchanged first records.

**Simplicity.** Two independent real draws, a random permutation, a normalized input scale, calibrated delays and a physical stop replace a rotating auxiliary field. The elementary construction solves the three-reader scheduling problem. Compared with a conventional arm measurement with one delay law, it needs more specific equipment. No random action spacing, energy supply or irreversibility follows. The next test removes an input after distribution and counts every silent gate. That tests the role of the known total without reading any hidden seed.
