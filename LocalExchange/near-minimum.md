# 61X · A finite test of the minimum-angle explanation

[Index](README.md) · [Prior work and test design](near-minimum-protocol.md) · [Program](near-minimum.py) · [Data](near-minimum-data.csv) · [Checks](near-minimum-tests.csv) · [Calibration](near-minimum-probes.csv) · [Replay](README.md#replay)

The exact minimum in [61W](two-minima.md) would be hard to verify. Fortunately the implication survives some error. In a four-mode example with two accepted directions, estimating the mean for a set of inputs and allowing a crossing angle of 1.65 radians can still exclude payments separated by two units. This is just where the mean data without the angle bound fail completely.

**The dangerous assumption is knowing the whole connection.** If an equally strong second coupling goes uncounted, a receiver with exactly that two-unit difference passes the apparent test. An angle budget based on the visible cable alone is unsafe.

![The smallest angle test recovers the exact limit when the squared-sine test is weak. In the noisy example the allowed gap crosses two near 1.68 radians.](near-minimum.png)

## Two finite bounds

Use [61W](two-minima.md#general-theorem-and-equality) for $2\le k\le N$. Assume the physical dimension cap $k$, an independently calibrated upper bound $A$ in radians on the entire integrated crossing strength, and a guaranteed success probability $p>0$ for every incident input. Cap $A$ at $k\pi/2$ for the singular angles of the transfer $C$. Write $L=N\sqrt p$. If $L>k\sin(A/k)$ the premises are inconsistent. For a nonzero meter gap $g$ let $D$ be the width of conditional means over all incident waves and $W=D/g$. A positive lower bound $w$ on $W$ implies $g\le D_+/w$ for an upper estimate $D_+$.

Split the isometry $V=ZG^{-1/2}$ of the normalized successful amplitudes into $k$-row blocks $V_i$ by ready label, as in [61W](two-minima.md). Form the horizontal matrix $F=[\sqrt{q_1}V_1\ \cdots\ \sqrt{q_r}V_r]$. Then
$$
L\le\operatorname{Tr}\sqrt G=\operatorname{Tr}F^\dagger C,\qquad
FF^\dagger=\sum_i q_i V_i V_i^\dagger\preceq I_k,\qquad
\|F\|_F^2\le k-1+W .
$$
For the last inequality use the two extreme meter vectors as in [61U](capacity.md#proof-in-two-strips-of-a-probability-distribution). In every block their squared row lengths total at most $1+W$, since each is bounded by the maximum conditional probability of that outcome. Each other squared row length is at most one. Average over the ready weights. If the actual dimension is less than $k$, pad unused directions with zeros.

### 1. Squared sines

The $k$ singular values are $s_i=\sin\theta_i$, $0\le\theta_i\le\pi/2$, $\sum_i\theta_i\le A$. By Cauchy–Schwarz,
$$
L^2\le(k-1+W)\sum_i\sin^2\theta_i,\qquad
W\ge L^2/Q_k(A)-k+1,
$$
where
$$
Q_k(A)=\max_{1\le j\le k} j\sin^2\big(\min\{A/j,\pi/2\}\big).
$$

To verify the maximum, choose an optimal angle list with the fewest positive entries. It uses all the available budget up to saturation. For a pair with sum $u$, its contribution is $1-\cos u\cos(\theta_i-\theta_j)$. For $u\le\pi/2$ one can concentrate the sum in a single entry without lowering the value. For $u>\pi/2$ equalizing the two strictly improves an unequal pair. Thus all positive entries in the chosen optimum are equal. Each candidate in the formula is attainable as an angle list. There is no claim that every such list can implement the required detector.

For two angles and $\pi/2\le A\le\pi$, $Q_2(A)=1-\cos A$. At $N=4,p=1/8$ this gives $W\ge\cot^2(A/2)$. An exactly constant mean with a genuine split now requires at least $\pi$ radians. The [61S split contact](smallest.md) attains this. The cheaper contact with a fixed payment costs $\pi/2$.

### 2. The smallest angle

At lower success probabilities the preceding estimate can lose almost everything even at the exact minimum. To keep the information that all angles must be nearly equal, define
$$
S_+=k\sin(A/k),\qquad
f(t)=\sin t+(k-1)\sin\left(\min\left\{\frac{A-t}{k-1},\frac\pi2\right\}\right).
$$

The smallest angle $t$ lies in $[0,A/k]$. By concavity of sine, $L\le\sum_i s_i\le f(t)$. The function increases on this interval, so use $t_0=0$ if $f(0)\ge L$, or the unique root $f(t_0)=L$ otherwise. For $t_0>0$, take left and right singular vectors $u_i,v_i$ of $C$ and $b_i=\operatorname{Re}(u_i^\dagger Fv_i)$. Then $b_i\le1$ and $\sum b_i^2\le\|F\|_F^2$. It follows that
$$
S_+-L\ge\sum_i s_i(1-b_i)\ge\sin t_0\left(k-\sum_i b_i\right).
$$
With $[z]_+=\max(z,0)$ we obtain
$$
W\ge \frac1k\left[k-\frac{S_+-L}{\sin t_0}\right]_+^2-k+1.
$$
Use zero if $t_0=0$. Take the larger of both bounds and zero. These are deterministic consequences of one calibrated region, so using both introduces no extra statistical test. At the dimension-constrained angle minimum, $S_+=L$ and $t_0=A/k>0$. The second estimate returns $W\ge1$ exactly. Lowering $p$ or raising $A$ weakens the guarantees.

## A numerical margin and a broken boundary

Use [61T's 16 real and phase-shifted probes](range.md#finite-precision-on-four-modes) with fresh launches. At nominal rates $1/8$ and zero signed deviation from a receipt of 2, take the same absolute errors 0.002 and 0.004. They imply
$$
p=1/8-(1+6\sqrt2)0.002=0.1060294\ldots,\qquad
D_+=2\sqrt2(10)(0.004)/p=1.067035\ldots .
$$
At $A=1.65$ the two lower bounds on $W$ are 0.57209 and 0.13426. Hence **$g\le1.86517$** in units of $\Delta$. The angle allowance can increase only to about 1.67726 before the ceiling reaches two. [61T](range.md) by itself gives no finite result since $p<1/8$.

Use the off-nominal rule in 61T for $p,D_+$. Exclude the combined hypotheses allowing a gap of at least two if the bound is strictly below two or if the calibrated model is impossible. Require the previously specified 4 million independent launches per setting, all trials kept, and adverse biases including energy, loss and preparation within 0.0005 and 0.001 respectively. Simultaneous sampling failure is bounded by $64\exp(-18)$ for these two readings at all 16 settings. A separate **deterministic** upper bound on the crossing cost and a verified dimension cap are essential. Any confidence failure of those calibrations would have to be added. For example, a device with one known crossing block of trace norm at most $b$ over duration $t$ and independently bounded omitted norm integral $e$ can use $A=bt+e$. Measuring only the norm of one visible transition cannot establish $e$.

Take the 61S receiver with two orthogonal accepting rotations through $\pi/2$ each. If the second coupling is missed the recorded cost could be $\pi/2<1.65$. The actual cost is $\pi$. The actual gap is two, with uniform success and mean. All observations in the nominal table can remain exactly as predicted. This explicitly defeats an uncalibrated inference. Fully resolved individual receipts give a much cheaper [direct test](smallest.md#tests-and-limits) of those named devices.

## Independent checks and assessment

[Code](near-minimum.py) compares the maximum of squared sines against direct constrained optimization from 18 randomized starts for each of 13 angles and four dimensions. The largest absolute discrepancy is below $2.2\times10^{-12}$. [Checks](near-minimum-tests.csv) also include 240 random contacts per dimension 2, 3 and 4 with mixed preparations. Direct generalized eigenvalues of the conditional energy check both bounds to $10^{-8}$. [Angle curves](near-minimum-data.csv) include a weak control at $k=3$, $N\sqrt p/k=0.45$. The squared-sine estimate alone gives zero at the minimum, where the second gives one. [Calibration sweep](near-minimum-probes.csv) uses 250 deterministic settings, seed 619202 for random checks. No simulated count is evidence of a laboratory effect.

**Conclusion.** A finite statement survives. The whole apparatus has to be modeled to put an upper limit on the budget. Conventional quantum theory explains both the conditional constraint and the counterexample. The next issue is whether observing a return can replace the assumption that all the boundary couplings are known.
