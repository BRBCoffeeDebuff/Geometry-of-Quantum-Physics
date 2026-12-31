# 61V · One link can carry many waves

[Index](README.md) · [Prior work and test design](one-link-protocol.md) · [Program](one-link.py) · [Data](one-link-data.csv) · [Checks](one-link-tests.csv) · [Mixed cases](one-link-mixed.csv) · [Integration](one-link-steps.csv) · [Replay](README.md#replay)

A single connection can carry more than one independent wave shape. In a chain of eight coupled modes, the connection between the fourth and fifth modes can transmit **all four** independent shapes on its left perfectly. It takes time. Even using exactly the minimum total coupling across that connection leaves the payment ambiguous.

![A single central link at its transfer limit. Two embeddings give identical means but different spreads at the final time](one-link.png)

In the [known mirror chain](one-link-protocol.md) a wave initially on the left reappears in reverse order on the right. We use this to test two claims. First, the number of simultaneous links does not bound the number of physical states behind a mark. Second, a minimum of the geometric distance charged to the link does not by itself force an energy receipt. Both claims survive allowing a mixed initial apparatus.

## What crossing the boundary costs

Use a fixed orthogonal sum of left and right configurations in finite dimension, with projections $L,R$. This is a model of a cut in a single-excitation network. It does not count tensor factors in two spatial laboratories. Write $i\dot U=H(t)U$ in angular frequency units with piecewise continuous Hermitian $H$. Let $B(t)=RH(t)L$. Define
$$
\mathcal A=\int_0^\tau\|B(t)\|_*\,dt
$$
with the sum of singular values. This is a dimensionless angle. For an energy matrix divide by $\hbar$ first. It leaves motion entirely inside each side uncharged. Multiplying by $\hbar$ gives action units but does not make this the measured action gain.

The ready state is mixed with weights $q_i$ independent of an $N$-mode incident wave. All occupied incident and ready coordinates together lie on the left. Acceptance is an orthogonal projection onto a specified part of the right. Denote its amplitude matrix from those incident coordinates by $C=[C_1\ \dots\ C_r]$, blocked by ready label. The probability effect on the input is $G=\sum q_i C_i^\dagger C_i$. Then
$$
\boxed{\mathcal A\ \ge\ \sum_j\arcsin s_j(C)\ \ge\
\operatorname{Tr}\arcsin\sqrt G\ \ge\ N\arcsin\sqrt p}
$$
if every input succeeds with probability at least $p$. Here $s_j$ are singular values. A single link of maximum angular coupling $b$ must operate for at least $N\arcsin\sqrt p/b$. If the initial apparatus already extends across the chosen cut, or acceptance does not put the whole joint configuration on the right, the model must be reconsidered.

### Proof by successive angles

Follow the subspace $U(t)^\dagger L$ where the symbol $L$ also denotes its range. Over a time $dt$ its principal angles have sines equal, to first order, to the singular values of $B(t)dt$. Indeed the overlap lost out of $L$ in $U(t+dt)U(t)^\dagger$ is $-iB(t)dt+o(dt)$. The sines for equal-dimensional subspaces are the singular values of the projection from one onto the other's complement, padded by zeros. The sum of principal angles is a metric by [Neretin's Theorem A](one-link-protocol.md). For complex spaces pass to the real space with each principal angle duplicated and divide by two. If the subspace dimension exceeds half the total, take complements, which preserve the nonzero angles.

Apply the triangle inequality along a partition and take the limit. The endpoint distance is the sum of arcsines of the singular values of $RU(\tau)L$ since applying $U(\tau)$ to both endpoint subspaces preserves angles. Restricting input and output to form $C$ can only lower the ordered singular values by the variational principle. This proves the first inequality.

### Why a mixed preparation cannot save angle

Stack the matrices $\sqrt{q_i}C_i$ vertically to form $Z$, so $Z^\dagger Z=G$. This linear rearrangement contracts the operator norm by averaging squared output lengths. It also contracts the trace norm. For a rank-one input $uv^\dagger$ with $v$ in blocks $v_i$, the stacked matrix has trace norm at most $\|u\|\sum_i\sqrt{q_i}\|v_i\|\le\|u\|\|v\|$. Apply singular value decomposition and the triangle inequality.

For clarity, write $(a-t)_+=\max(0,a-t)$. Clip each singular value of $C$ at $t\ge0$. The stack of this clipped part has norm at most $t$ and the stack of the remainder has trace norm at most $\sum_j(s_j(C)-t)_+$. The singular value perturbation bound therefore gives
$$
\sum_j (s_j(Z)-t)_+\le \sum_j (s_j(C)-t)_+.
$$
For $0\le x\le1$ integrate these functions using
$$
\arcsin x=x+\int_0^1(x-t)_+\frac{t\,dt}{(1-t^2)^{3/2}} .
$$
This proves the second inequality. The third is monotonicity on the spectrum of $G$.

For nonzero transfer equality in the second inequality requires identical singular values up to zeros. The integrand weights are positive throughout the interior and the two continuous sums would otherwise differ on an interval. But
$$
\|Z\|_F^2=\sum_i q_i\|C_i\|_F^2\le (\max_i q_i)\|C\|_F^2 .
$$
Thus equality for nonzero $C$ requires a **pure** ready state. In particular no device reducing the accepted dimension below $N$ by a mixed preparation can attain the unrestricted angle minimum at positive $p$. With a pure ready state, rotate each incident basis vector into a separate accepted direction by $\arcsin\sqrt p$. Doing this successively through one active coupling at a time attains the minimum if the links can be controlled.

## A single fixed link at the minimum

Take $2N$ sites and the time-independent real symmetric nearest-neighbor generator with couplings $b\sqrt{j(2N-j)}/N$ across bond $j$, $1\le j<2N$. The middle bond has strength $b$ and rank one across the cut. The matrix is $2bJ_x/N$ in the dimensionless spin representation of size $2N$. Equivalently restrict $2N-1$ two-state factors to their symmetric subspace. Flipping one factor by the sum of Pauli $X$ matrices gives exactly the displayed square roots between consecutive normalized symmetric states. At $\tau=\pi N/(2b)$ each factor flips with phase $-i$, reversing the sites with common phase $(-i)^{2N-1}$. Thus all $N$ singular values of the transfer are one. The cost $b\tau=N\pi/2$ attains the bound. This is the [established spin mirror](one-link-protocol.md), now used as a check on the cut calculation.

### Same crossing, different receipt

Give each site the same total bare energy $4\Delta$. On the left the meter is empty. In the first receiver represent each right site by an orthogonal state with meter and residual energies $(2,2)\Delta$. In the second represent it by
$$
|j\rangle_{\rm right}\longmapsto
\big(|j;1,3\rangle+|j;3,1\rangle\big)/\sqrt2 ,
$$
with the two numbers denoting meter and residual energies in the same units. Embed the generator by this isometry and set it to zero on the unused complement. All states are in the same total sector. The crossing still has one singular value $b$. This counts a coherent coupling to one linear combination. A fabrication rule counting individual matrix elements in a fixed energy basis could give another cost.

Read acceptance as being on the right and measure the meter energy there. The second receiver has **$2N$ physical accepting directions** even though the coherent output before reading spans just $N$. A sharp meter readout resolves the two components and can leave the occupied subspace. This is exactly where replacing physical capacity by transmitted rank would go wrong. For every input and time both embeddings have identical left histories, overlaps, transfer and mean gain. At the mirror time, one pays 2, the other 1 or 3 with equal probability. Leave either device alone for another mirror time without reading it and it returns the incident wave up to phase. No durable irreversible mark is explained by the crossing.

## Independent checks and experiment

The [program](one-link.py) compares eigendecomposition, the analytic mirror and adaptive eighth-order integration on 2, 3, 4, 7 and 8 incident modes. [Tolerance refinement](one-link-steps.csv) reaches errors below $10^{-8}$. Near perfect transfer it computes angles from both sine and cosine via the two output blocks. [Controls](one-link-tests.csv) at four inputs give minimum transfer 0.96508 when stopped 3% early and 0.87257 when the first bond is weakened by 25%. Removing the center bond gives zero. [Mixed checks](one-link-mixed.csv) use 600 random three-stage propagators, seed 618919. They check the angle inequalities and ordered singular value sums; the small negative numerical residual tolerance is $10^{-8}$. The full trajectory [table](one-link-data.csv) refers to four input modes with $b=1$.

For the [proposed test](one-link-protocol.md), uniformly choose a left coordinate on each of 1,000 independent launches. At the mirror time count the joint event of success and gain outside $(1.5,2.5)\Delta$. The ideal rates are zero and one. Independently calibrate transfer time, source occupancy, meter resolution, collection and missed events within total absolute probability bias 0.05. Count ambiguity adversely and compare to one half, leaving equality undecided. The risk for either specified alternative is at most $\exp[-2000(0.45)^2]$. The separate control at double duration uses fresh launches without the middle readout. Ordinary wave arrays check the linear rotation. The receipt test requires a separate physical energy measurement and the stated preparation. Both quantum predictions use the same familiar squared-amplitude rule.

**Assessment.** A time integral of coupling strengths controls transfer through a boundary. A count of simultaneous links cannot replace the output dimension in [61U](capacity.md). This is a concrete constraint on what a proposed boundary description has to preserve. It is distinct from the [geometric flow of holographic entropy](one-link-protocol.md), and supplies no gravitational law. The next step is to quantify the extra angle required when accepting space is genuinely scarce.
