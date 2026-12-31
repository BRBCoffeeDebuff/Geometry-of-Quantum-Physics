# 61Q · Two states can hold a four-slot click

[Index](README.md) · [Prior work and test design](mixed-ready-protocol.md) · [Program](mixed-ready.py) · [Data](mixed-ready-data.csv) · [Tests](mixed-ready-tests.csv) · [Probes](mixed-ready-probes.csv) · [Replay](README.md#replay)

A single pure starting state forced four distinguishable waves to have four possible places to go after absorption in [61P](after-click.md). Now let the receiver start at random in one of two orthogonal states. In the first it can absorb the first two pulses, in the second the last two. Both can use the **same two final states**. A reversible machine can do this at limited probability because the unsuccessful part of the wave also carries information.

At an absorption probability of one in eight for every superposition of four slots, **two physical states behind the mark suffice, and one is impossible**. For just one final state, the best uniform probability is one in sixteen. Both statements count all degrees of freedom that participate in the measurement, including any output bath. They exclude a spectator that never interacts. They impose no energy constraint beyond the chosen final sector.

![One accepted state allows a probability falling as the inverse square of the number of inputs. For more states some bounds and constructions differ.](mixed-ready.png)

There is a useful distinction here. The dimension of a sector counts how many distinguishable states can have the same mark. It is different from the amount paid to make the mark. Many distinguishable microscopic arrangements can share a common energy.

## Model and bound

Let $N$ be the dimension of a one-excitation input. Independently prepare the receiver in a finite mixed state with eigenvalues $p_i>0$, $i=1,\ldots,r$. Include all interacting degrees of freedom in a closed isometry on the input times its ready space. An accepting projection has physical dimension $k$ and may specify both a click and vacuum in a particular set of outgoing modes. Write $C_i$ for the accepted map from input to that sector with ready label $i$.

The horizontal concatenation $C=[C_1\;\cdots\;C_r]$ is a contraction, so $\sum_i C_iC_i^\dagger\preceq I_k$. This is stronger than having a separate contraction for each label. The acceptance effect is

$$
E=\sum_i p_i C_i^\dagger C_i .
$$

Stack the matrices $\sqrt{p_i} C_i$ vertically to form $H$. Thus $E=H^\dagger H$ and $\operatorname{rank}E\le kr$. Write $\|H\|_*$ for the sum of its singular values, $\|H\|_F$ for their Euclidean norm. By the triangle inequality on the separate blocks padded with zeros, followed by Cauchy–Schwarz twice,

$$
\boxed{
\operatorname{Tr}\sqrt E=\|H\|_*
\le \sum_i\sqrt{p_i}\|C_i\|_*
\le \sqrt{k}\sum_i\sqrt{p_i}\|C_i\|_F
\le\sqrt{k\sum_i\|C_i\|_F^2}\le k .
}
$$

Equivalently apply [54J's one-direction inequality](../OpticalStates/silentletter-proof.md#the-geometric-constraint) to each accepted output direction and use the triangle inequality. That earlier inequality supplies the basic geometry. Counting an untouched purifying system in the accepting projection would change this question. Conditioning on a pre-existing classical label while allowing uncounted external controls to respond to it would also change the physical model.

**One direction.** The condition $\operatorname{Tr}\sqrt E\le1$ is sufficient as well. Let positive eigenvalues be $a_j^2$ with unit eigenvectors $e_j$, and $s=\sum a_j\le1$. For $s>0$ set $p_j=a_j/s$ and $C_j=\sqrt{s a_j}\langle e_j|$. Then $CC^\dagger=s^2\le1$ and the effect is $E$. For $s=0$ take a zero map. Complete any such $C$ to an isometry by stacking it above $\sqrt{I-C^\dagger C}$ in a separate failure space. The construction can use blank extra coordinates. It assumes arbitrary isometries and does not establish compatibility with a particular time-independent interaction.

### Uniform response

For $E=PI_N$ with $P>0$,

$$
k\ge N\sqrt P,\qquad kr\ge N .
$$

When $1\le k\le N$, take $r=\lceil N/k\rceil$ equally weighted ready labels. Divide the incident modes into $r$ successive blocks of at most $k$. Let $C_i$ map its block onto distinct coordinates in the common accepting sector with amplitude $\sqrt{rP}$ and annihilate the other blocks. Then $E=PI_N$ and $\sum_i C_iC_i^\dagger\preceq r^2P I_k$. So $P\le1/r^2$ is achievable. At $k$ dividing $N$ the upper bound $(k/N)^2$ is attained. The construction and upper bound can differ at other sizes. We leave the corresponding maximum open.

For $N=4$, $P=1/8$, choose $k=r=2$. Each matched amplitude is $1/2$. The squared norm of the horizontal map is $1/2$. The average effect is $I_4/8$ for arbitrary complex superpositions. With $k=1$ the trace bound gives $P\le1/16$, attained with $r=4$. Full absorption on click means $G=E$ for the four train inputs. As in 61P the reference may go to an orthogonal click output **outside** the specified sector, with $F=4P$ in these two cases. Give the reference independent orthogonal output coordinates for each ready label. This realizes the required compressed optical ordering with zero cross terms. We have given no mechanism for the choice of the actual outcome.

**Failed shortcut.** With $r=N$ give each ready label unit amplitude to accept its matching mode into a common single direction. Separately these maps are contractions and predict $P=1/N$. Their horizontal concatenation has squared norm $N$. No closed isometry with this acceptance can implement them. Keeping a copy of the control label at the output would enlarge the sector. Discarding that copy in the dimension count hides the cost.

## A test that tolerates incomplete absorption

Use the [reference and train rates](after-click.md#proposed-direct-comparison) $F,P$ for the click effect $G$. Now $P$ refers to all clicks and $L$ is the joint click and outside-sector rate on random-sign trains. Thus $0\preceq E\preceq G$ and $\operatorname{Tr}(G-E)=NL$. Under [61N's order assumption](volume.md) we have $\det G\ge d^N$ where $d=wF$. For equal spacing use [61O](dark-train.md) to infer $G\succeq\ell I$. With both spectra sorted increasingly, $g_i\ge e_i$ by the variational principle. When $\ell>0$,

$$
\sqrt{g_i}-\sqrt{e_i}=\frac{g_i-e_i}{\sqrt{g_i}+\sqrt{e_i}}\le\frac{g_i-e_i}{\sqrt\ell}.
$$

Sum and use arithmetic–geometric mean on the square roots of $g_i$. The result is a lower bound on the physical dimension using just three measured rates and the optical premise,

$$
\boxed{k\ \ge\ \operatorname{Tr}\sqrt E\ \ge\ N\left(\sqrt d-\frac{L}{\sqrt\ell}\right).}
$$

If $\ell=0$ make no claim from this estimate. The large effect of $L$ near zero sensitivity is real for this estimate.

**Proposed test.** Keep [61P's source, monitoring and independent calibration](after-click-protocol.md) and take fresh data. For 40,000 reference and 40,000 random-sign trials, include all launches. The simultaneous allowance per rate is 0.012 including 0.002 systematic. As in 61P the sampling risk for a single decision is at most $6e^{-8}$. Use $d_-=w\max(0,\widehat F-0.012)$ with the smallest calibrated $w$, $P_+=\widehat P+0.012$, and $L_+=\widehat L+0.012$. Reject the combined hypotheses for $k\le1$ if calibration contradicts order or if the lower bound using these inputs exceeds one. In particular, missed photons outside the acceptance window must be covered in the leakage allowance.

For nominal $F=1/2,P=1/8,L=0,w=1/4$ we have $d_-=0.122$ and $\ell=0.05543$. The bound is **1.19326**, hence at least two directions. The mixed construction attains two. The old pure assumption would have implied four at the same nominal table.

[Simulated trials](mixed-ready-probes.csv) used seed 613964, 20,000 experiments per device, joint multinomial sampling for the two train rates and no injected bias. Both four-direction pure and two-direction mixed complete absorbers rejected the one-direction model every time. Neither a one-direction absorber at $F=1/4,P=1/16$ nor a transparent model did. The [hidden-phase model](dark-train.md) with one accepting state and failed order also rejected every time. This is a negative control. A rejection does **not** by itself certify two physical states. If both 61P and 61Q are separately tested, a union bound for the two designs is $12e^{-8}$ under their respective nulls.

The [program](mixed-ready.py) evolves mixed inputs as density matrices and separately with an untouched purifier. It checks the stacked singular values, directly tests the one-direction converse and tabulates [flat constructions](mixed-ready-data.csv) and a deliberately invalid control. [Checks](mixed-ready-tests.csv) cover 100 random cases at each of 2, 3, 4, 5, 6 and 8 input modes with unequal weights and missing components, tolerance $10^{-8}$. Standard quantum theory supplies every input and evolution law here. A classical randomized routing table can fit flat rates without satisfying this closed quantum model.

**Decision.** Mixed preparations reduce the required physical space behind a mark. A single direction still has a sharp limit. An independent measurement of the accepted effect would remove the optical order assumption that keeps failing in our controls. The next test should compare the cost of learning enough of the effect with that of learning it completely.
