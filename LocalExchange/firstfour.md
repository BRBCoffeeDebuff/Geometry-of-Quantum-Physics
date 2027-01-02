# 68Y · The third pulse tests the phase story and the fourth tests entanglement

[Index](README.md) · [Prior work and test design](firstfour-protocol.md) · [Program](firstfour.py) · [Data](firstfour-data.csv) · [Endpoints](firstfour-endpoints.csv) · [Controls](firstfour-controls.csv) · [Grid](firstfour-grid.csv) · [Trials](firstfour-trials.csv) · [Replay](README.md#replay)

**The first two pulses can always be imitated by random phase shifts in this model. Three can disprove that account. Four can show entanglement.** These are the shortest possible lengths under the assumptions below. The memory can have any finite size. One two-level cell suffices for both separations.

Give each pulse two possible routes. Write Z for reading the route as a sign and X for recombining the two routes and reading the output as a sign. On a triple measure **X, Z, X**. Multiply the three signs. A phase shifter can change the interference at either end. It leaves the middle pulse equally likely to take either route. However intricately the three phase shifts are correlated, the average product is zero. A simple shared memory gives +1 every time.

There is a catch. A source could secretly choose two random X signs for the outside pulses and put the middle pulse entirely on the route giving their product. It would pass the triple test. To expose that trick, launch **four** pulses and choose at random which consecutive triple to test. An arbitrary mixture of separate wave states cannot get more than 75% positive products. The same shared memory gets 100%.

![Two neighboring correlations are limited to a triangle for mixtures of separate states. A repeated two-level interaction reaches the top right corner](firstfour.png)

[Earlier photon experiments and cluster-state tests](firstfour-protocol.md) already exhibit the role of neighboring triples and of the two outer detections. This study asks which shorter explanations are guaranteed by the apparatus assumptions. It derives those limits including changing interactions and gives an unconditional scoring rule. No laboratory data were collected here.

## Why the first two lengths are protected

Start each pulse on $(|0\rangle+|1\rangle)/\sqrt2$. It controls two unitaries acting on a memory, leaves its own route unchanged and never returns. At each step the two unitaries may be different from those before. Suppose every unitary preserves a common sector decomposition and the initial memory is uniform within each sector. A Gibbs state with energy-preserving controls is an example. Ignore the final memory. The mixture over sectors can be taken at the very end. Work within one of dimension d.

Call the first two conditional choices A and B, meaning A on route 0 and B on route 1 at the **first** pulse. For the **last** pulse call the choices C and D. Choose orthonormal eigenvectors $u_i$ of $BA^\dagger$ with eigenvalues $s_i$, and $w_j$ of $C^\dagger D$ with eigenvalues $t_j$. The bases need not agree. Set $f(s)=(|0\rangle+s|1\rangle)/\sqrt2$.

Uniform preparation is equivalent to sampling $A^\dagger u_i$ with probability $1/d$. The first pulse emerges in $f(s_i)$ and leaves $u_i$ behind. At the last contact $w_j$ would give $f(t_j)$ and leave $Cw_j$. These final memory vectors are orthogonal. Discarding them adds the alternatives as a mixture.

* With two pulses the full output is a mixture of $f(s_i)\otimes f(t_j)$ with weights $|\langle w_j|u_i\rangle|^2/d$. For one pulse only the first construction is needed. Thus no measurement of one or two output pulses can distinguish the appropriate phase ensemble. This includes the [two-pulse exchange](oddlevels.md) if freely correlated phases are allowed.
* With a middle pulse having choices $M_0,M_1$, put $m_{ji}=\sum_b |b\rangle\langle w_j|M_b|u_i\rangle/\sqrt2$. The output is the sum of outer products of $f(s_i)\otimes m_{ji}\otimes f(t_j)$ divided by d. The vectors are unnormalized and their total weight is one by completeness. This proves full separability for three. The middle wave can have unequal route powers.
* With four pulses the two middle indices share a matrix element of a product. It need not factor. This explains why a shared memory can take effect while remaining unread. The endpoint argument still makes the outer pulses separable from the interior conditioned on the classical indices. The example below does not certify genuine four-party entanglement.

## How both bounds are attained

Use [68W](trainpurity.md) with a single uniform cell. Its gates in order are $H Z^a$ for route bit a, where H is the Hadamard transform and Z reverses the sign on the second component. With X the exchange of components, the product over three bits is
$$
 U_{abc}=H Z^c H Z^b H Z^a=X^c Z^b H Z^a.
$$
Flipping a and c multiplies this matrix by $(-1)^b$ because $X Z=-Z X$ and $HZ=XH$. Therefore the emitted state is fixed by each consecutive $XZX$. The sign from the middle route cancels the sign from both flips. For three pulses the state is $(I+XZX)/8$, equivalently the random-sign preparation above. The script checks the independent conventional construction using a linear cluster state with its two ends dephased and X and Z exchanged.

For a product of any four single-pulse states let $x_i,z_i$ denote the X and Z expectations. The two triple averages obey
$$
 |x_1 z_2 x_3|+|x_2 z_3 x_4|
 \le |z_2 x_3|+|x_2 z_3|
 \le \sqrt{z_2^2+x_2^2}\sqrt{x_3^2+z_3^2}\le1 .
$$
By convexity this holds for every mixture. It is the familiar [adjacent stabilizer witness](firstfour-protocol.md). Both signs being +1 on the repeated device violates it. For a uniformly random triple the positive score is $1/2$ plus a quarter of the sum of the two expectations. The 75% ceiling is sharp. A preset classical list of independent answers to incompatible measurements is outside the assumed model of trusted single-pulse states. This is not a Bell test.

**Removing the uniformity assumption matters.** Start the cell in $|+\rangle$ instead. The first pulse of route a now leaves $|a\rangle$ in the cell. Flipping the second bit multiplies the three-pulse product acting on that start by $(-1)^a$. Thus $Z_1X_2$ and $X_1Z_2X_3$ both have mean one. The same two-component inequality rules out full separability already on three pulses. The computed partial transpose has minimum eigenvalue $-1/4$. Interaction with a fresh meter after every pulse or access by the source to future analyzer settings would also change the comparison.

## Experimental design and checks

Use 380 independent four-pulse trains. Choose 1–3 or 2–4 fairly with the setting concealed during preparation, and count a positive measured product as one. Use the original four-launch blocks as denominator. No outer detection is selected. Score missed or ambiguous triples zero. Reject product mixtures at 327 or more positive blocks. Allow .01 total absolute score bias from basis errors, inappropriate signal modes, wrong signs or other calibrated instrument effects. Independently check the analyzer axes, the validity of the qubit description including multiphoton contamination, settings, timing and missed blocks. Up to .03 additional erasure probability on the ideal alternative leaves the mean at least .96. The cutoff .86 is .10 from each adverse mean, giving both Hoeffding risks below .000501. Only the four-pulse comparison is primary. Low efficiency impairs power. A null can reject the calibrated ideal circuit at this sensitivity. It says nothing general about thermal baths.

The simulation traces the memory directly. It checks the endpoint decomposition on 640 random sequences in dimensions 1, 2, 3 and 5, including basis changes, with discrepancy below $4\times10^{-15}$. It checks a separate cluster circuit through length seven. Offset angular grids reduce the product optimum deficit from .000952 to below .00000049. Seed 68025, algebra tolerance $10^{-9}$ and 30,000 independent simulated batches per case within five standard errors. The three-pulse impostor is retained as a control. The geometry of two perpendicular components explains the score limit. The state space and the readout rule remain inputs.
