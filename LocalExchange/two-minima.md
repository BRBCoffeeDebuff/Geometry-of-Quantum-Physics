# 61W · What two successive minima can fix

[Index](README.md) · [Prior work and test design](two-minima-protocol.md) · [Program](two-minima.py) · [Data](two-minima-data.csv) · [Checks](two-minima-tests.csv) · [Controls](two-minima-models.csv) · [Replay](README.md#replay)

The fastest four-mode receiver need not pay the same amount every time. Neither must the smallest receiver. But **optimizing the crossing after fixing the available room** can give a different answer. At the exact bound below, every energy the accepted meter could possibly display can be made certain on success by choosing the right incident wave. If the mean is the same for every wave, all those energies must coincide.

The qualification matters. We optimize over the preparation of the apparatus too. Keeping the original mixture fixed gives a counterexample even at its own optimum.

![The least coupling angle changes with available space and with the initial ready states](two-minima.png)

## Four waves at one success in eight

Use the [61V boundary](one-link.md) and [61Q receiver](mixed-ready.md). The cost is integrated crossing strength, in radians. Internal controls and preparation are unpriced. The left plot shows three compatible sector sizes. The right uses a pure state or a uniform mixture over the indicated number of ready states.

| Physical accepting directions | Occupied ready states | Minimum angle | If the conditional mean is independent of the input |
|---:|---:|---:|---|
| 4 | 1 | 1.44547 | Fixed payment |
| 2 | 2 | 1.57080 | Fixed payment |
| 2 | 4 equally weighted | 3.14159 | Either fixed or fluctuating |

Minimizing angle first gives the first value. Extra receiving space left free at that optimum allows the [split embedding](one-link.md#same-crossing-different-receipt). Then minimizing the number of accepting states among these cheapest devices removes that extra space. Minimizing dimension first gives two, since a single state cannot reach the specified probability. Then minimizing the angle over all allowed preparations gives the second row. The third row shows why a specified preparation cannot be silently changed.

## General theorem and equality

Fix $1\le k\le N$. The entire accepting sector has dimension at most $k$. Take a common closed unitary with independent initial ready state of finite rank $r$. All input and occupied ready configurations start on one side of the boundary and every accepted configuration is on the other. Let $G\succeq pI_N$ be the acceptance effect with $p>0$. Write $C=[C_1\ \ldots\ C_r]$ for the $k$ physical accepting rows, padding with zero rows if needed. Let $q_i$ be the positive ready weights. Stack $\sqrt{q_i}C_i$ vertically to obtain $Z$, with $G=Z^\dagger Z$.

Then $N\sqrt p\le k$ and the integrated angle obeys
$$
\boxed{\mathcal A\ge k\arcsin(N\sqrt p/k).}
$$
Attainment requires **$N=kr$ with all ready weights $1/r$**. Conversely if $k$ divides $N$ the lower bound is attainable for every feasible $p$ by suitably chosen controls. For other sizes this is a lower bound with no equality. We do not infer the actual optimum there from this proof.

To see this, let $s_j$ be the $k$ singular values of $C$ including zeros. Use the [61V angle estimate and trace contraction](one-link.md#why-a-mixed-preparation-cannot-save-angle). Convexity gives
$$
\mathcal A\ge \sum_j\arcsin s_j
\ge k\arcsin\left(\frac{\sum s_j}{k}\right),\qquad
\sum s_j\ge\operatorname{Tr}\sqrt G\ge N\sqrt p.
$$
At equality strict convexity forces every $s_j=\alpha=N\sqrt p/k$. Also $G=pI$. Set $V=Z/\sqrt p$ and call its successive $k$-row blocks $V_i$. Since $V^\dagger V=I$, each $V_i V_i^\dagger\preceq I_k$. The following Cauchy–Schwarz comparison is now tight:
$$
N\sqrt p=\operatorname{Tr}V^\dagger Z
=\sum_i\sqrt{q_i}\operatorname{Tr}V_i^\dagger C_i
\le\left(\sum_i q_i\|V_i\|_F^2\right)^{1/2}\|C\|_F
\le \sqrt k\,\sqrt{k\alpha^2}=N\sqrt p.
$$
Every occupied block has squared Frobenius norm $k$. Hence $N=\sum_i\|V_i\|_F^2=kr$ and $V$ is unitary. Equality also requires $C_i$ proportional to $\sqrt{q_i}V_i$ with a common constant. But $C_i=\sqrt{p/q_i}V_i$. All the weights must coincide.

Conversely choose a unitary $V$ of size $N=kr$ and set $q_i=1/r$, $C_i=\sqrt{pr} V_i$. The physical rows are orthogonal of length $\alpha=r\sqrt p\le1$. Rotate their normalized input directions into the $k$ accepted outputs through angle $\arcsin\alpha$. The input-dependent success probability is identically $p$. The orthogonal input complement may stay in place. As in [61S](smallest.md), degenerate incident energies and a residual system at the complementary energy allow a time-independent bare-energy-conserving implementation. No bound on the number of physical matrix elements of that interaction is imposed.

## What a meter can show at equality

Let $M$ be any sharp meter operator restricted to the accepted space. It must commute with the acceptance projection. The conditional mean for any unit input $v$ is
$$
v^\dagger V^\dagger(I_r\otimes M)Vv.
$$
The right side ranges over the full spectral interval of $M$ because $V$ is onto. In particular choose $v=V^\dagger(e_i\otimes u)$ for any unit meter eigenvector $u$ and any ready coordinate $e_i$. Whenever this wave succeeds, the receipt is the eigenvalue of $u$. No identification of the actual ready label on the trial is needed. Therefore, at the bound, the width of the conditional means **equals the full receipt gap**. If the means are constant, $M=\mu I_k$. This fixes the value only after the mean is supplied. It places no restriction on the choice of $\mu$ beyond independent conservation constraints.

### Assumptions that change the answer

* Minimize angle with no dimension cap. [61V](one-link.md) forces a pure ready state at equality but leaves the codomain free. If one then minimizes the dimension it is $N$, since the pure transfer has rank $N$. Without that last step a larger sector can conceal fluctuations.
* Keep $N=4,k=2,p=1/8$ and fix the apparatus in a uniform mixture of four ready labels. Now $\operatorname{Tr}G=\|C\|_F^2/4\ge1/2$. The sum of two squared singular values must be at least two, forcing both to be one. The angle costs at least $\pi$. Both [61S contacts](smallest.md) attain it with the same mean, one with zero variance and one with variance $\Delta^2$ on success. This is a genuine failure at the constrained optimum.
* Remove the common mean. At the second row's minimum choose meter levels 1 and 3. The accepted wave can give either with certainty for different input shapes. An average over input directions alone can equal 2 in this example.
* Replace the sharp energy with a noisy report. A subsequent classical randomizer can produce a spread with fixed mean. Its reported values would not establish fluctuation of the stored energy.

## Checks and an observable control

[Program](two-minima.py) generates Haar-distributed bases via complex Gaussian orthogonalization up to column phase conventions. It compares exact singular angles with joint Hamiltonian exponentiation and the generalized spectrum of the conditional means. [Table](two-minima-data.csv) uses one to four ready and accepting states and four transfer amplitudes. Unequal weights and unequal row strengths break equality. [Additional checks](two-minima-tests.csv) include 180 random contractions for each of six dimension pairs, among them $N=3,5$ with nondivisible caps. The sampled gaps give no lower bound on untested cases. Seed 617571, tolerance $10^{-8}$.

For [the five controls](two-minima-models.csv), take uniform random inputs among the four basis coordinates, keep all launches and count acceptance with a receipt outside $(1.5,2.5)\Delta$. The joint rates are zero for the fixed devices and $1/8$ for the two variable ones. With 1,000 independent launches per proposed comparison and an absolute bias cap 0.01 including source, timing, energy resolution, dark readings and all missing events, the midpoint $1/16$ has directional risk at most $\exp[-2000(1/16-0.01)^2]<0.0041$ under either named alternative. Leave equality undecided. For two separate comparisons the union bound is 0.0082. To tell the variable models apart by input dependence, test the extreme input directions separately. To verify angle optimization would require additional calibration of the full crossing generator and all invisible modes. These count comparisons cannot provide such a certificate.

**Assessment.** The mathematical reason for the fixed value is that equality makes every hidden direction accessible to the choice of input. The readout then cannot have a larger range than the means we observe. The [smaller-ready-rank shortcut](smallest.md#the-boundary-for-two-accepted-states) already suffices for the two-state example once that rank is known. The general result identifies when the geometry forces the required rank. Ordinary quantum dynamics and the probability rule are still inputs. A finite experiment cannot establish exact equality, so a quantitative failure margin is needed.
