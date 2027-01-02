# 91U · A better payment can lose the label

[Index](README.md) · [Prior work and test design](amountonly-protocol.md) · [Program](amountonly.py) · [Data](amountonly-data.csv) · [Histories](amountonly-paths.csv) · [Certificate](amountonly-certificate.csv) · [Power](amountonly-power.csv) · [Replay](README.md#replay)

**For the best payment, some labels have to be lost.** In the [four-slot example](firstamount.md), score early squared error once and final squared error three times. If the reader must still tell the two signals apart perfectly, its best score is .27027027. Allow occasional confusion while keeping every payment irreversible. Three possible histories now give .26489246 or better. Even a reader with a continuous dial and unlimited coherent memory cannot get below .26488860.

![Three possible load histories and the shrinking numerical uncertainty in the optimum](amountonly.png)

| What the load receives halfway | Final level | Probability given high | Probability given low |
|---:|---:|---:|---:|
| .994600 | .994600 | .402470 | .002185 |
| .130462 | .999755 | .597116 | .000146 |
| .130462 | .130462 | .000413 | .997668 |

The two targets are one and zero. The nearly full early payment is occasionally made for the wrong signal, and cannot be withdrawn. On average the improvement on other trials is worth the risk under this scoring rule. These three records alone give a label error of .0013724 for equal priors. The reader pays something even on the unresolved outcome, including when the excitation is still to come. It needs access to an independent supply for that operation.

## Exact reduction to two small matrices

Use [91S's assumptions](firstamount.md) and no requirement to identify the signal. In label order high, low let the arrived and missing Gram matrices be
$$
 G=\begin{pmatrix}P&z\\z&P\end{pmatrix},\qquad D=I-G,\qquad z=Pc .
$$
Take any finite list of amounts. For each first amount $a$ let $E_a$ be the Gram matrix contributed by the arrived one-excitation components after that record, and $v_a$ the probability of this record on vacuum. For each pair $a\le b$ let $F_{ab}$ be the final branch Gram matrix. The exact constraints are
$$
 E_a\succeq0,\quad v_a\ge0,\quad \sum E_a=G,\quad \sum v_a=1,\qquad
 F_{ab}\succeq0,\quad\sum_{b\ge a}F_{ab}=E_a+v_aD .
$$
The diagonals of $F_{ab}$ are the conditional probabilities. This description permits arbitrary operations on arrived modes and an initially independent receiver. It does not allow a hidden wire from the source.

Necessity follows by keeping an environment for each measurement. The missing component sees local vacuum and its Gram matrix is multiplied by $v_a$. Cross terms vanish because the future modes are in orthogonal number sectors. Conversely factor the $E_a$ into columns in separate answer spaces. They realize the input Gram matrix, so an isometry implements the map. Send vacuum to orthogonal memory flags with amplitudes $\sqrt{v_a}$. Seal the first answer only. When the rest arrives, the conditional Gram matrix is exactly $E_a+v_a D$. A second isometry realizes the stated final decomposition. No restriction on energy supply or feedback speed is hidden in the proof. Real matrices suffice by taking real parts for these real input Grams.

Write
$$
 C_{ab}=\operatorname{diag}\big((1-a)^2+\lambda(1-b)^2,\ a^2+\lambda b^2\big).
$$
Twice the objective is $\sum_{ab}\operatorname{tr}(C_{ab}F_{ab})$. The grid problem is a finite linear optimization over positive matrices. For the continuous problem round both readings to the adjacent multiples of $1/n$ using **the same uniform number** for stochastic rounding. The rounding map is nondecreasing and unbiased. Each squared error increases by at most $1/(4n^2)$ in expectation. A causal reader can keep its original internal data and issue the rounded amounts, using the external supply. Independent rounding could decrease the second reading even with $a=b$ halfway between grid points, with probability one quarter. The common number gives a certified continuous error of at most $(1+\lambda)/(4n^2)$. Thus this reduction converges for every fixed penalty. At zero penalty it gives the first estimate in [91S](firstamount.md), at $c=0$ the arrived pair is already readable, and at $c=1$ the early laws are identical so a constant first payment $1/(2+\lambda)$ with a subsequent perfect label is optimal.

## An explicit upper bound

Here $P=c=.5$, $\lambda=3$. The following construction was chosen **after** inspecting a numerical search. Define $w(x)=(1,x)^T$, $t=.073684$ and $s=-.015661$. Put
$$
 p=\frac{3/8}{1-t+t^2},\qquad q=\frac{1-p(1+t^2)}{1-pt^2+2pts+(1-p)s^2}.
$$
Extract the row $\sqrt p\,w(t)^T$ from the arrived wave. The residual $G-pw(t)w(t)^T$ is positive of rank one by its determinant. On this extracted branch post $1/(1+t^2)$ and never add to it. Keep everything else, including vacuum, together. At the end extract the row $\sqrt q\,w(s)^T$ from the unresolved wave. The remaining Gram matrix $I-pw(t)w(t)^T-qw(s)w(s)^T$ is positive of rank one with diagonal $(h,l)$. The sign of $s$ is a relative phase.

Both unresolved histories start with
$$
 a=\frac{q+4h}{q(1+s^2)+4(h+l)}.
$$
The second row then rises to $1/(1+s^2)$ and the last stays at $a$. Substitution gives the [three records](amountonly-paths.csv). All amounts and probabilities in this calculation are rational. The program separately rotates the actual amplitudes and verifies the two orthogonal extensions. Changing either early output into a perfect label would require a different first operation.

## A lower bound independent of solver status

Fix a single real symmetric matrix $K$. For every starting level $a$ find a positive matrix $H_a$ such that
$$
 C_{ab}\succeq K+H_a\quad(b\ge a),\qquad
 \operatorname{tr}(D H_a)\ge h_0 .
$$
The objective is then at least $(\operatorname{tr}K+h_0)/2$, since $\sum F_{ab}=I$ and $\operatorname{tr}(H_aE_a)\ge0$. Use
$$
 K=10^{-5}\begin{pmatrix}-2192&29840\\29840&-8595\end{pmatrix},\qquad
 H_a=\frac{h_0 w_a w_a^T}{w_a^T D w_a}.
$$
The [integer directions](amountonly-certificate.csv) specify $w_a=(u,v)^T$ for each grid point at $n=1024$. Check the following for each $i\le j$ where $a=i/n,b=j/n$. In units of $1/M$, $M=100000n^2$, write $C_{ab}-K$ as the matrix with diagonal $X,Z$ and off-diagonal $-Y$. Check $X>0,\ XZ>Y^2$. The rank-one inequality then reduces to
$$
 h_0\le\frac{(XZ-Y^2)(u^2-uv+v^2)}
 {2M(Zu^2+2Yuv+Xv^2)}.
$$
The lowest right side, rounded down to trillionths, is .637649110176. Subtract $1/n^2$ from the grid lower bound. The [certified bracket](amountonly-data.csv) has width below .000003852, separate from experimental error.

Initial linear programs added cuts based on eigenvectors. Their objective stabilized even when some constraints failed. At 256 intervals after 20 steps an unchecked slack eigenvalue was about $-.0252$. These searches suggested the matrix above but do not certify anything. The program checks every fraction directly, regardless of the quality of the proposed direction. Run **python3 -B LocalExchange/amountonly.py** in the [pinned environment](README.md#replay), seed 91021. Add **--explore** to inspect the failed preliminary optimization and the support search. The three-history construction is an upper bound. Its exact optimality is open.

## Would a counter see the difference?

The [registered comparison](amountonly-protocol.md) uses the same target and calibrated load in both readings. Against a reader claimed to retain a perfect label, the predicted improvement is .005378 in weighted squared error. A conservative test needs 23449624 independent attempts. Allow an adverse change of one quarter of that improvement and reject the perfect-label score restriction below .26758136 at one-sided risk .005. Independently control source purity, timing, work supplied to the load, dark outputs, extra inputs, recovery and meter errors. Credit actual amounts in silent trials and charge four on invalid records. With .1% invalid records no simulated experiment out of 20000 resolved the difference. See [forecasts](amountonly-power.csv). Even a label error of about .000020 makes [91T's robust bound](lastlabel.md) too weak to exclude this score. Small apparent improvements require a verified definition of what was preserved.

Linear optical mode rotations reproduce the branching fractions for coherent inputs. A discrete controller that sets one amount per launch is an extra operation. The standard single-excitation calculation already gives the entire prediction under the instrument assumptions. There is no evidence of a new unit of action.

**Decision.** The requirement to retain the exact label costs something. An important remaining assumption is the ability to make an early transfer even on vacuum.
