# 36B · One faithful source and the limits of local replacement

[Read first](device.md) · [Earlier theorems and protocol](device-protocol.md) · [Comparisons and failure cases](device-check.md)

## What is assumed about a device?

The [36A state argument](rays-proof.md) is applied to every supplied optical preparation and to joint outputs including references, with classical probabilities for every branch. Include no response and failed preparation in the stated normalization. An instrument assigns to an input $\rho$ a finite or countable family of subnormalized output operators $G_b(\rho)$. Each trace is the chance of that branch. Represent a lost pulse by an explicit flag or an agreed empty output. Assume neither linearity of $G_b$ nor any formula for changing the state.

Use an ideal purified reference pair in a calibrated count basis
$$
 |\Omega\rangle=\sum_{i\ge0}\sqrt{p_i}|i\rangle_A |i\rangle_R,\qquad
 D=\mathrm{diag}(\sqrt{p_i}),\qquad p_i>0,\quad\sum p_i=1.
$$
The indices may enumerate a finite-mode occupation basis. The existence and full characterization of this source are extra physical inputs. The [36A circuits](rays-proof.md#step-2--an-optical-test-for-a-polynomial) justify tests proportional to **finite** projectors. They do not automatically supply an infinite source.

* With the device first, record the joint output $W_b\ge0$ on the local output and the untouched reference. Require $\sum_b\mathrm{Tr}_{\rm out} W_b=D^2$. This checks all unconditioned reference probabilities. By itself it says little about dynamics.
* With the reference test first, a successful finite positive effect $F$ prepares the independently calibrated local state $D F^T D/\mathrm{Tr}(D F^T D)$. Its unconditioned success chance is the denominator. This is the ordinary joint steering formula, obtainable for optical probes by inserting a later local test in the bypass experiment. Using it as an actual preparation for an unknown device assumes the conditional input is interchangeable with any other preparation of that state. It excludes memory of the source or the record used to select it.
* Require the **same joint probabilities in both orders**, on every branch and against a separating family of local output tests. This includes every finite $F$ up to a known positive scale. For a positive matrix on a finite number block, randomize among its eigenvector tests and pool successes with the known efficiencies to implement such a scaled event. The substitution condition must apply to the pooled event too. It is stronger than matching only the unconditional reference histogram.

These are restrictive operational conditions. See [Wilson and Ormrod Theorem 2](device-protocol.md) for prior characterization by local applicability on the full theory and the cited critiques of shorter arguments.

## Reconstruction

For any density matrix $\rho$ supported on a finite count block, choose $F=t(D^{-1}\rho D^{-1})^T$, restricting the inverse to that block. A small $t>0$ suffices to realize the effect up to the measured scale. The prepared input is $\rho$ with probability $t$. Equating the two orders gives
$$
 tG_b(\rho)=\mathrm{Tr}_R[(I\otimes F)W_b].
$$
Writing $W_b^{ij}=(I\otimes\langle i|)W_b(I\otimes|j\rangle)$ therefore forces
$$
 G_b(\rho)=\sum_{ij}\rho_{ij}\frac{W_b^{ij}}{\sqrt{p_i p_j}}. \tag{1}
$$
The scale cancels. The right side is linear even on mixtures. It would be circular to assume this expression for a device before comparing the two orders.

On a finite block let $W_b=\sum_a |w_{ba}\rangle\langle w_{ba}|$ with norms absorbed in the vectors. Set $K_{ba}|i\rangle=(I\otimes\langle i|)w_{ba}/\sqrt{p_i}$. Then (1) equals $\sum_a K_{ba}\rho K_{ba}^\dagger$. This is completely positive, meaning that applying the formula to one part of any enlarged positive operator also preserves positivity. The marginal condition gives $\sum_{ba}K_{ba}^\dagger K_{ba}=I$ on every finite block. The column sending $x$ to $(K_{ba}x)_{ba}$ preserves norm on finite sequences and extends to an isometry on the whole input space. This gives a unique trace-norm continuous instrument extension. No inverse of an infinite unbounded diagonal was applied to an arbitrary state.

**Which claims require more?** Agreement of the actual device with that extension on every input follows if its output law is continuous under normalized finite-count truncation, or if the appropriate interchange and replacement tests are available for every input. The first assumption needs only convergence of the measured probabilities against separating output tests. Without a regularity or reachability premise, a rule can agree on every finite block and change elsewhere. A full-rank probe known perfectly determines any channel already assumed continuous. That familiar tomographic statement does not establish continuity of unknown physics. The formula gives a completely positive extension on a spectator as mathematics. Identifying the device's actual behavior on other joint inputs needs the same local interchange and substitution for those inputs. With that assumption, conditioning by finite reference tests fixes the matrix blocks of the joint output to the extension by (1) or its trace-class limit. A device programmed to recognize a source can defeat this inference.

## Exact reach and failure at finite precision

For a desired pure input $v$ the optimal unconstrained remote success satisfies
$$
 t_{\max}(v)=\left(\sum_n|v_n|^2/p_n\right)^{-1}
$$
with reciprocal infinity taken as zero. Indeed $t|v\rangle\langle v|\le D^2$ because failures are positive. Test this inequality on finite projections of $D^{-2}v$ to get the bound. When the sum is finite a projection onto the normalized conjugate of $D^{-1}v$ attains it in ideal theory. Additional apparatus inefficiencies can only reduce it. This is the familiar range condition for steering.

Even allowing **any finite set** of reference sources cannot ensure exact preparation of all finite-mean inputs with positive probability. In one oscillator add their marginal diagonal probabilities to give $q_n$. Choose strictly increasing $n_k$ with $n_k q_{n_k}<2^{-2k}$, possible by summability and divergence of the harmonic series. Put squared amplitudes $2^{-k}/n_k$ there for $k\ge1$ and the remainder at vacuum. The mean is one. For each reference the diagonal inequality gives $t\le 2^k n_k q_{n_k}<2^{-k}$ for every $k$. Hence success has zero probability. This excludes exact preparation by selecting a reference outcome alone. It allows approximation or changing the local apparatus.

For a finite guarantee compare two **already valid** instruments including their branch flags. Write $\delta$ for the trace distance (half trace norm) of the two full joint outputs on $\Omega$. For any input of mean occupation at most $E$, even entangled with a spectator, the output distance is bounded by
$$
 \min\!\left\{1,\ 2\sqrt{E/(M+1)}+\delta/\min_{0\le n\le M}p_n\right\}. \tag{2}
$$
To see this, purify and normalize after cutting the signal at $M$. The discarded probability is at most $E/(M+1)$, so the distance to the normalized truncation is at most its square root. Contractivity for each channel contributes twice that distance. If the right side is already one there is nothing to show. Write the normalized truncated input as $\sum_{n\le M}|n\rangle|v_n\rangle$. On the reference filter by $L|n\rangle=\sqrt{p_{\min}/p_n}|v_n\rangle$ for $n\le M$, zero otherwise. This contraction has squared Hilbert–Schmidt norm at most $\sum\|v_n\|^2=1$. Its successful branch creates the desired input with probability $p_{\min}$. Applying the same filter after either channel gives the bound by trace-norm contraction. Letting $\delta$ go to zero with $M$ first fixed and then large gives continuity, with potentially poor precision. Bounding $\delta$ is itself a joint tomography problem.

There can be no constant $C$ multiplying $\delta$ alone uniformly on mean-one inputs for any normalizable diagonal faithful source. Flip only the sign of level $n\ge2$. The probe distance from the identity is $2\sqrt{p_n(1-p_n)}$. On $\sqrt{1-1/n}|0\rangle+|n\rangle/\sqrt n$ it is $2\sqrt{(1-1/n)/n}$. Their ratio is unbounded along a subsequence with $np_n\to0$. A missing level can make the probe distance exactly zero. This is consistent with [earlier weighted bounds](device-protocol.md) requiring additional spectral summability. For the oscillator, inverse weights proportional to $1/(n+1)$ cannot be normalized. The [computed examples](device-flip.csv) are ordinary unitary channels.
