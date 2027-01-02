# 65X · A triangle for three consecutive readings

[Index](README.md) · [Prior work and test design](threebits-protocol.md) · [Program](threebits.py) · [Data](threebits-data.csv) · [Generators](threebits-check.csv) · [Later delays](threebits-lag.csv) · [Trials](threebits-trials.csv) · [Replay](README.md#replay)

Look at three equally spaced readings from a resting detector. Count the strings **101** and **010**. These are the two ways for the middle reading to differ from both neighbors.

Suppose the bit changes on 40% of adjacent pairs and spends half the time at each value. In a continuous model of reversible thermal relaxation, each of these two strings has probability at least 8%. Together they must have probability **below 20%**. Every point in that small triangle, including the two lower edges and excluding the sloped edge, is possible. At most four internal states suffice.

![At fixed frequency and change rate the permitted triple probabilities form a triangle. Two models agree on the entire three-reading law and separate at longer delays.](threebits.png)

This calculation also corrects a tempting inference from [65V](restingbit.md). The **specific** three-state matrix in that study cannot be a continuous thermal process. A **different** three-state rate model gives exactly the same eight equilibrium triple frequencies. A later reading or a separate constraint on preparation can distinguish the models.

## The complete comparison

Assume a stationary, error-free binary observation $Y$ of a finite-state continuous-time Markov chain with detailed balance and passive observations at times $0,\tau,2\tau$, $\tau>0$. The bit is a fixed function of the state. Assume the input triple table is nonnegative and normalized with matching first and last pair marginals. Put
$$
 q=\Pr(0),\quad e=\Pr(01)=\Pr(10),\quad z=\Pr(101),\quad w=\Pr(010).
$$
In binary order $000$ through $111$ the eight probabilities must be
$$
 (q-2e+z,\ e-z,\ w,\ e-w,\ e-z,\ z,\ e-w,\ 1-q-2e+w).
$$
This follows by summing over endpoint bits. Every stationary binary triple is therefore symmetric under reversal, even for an underlying drive that dissipates energy. Reversal symmetry alone gives no test here.

For $e>0$ a continuous thermal realization exists **if and only if**
$$
 \boxed{qz\ge e^2,\qquad (1-q)w\ge e^2,\qquad z+w<e.} \tag{1}
$$
It can be connected. The minimum number of positively occupied hidden states is two plus the number of strict inequalities among the **first two**. For a discrete reversible step, the first two suffice. At $e=0$ static states realize any $q$. A connected finite rate chain with both readings of positive mass cannot give zero flow. A single constant reading needs only one state.

### Necessity

The two variance checks follow from [65V](restingbit.md). Let $H_i$ be the probability that the bit at the next reading differs from the current display starting at state $i$. Conditional on the full middle state, past and future differ independently with that same probability. Among zeros the first and second moments are $e/q,z/q$. Among ones they are $e/(1-q),w/(1-q)$. A strictly positive variance requires at least two states in that group.

Set $P=\exp(\tau Q)$ and regard $Y$ as a zero-one vector in the equilibrium inner product. Then
$$
 e=\langle Y,(I-P)Y\rangle,\qquad
 z+w=E H^2=\|(I-P)Y\|^2 .
$$
The difference $e-z-w$ is $\langle Y,P(I-P)Y\rangle$. All eigenvalues of $P$ belong to $(0,1]$. Positive flow implies a component of $Y$ with eigenvalue below one, so the difference is strictly positive. Equivalently the probability of different endpoints at two intervals, $4e-2(z+w)$, exceeds the one-interval value $2e$. These [spectral facts](threebits-protocol.md) are prior work.

### Sufficiency and minimal state count

Make one active zero of mass $e^2/z$ and one active one of mass $e^2/w$. Allocate any leftover mass in each group to one additional frozen state. The first inequalities ensure there is room. Let the active zero change with probability $a=z/e$ and the active one with probability $b=w/e$. They exchange equal flow $e$ and give the required probabilities of two consecutive changes. This realizes the full discrete law because $z,w\le e$ by nonnegativity of the table.

When $a+b<1$, the active two-state transition matrix comes from the rate generator
$$
 Q_{\rm pair}=\frac{-\log(1-a-b)}{(a+b)\tau}
 \begin{pmatrix}-a&a\\b&-b\end{pmatrix}.
$$
The masses and rates saturate the state count lower bound.

For a connected realization, add a small independent thermal reset of probability $\eta$ during the interval. Write $p_0=q,p_1=1-q$ and $z_0=z,z_1=w$. A state in group $i$ with original flip probability $H'$ now has $H=(1-\eta)H'+\eta p_{1-i}$. Build the pair and any frozen states for the **adjusted** parameters
$$
 e'=\frac{e-\eta q(1-q)}{1-\eta},\qquad
 z'_i=\frac{z_i-2\eta p_{1-i}e+\eta^2p_i p_{1-i}^2}{(1-\eta)^2}.
$$
Then $p_i z'_i-e'^2=(p_i z_i-e^2)/(1-\eta)^2$. Thus no variance inequality changes its equality status. The strict flow and spectral inequalities persist for small enough $\eta>0$. Add the rate matrix $[-\log(1-\eta)/\tau](\mathbf 1\pi^T-I)$ using the new stationary masses $\pi$. The two generators commute, so exponentiation gives precisely the stated reset. All distinct states now communicate. This changes later readings while fixing the complete triple law.

## What the previous examples imply

Both [65V](restingbit.md) and the selected finite [65W](continuousbit.md) model have $q=.5,e=.125,z=.078125$. The former gives $w=.03125$, the latter .04181628. They agree on the four summaries used to price the written zeros and differ among the resting triples centered at one. Each resting table separately satisfies (1). Three internal states suffice for the first, four are required for the second.

With the first table the disconnected and connected reconstructions give endpoint change probabilities .25 at one delay and .28125 at two. At twelve delays they give .285714 and .423805. The [later measurements](threebits-lag.csv) are calculated from the full matrix powers. They have not been fitted. Equilibrium matching at three dates does not imply a common persistence time.

## Experimental comparison and replay

Run **python3 -B threebits.py**, seed 65024. Generate [180 independent rate matrices](threebits-check.csv) with three to ten states, exponentiate, enumerate every hidden triple, then construct a connected model and exponentiate again. The eight-bin errors are below $10^{-10}$. The script also checks frozen outputs, a two-state limit, cases with one hidden variance zero and a control possible only as a discrete reversible step within the two classes.

For the primary test let $D$ be the number of observed changes in one triple, not the number of underlying jumps. Use the score $1_{D=2}-D/4$. Its mean is $z+w-e$ and its range length is .75. The control $q=.5,e=.2,z=.14,w=.11$ gives .05, while $z=w=.09$ at the same $q,e$ gives $-.02$. On 20,000 independent equilibrated triples reject the continuous reversible model for sample mean above .025. Allow .005 total adverse bias, retain invalid observations at the minimum score and log them. At either the null boundary or the specified control the relevant one-sided sampling bound is $\exp[-2(20000)(.02)^2/.75^2]<e^{-28.44}$ plus calibration risk. The [simulated results](threebits-trials.csv) were .05084 and $-.02050$. The variance tests and later delays remain diagnostics.

Calibrate equilibrium sampling, temperature, spacing, independent resets, missed transitions in the electronics, readout disturbance and classification. A noisy meter with its own fresh randomness may require a different observation model. Ordinary quantum jumps restricted to populations can realize these same classical rates. Coherent rotations, inertial dynamics with time-reversed velocities, driven gates or active probes may defeat the hypotheses. Rejection does not identify a particular alternative. Neither thermal compatibility nor the minimum state count selects a single outcome.
