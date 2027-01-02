# 89N · Run the converter backwards

[Index](README.md) · [Prior work and test design](joinpair-protocol.md) · [Program](joinpair.py) · [Data](joinpair-data.csv) · [Angles](joinpair-angles.csv) · [Controls](joinpair-controls.csv) · [Trials](joinpair-trials.csv) · [Budget](joinpair-budget.csv) · [Replay](README.md#replay)

Two signals enter a crystal. A single signal at their combined frequency emerges. If this happens almost every time, must each incoming signal have carried a predictable amount of energy?

**The conversion rate alone cannot tell us.** A converter can use an unobserved supply, store a record of which pair arrived or reject just the rarest and most energetic inputs. Here is a stronger test. Whenever a specified output is detected, prepare a fresh copy of that output and run the entire converter backwards. Measure the two energies that come back. Count failed forward attempts too.

With 99% forward success and a combined rate of one reverse energy flag per thousand original attempts, the fraction of incoming pairs that could have raised the same flag is at most **1.732%** in the ideal comparison. This leaves room for more than just the 1% of failed attempts. Coherent amplitudes can add. The bound is attainable.

![A phase-randomized input loses conversion efficiency. Reverse energy flags bound otherwise hidden errors.](joinpair.png)

## Why the phases matter

Give each of two distinguishable sources nine equally spaced tones, each tone equally probable. There are 81 pairs but only 17 different sums. One **complete physical state** per accepted sum has room for at most 17 of the 81 mutually orthogonal directions. For independently randomized phases, a lossless reversible device with those outputs succeeds on at most $17/81$ of attempts. Preparing the same amplitudes with matched phases can give success one.

In general, a diagonal mixture uniform on $d^2$ orthogonal input pairs gives $p\le(2d-1)/d^2$. This follows by summing squared projections onto the $2d-1$ orthogonal accepted states after a unitary, the [known brightness bound](joinpair-protocol.md). Independent dephasing in both labels achieves the diagonal reduction. Additional internal mixtures per pair only decrease the maximum eigenvalue. With coherent uniform product states, the normalized equal superposition of pairs at each sum is a single direction. A resonant coupling exchanging just that direction with the designated summed-frequency mode attains both limits. The outgoing superposition carries a triangular frequency distribution.

This example uses linear evolution on the space of **pairs and converted states**. A nonlinear optical medium need not act linearly on classical field amplitudes. A broadband detector reporting a single click can cover many orthogonal physical outputs. At $d=5$, retaining one distinct memory state per pair raises the dephased success from at most $9/25$ to one. Counting display lights cannot certify the dimension.

## A forward test and its inverse

Take an input density operator $\rho$ on the pair subspace, including preparations of all auxiliary systems. Model the whole evolution by a unitary $U$ preserving the summed frequency label $s$. Accept one orthonormal output state $|o_s\rangle$ for each sum. All other outputs are failures. Define the inverse states and the projector for success at the input by

$$
|\phi_s\rangle=U^\dagger|o_s\rangle,\qquad
P=\sum_s|\phi_s\rangle\langle\phi_s|,\qquad
p_s=\langle\phi_s|\rho|\phi_s\rangle,\qquad p=\sum_s p_s.
$$

Choose in advance an input score $0\le Q\le I$ preserving the total label. It can be a flag for $|X+Y-g_s|\ge B$ or the bounded score $\min(1,(X+Y-g_s)^2/B^2)$ for independent energy measurements $X,Y$, a chosen energy target $g_s$ and scale $B>0$ in joules. The target can be independently calibrated. Assign zero on a resolved direction outside the pair subspace. A missing instrument reading must still be budgeted. Define

$$
x=\operatorname{Tr}(\rho Q),\qquad
b=\sum_s p_s\langle\phi_s|Q|\phi_s\rangle .
$$

The first quantity is what a separate undisturbed input ensemble would report if read there. There is no measurement of the incident energies on the successful coherent path. The second is the mean reverse score **per original launch**, with zero contributed by a forward failure. Use the frequencies of actual successes to weight the inverse experiments. Since $Q$ does not connect distinct sums, $b=\operatorname{Tr}(\rho P Q P)$ even for coherent inputs. This identity is the reason for requiring a single complete accepted direction per sum and a true inverse including auxiliary states.

For $p>0$ put $y=b/p$. Then

$$
x\le
\begin{cases}
(\sqrt{p y}+\sqrt{(1-p)(1-y)})^2,&p>y,\\
1,&p\le y .
\end{cases}
$$

For $p=0$ use one. In particular $y=0$ gives $x\le1-p$. Under exact energy conservation with a sharp accepted energy $g_s$ and no change of energy in any auxiliary system, the inverse pair component has zero mismatch. The measured reverse test can replace that assumption. A weighted average across reverse outputs chosen arbitrarily cannot.

**Proof.** Purify $\rho$ to a unit vector $\psi$ and put $\varphi=P\psi/\sqrt p$, with operators extended by the identity. These states have overlap $\sqrt p$ and scores $x,y$. Split their inner product using $Q$ and $I-Q$. Cauchy–Schwarz gives

$$
\sqrt p\le\sqrt{xy}+\sqrt{(1-x)(1-y)} .
$$

This is the familiar [fidelity inequality](joinpair-protocol.md) for a binary score. The two angles $\arcsin\sqrt x,\arcsin\sqrt y$ differ by at most $\arccos\sqrt p$. Taking the largest allowed first angle proves the bound. For $p>y$ choose real vectors at the two upper-limit angles in a plane, with $Q$ projection onto the second coordinate and $P$ onto $\varphi$. For $p\le y<1$ one can give $Q$ eigenvalues 1 and $(y-p)/(1-p)$ on $\psi$ and its orthogonal direction and choose a rank-one $P$ of overlap $\sqrt p$. This attains $x=1$. The case $p=y=1$ is immediate. Sharpness is for an unrestricted bounded score. Extra apparatus constraints can strengthen it.

## How the bound reaches the two sources

Let $i,j=1,\ldots,d$, $s=i+j$. Assume the two input states form a product with independent uniform labels. Energy readings respect their local tone labels and the joint score uses independent local measurements before summation. Let $e_i,f_j$ be the corresponding conditional means, $V$ the sum of mean within-label variances, and $m_s$ the average of $e_i+f_j$ over pairs at sum $s$. Use the actual triangular sum weights. Define

$$
R=\min_{a,b_0,c}\frac1d\sum_i\big((e_i-a-ci)^2+(f_i-b_0-ci)^2\big),
\qquad G=\mathbb E(m_s-g_s)^2 .
$$

In this paragraph only, suppose $|X+Y-g_s|\le B$ is independently warranted and use the squared score. For $M$ the [89K](resplit.md) squared difference between two independent placements at the same sum, conditional variance gives exactly

$$
B^2 x=V+\tfrac12 M+G,\qquad
V+\tfrac23R+G\le B^2 x\le V+R+G .
$$

The first step averages the two independent variances at fixed settings. The second subtracts and adds $m_s$. The third uses the established common-slope bound. Thus one upper limit simultaneously constrains within-setting scatter, curvature and unequal slopes, and the fit to the output energies. Perfect forward conversion and zero reverse error force $e_i=a+ci$, $f_j=b_0+cj$, $g_s=a+b_0+cs$ with no within-setting spread. This exact implication also follows without a cutoff using a nonnegative bounded score vanishing only on equality.

**Offsets remain free.** Adding 0.35 and 0.12 at the sources and 0.47 at the output passes perfectly. If both sources and the output are the same calibrated family at overlapping harmonic labels, equality at $1+1=2$ does force a common intercept to vanish. That extra identification needs evidence. It does not determine the common slope. [26M](../Fields/energy-proof.md) explains why equality of summed energy **laws** alone permits continuous gamma distributions at every tone. The sharper result here uses a specific output direction and a reverse test against a fixed target per sum.

## Ways to break the inference

* A coherent coupling can convert every launch while a hidden energy level is occupied 20% of the time. Its inverse reports 20% mismatch. In the model the unitary does not commute with measured energy. It would require a supply or a different assignment of the measured energies.
* Allow one launch in a million to carry a hidden extra 10,000 energy units. Couple only the ordinary component. The exact success probability is 0.999999, the reverse score zero, the capped score $10^{-6}$ and the raw mean square **100**. The energy cutoff would have been false.
* Two sources taking values 0 and 1 with equal probabilities can be perfectly anticorrelated and sum to one every time. Local variances stay positive while the sum has none. Independence is needed for $V$. The overlap statement itself does not use it.
* A blank output when the coupling is off gives no information. A partially rotated mode can lower $p$ even if all prices agree. A forward result cannot be treated as proof of its converse.

## Reproduction and instrument

Run **python3 -B LocalExchange/joinpair.py** in the [pinned environment](README.md#replay), seed 89014. The generator couples one normalized pair combination at each total to its outgoing mode. The two branches of the first input differ by an optional energy tag, with relative amplitudes set independently of the incident state. The experiment evolves by matrix exponentiation and separately exponentiates the reversed generator. In the matched case the angle is $\pi/2$. Four sizes including held-out seven check the measured sums, dephasing and a direct fit to both lists. A thousand additional complex unitary and mixed-state trials and 205 planar saturation cases pass $10^{-10}$ checks. The known exact unit-overlap endpoint in the planar test is set to one within $10^{-13}$ to avoid a numerical square-root singularity. The matrix table retains the resulting rounding effects for other examples.

A proposed apparatus needs two independently calibrated phase-coherent sources, a resolved converter, energy readings in a fixed external unit, independent controls on every missed output, and an actual adjoint circuit. Register the complete state associated with each accepted frequency. A common time bin or a spectral filter alone is insufficient. Calibrate the reverse score by known injected energy errors, monitor unused modes and drive work, reverse phases as well as propagation, and bound any difference between the prepared and required output state. For a direct comparison of input and reverse readings use different launches. Ordinary quantum mechanics predicts $X=\hbar\omega_i,Y=\hbar\omega_j$ for ideal single excitations. A classical fixed common action also gives zero error in this arithmetic. No conversion efficiency or count law follows from that arithmetic.

One prospective seven-tone test uses a binary flag. Predeclare the hypothesis $x\ge0.03$. On each launch record success and success times the reverse flag. Count unresolved forward trials against success and unresolved reverse flags conservatively. Require separate bounded systematic errors at most 0.0005 per mean including state preparation, timing, missing data and meter errors. At 973,784 independent launch groups, simultaneous Hoeffding noise allowances are 0.0015 each at 95% coverage. Use $p_L=\max(0,\hat p-0.002)$ and $b_U=\min(1,\hat b+0.002)$ in the increasing-error direction of the bound, clipping $y$ to one. Reject only if the resulting upper bound is below 0.03. At the target rates $0.99,0.001$ it is 0.026946 rounded up. Lower sample counts are diagnostics. These are simulated design values. Published [heralded optical conversion](joinpair-protocol.md) does not establish the required performance.

**Decision.** This is a conditional test of an energy assignment under given coherent dynamics, a squared readout and controlled inverse. The comparison is more demanding than measuring the input score directly when that is feasible. Its use is to connect the particular converted mode to the incident distribution. It gives no production mechanism for one excitation, no fundamental action scale and no departure from quantum mechanics.
