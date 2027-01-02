# 92I · Where the sign information lives

[Index](README.md) · [Prior work and test design](singleblock-protocol.md) · [Program](singleblock.py) · [Data](singleblock-data.csv) · [Memory](singleblock-memory.csv) · [Power](singleblock-power.csv) · [Replay](README.md#replay)

**Can the pulse answer the phase question by itself?** Split one photon equally between two paths. Before the experiment, toss a coin and reverse the sign on one path on heads. Give the receiver the coin result. After the pulse leaves, choose a fresh fair bit and use it to decide whether to reverse that path again. The receiver undoes the first reversal and recombines the paths. It learns the new bit perfectly. Someone given only the pulse sees the same mixture for either bit and has to guess.

The two rates from [92H](faintmonitor.md) do force a large response to phase in the part with exactly one photon, **counting the receiver's prior memory together with the pulse**. One classical bit is enough to defeat the inference about the pulse alone. Entanglement is another way to do it. If we erase the correlation as well, the advantage vanishes.

![Single-photon sign discrimination can depend completely on a classical or quantum memory. Missing trials weaken the lower bound.](singleblock.png)

## What the two rates certify

Keep [the apparatus and calibration of 92H](faintmonitor.md), including coverage of the entire traveling reference. Require the fresh bit to act by the identity or by a calibrated relative half turn $Z=(-1)^{N_{\rm signal}}$. It cannot address the memory. Use a private common phase with $|\gamma_j|=|\mathbb E e^{ij\theta}|\le e$ for $1\le j<K$. The monitor has click effect at least $\sum_n c_n\Pi_n$, with $c_n=1-(1-\eta)^n$ and $\Pi_n$ projecting onto $n$ photons in the incident system. Choose monitor or sign decision independently after preparation.

Let $\rho$ include the incident pulse and any prior information available to the reader. Before the common rotation, isolate the **unnormalized** block $\sigma=\Pi_1\rho\Pi_1$, of trace $s$. In reference and signal order, including all internal modes and reader memory, write
$$
 \sigma=\begin{pmatrix} A&B\\ B^\dagger&F\end{pmatrix},\qquad
 D_1=\tfrac12\|\sigma-Z\sigma Z^\dagger\|_1=2\|B\|_1\le s .
$$
The difference has off-diagonal blocks $2B,2B^\dagger$ and zero diagonal, so its nonzero eigenvalues are paired signed singular values of $2B$. The best decision on this block has error $(s-D_1)/2$ including its occurrence probability. Equivalently $D_1/s$ is twice the optimal conditional success probability minus one when $s>0$. We never select trials by occupation.

Use a lower limit $P$ on sign accuracy and an upper limit $C$ on monitor clicks. Obtain $s_L$ from [92H](faintmonitor.md). Inconsistent limits such as $C<\eta s_L$ require investigation. Otherwise set
$$
 T_U=e^2(1-s_L)+\frac{C-\eta s_L}{c_{K+1}} .
$$
Then
$$
 \boxed{\displaystyle D_1\ge\max\{0,s_L-2(\sqrt{1-P}+\sqrt{T_U})^2\}.}
$$
Here $T_U$ bounds a probability weight, unrelated to sweep duration.

## Proof by counting errors

Represent the common phase average by appending $f_n(\theta)=e^{in\theta}$ in the space of square-integrable functions of the random angle to each number component. Tracing out this auxiliary space gives the physical average. Project it mathematically onto $f_1$ and its orthogonal complement. The reader acts trivially on this space. Its total error probability is the sum over the two projections. The first projection retains the whole one-photon vector. All other sectors in it have combined squared norm
$$
 T=\sum_{n\ne1}p_n|\gamma_{n-1}|^2
 \le e^2(1-s)+\frac{C-\eta s}{c_{K+1}}\le T_U ,
$$
where $p_n=\operatorname{tr}(\rho\Pi_n)$. For $0\le n\le K$, $n\ne1$, the absolute difference from one lies between one and $K-1$. For $n\ge K+1$, the monitor charges at least $c_{K+1}$ after accounting for singles.

Purify the input for this calculation only. Leave the purification out of the reader's hands. In the first projection, stack the two possible input vectors after their respective encodings and the square roots of the actual wrong-answer effects, each weighted by $1/\sqrt2$. The squared norm is the projected error, at most $1-P$. The part of the stack coming from all occupations except one has norm at most $\sqrt T$, since the effects are contractions. Subtracting it leaves the stack for the isolated single sector. By the triangle inequality its norm is at most $\sqrt{1-P}+\sqrt{T_U}$. Its squared norm is at least the optimal error $(s-D_1)/2$ on that sector. Rearranging proves the claim for arbitrary mixed states and arbitrary readout.

**A shortcut that fails.** Subtracting just the probability $1-s$ from the observed advantage would treat different numbers as incoherent. For sixteen equally spaced common turns, superpose one reference photon with amplitude $\sqrt{.99}$ and sixteen reference photons plus one signal photon with amplitude $\sqrt{.01}$. The total numbers differ by sixteen. The common turn never changes the relative phase. The sign advantage is $2\sqrt{.0099}\simeq .199$ even though $D_1=0$ and the other sector has weight only .01.

**Why extra counts alone do not remove the tag.** Apply the first coin reversal to any candidate preparation and send the tag to the reader. It commutes with the common rotation, the relative sign and the nominal number monitor. The reader can undo it before its usual decision, preserving the scores. Averaging out the tag makes the optical one-photon block diagonal between paths. With an independent receiver initially in a product state, the trace norm instead factors and $D_1$ applies to the traveling pulse itself. This still need not identify its waveform.

## Checks and instrument interpretation

Run **python3 -B LocalExchange/singleblock.py**, seed 92009, in the [pinned environment](README.md#replay). The [360 matrix checks](singleblock-data.csv) directly average phase rotations for states of ranks one, two and four with occupations up to 1001. They compare trace distance and singular values and check both bounds to $10^{-8}$. [404 memory examples](singleblock-memory.csv) include untagged states, coin tags, entangled flags and dephasing. The first development run interchanged the angles and weights in the averaging loop, giving trace about 47.12. Correcting their order and asserting unit trace removed the error. No results from that run are used.

Under [the registered design](singleblock-protocol.md), a monitor logs hits on one arm of the random switch. On the other the apparatus guesses the new sign on every launch, with fair assignments for ambiguous optical outcomes. A missing log counts as a hit or a wrong guess respectively. For $\eta=.10,K=16,e=.02$ the simulated rates $P=.981788,C=.099599$ give $s_L=.89132$ and **$D_1\ge .76908$** at nominal precision. At two million independent launches per arm use the two one-sided .0025 binomial tails and adverse .001 allowances on each rate. Reject $D_1\le .65$ only above .65 after those adjustments. This single simultaneous region also covers the occupancy bound under the same calibration assumptions. Allocate risk for separate calibration estimates or additional primary comparisons before using data.

In [10,000 simulated repetitions per condition](singleblock-power.csv), intact logs gave a mean lower limit .71778 and all repetitions cleared .65. At .20% missing, 79.03% cleared it (Monte Carlo standard error .41 percentage points). At .25% missing just .54% did. These are forecasts under the stated source and loss model. A leaked bit or phase, a blind mode or an uncalibrated sign operation can invalidate the inference.

**Decision.** A pulse and a memory can store the phase relation jointly. A local phase origin, a particular pulse shape, a discrete conversion of action into a durable mark and any departure from standard quantum theory remain unestablished.
