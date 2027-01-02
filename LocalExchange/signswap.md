# 73M · Two waves can measure recoverable phase

[Index](README.md) · [Prior work and test design](signswap-protocol.md) · [Program](signswap.py) · [Data](signswap-data.csv) · [Modes](signswap-checks.csv) · [Controls](signswap-controls.csv) · [Shared sign](signswap-shared.csv) · [Power](signswap-power.csv) · [Trials](signswap-trials.csv) · [Replay](README.md#replay)

**Send the same port two independent signals. Give each a randomly chosen plus or minus sign between its empty and excited parts.** Bring the two outgoing waves together at a balanced mixer. Take the photon number in the sum output minus the number in the difference output. Reverse the sign of this reading if the two chosen signs were different. Average over all pairs, including trials with no light. This version works when each wave contains at most one photon, possibly in many different modes.

Suppose this signed average is .224 and a fully excited input reaches the port 70% of the time. Under the conditions below, the best possible return of an entangled pair from the port is
$$
 (1+.70+2\sqrt{2\times .224})/4= .759664\ldots .
$$
We can predict **how much** phase information is available without having identified **which waveform** carries it. We still need to learn that waveform to build the decoder.

![The number of occupied modes is unrestricted in the theory. The plot at right shows an important failure when two launches share an unknown sign change.](signswap.png)

A shared error can make this experiment lie. If the same unknown fair sign change affects both signals in each pair, they agree with one another as before. A single signal compared with a stable external reference has lost its phase. In the example its best possible return falls to **42.5%**.

## A port with a large occupied space

Use a channel $\mathcal N$ from one qubit to a port with a distinguished pure empty state $|e\rangle$ and any orthogonal occupied space. Require $\mathcal N(|0\rangle\langle0|)=P=|e\rangle\langle e|$. Put $Q=I-P$. On input one write
$$
 \rho=\mathcal N(|1\rangle\langle1|),\quad
 q=\operatorname{Tr}Q\rho,\qquad
 \mathcal N(|1\rangle\langle0|)=|v\rangle\langle e|,\quad c=\|v\|.
$$
The last form follows by purifying the channel as an isometry. Input zero gives $|e\rangle|h\rangle$ because its port output is pure. Project the output of input one onto h in the other systems to obtain v. Orthogonality gives $v\perp e$. Also $\rho\ge|v\rangle\langle v|$, so $c^2\le q$.

Assume first that $Q\rho P=0$. This holds when input one occupies exactly one of two physical ports and the other port is traced out, including arbitrary additional tags or internal waveforms. It also allows losses into other recorded or unrecorded sectors orthogonal to a local excitation. Let $F_*$ denote the best deterministic Bell return using only this port and no assistance from its environment.

### One exchange observable

Prepare $(|0\rangle+s|1\rangle)/\sqrt2$ with a fair random sign $s=\pm1$, yielding port state $\rho_s$. Repeat independently with sign t. Measure the exchange operator on the two complete ports, with outcome $W=\pm1$. Since $\mathbb E[W|s,t]=\operatorname{Tr}(\rho_s\rho_t)$,
$$
 S=\mathbb E[stW]=\tfrac14\operatorname{Tr}(\rho_+-\rho_-)^2
 =\tfrac14\operatorname{Tr}(|v\rangle\langle e|+|e\rangle\langle v|)^2
 = c^2/2 .
$$
Thus
$$
 \boxed{F_*=(1+q+2\sqrt{2S})/4.}
$$
These two statistics replace the nine reference correlations of [73L](manyexits.md) given different inputs and stronger assumptions. The identity is unchanged by a change of basis within the occupied space. Uniform loss with transmission $\eta$ on the single-photon space sends $q,S$ to $\eta q,\eta S$ and predicts recovery **after** that loss.

### Proof of optimality

For any decoder $\mathcal D$ with a qubit output the usual Bell expression is
$$
 F=\tfrac14+\tfrac18\sum_{j=X,Y,Z}\operatorname{Tr}\big[j\,\mathcal D\mathcal N(j)\big]
 \le\tfrac14+\tfrac18\sum_{j=X,Y,Z}\|\mathcal N(j)\|_1 .
$$
This is the [standard trace-norm bound](signswap-protocol.md) with Bell normalization. The X and Y images each have eigenvalues $\pm c$ and zeros. The Z image $P-\rho$ has trace norm $2q$ under the block condition.

For $c>0$, coherently send e to code 0 and $v/c$ to code 1 in one Kraus operator. Send every remaining orthogonal direction to 1 in its own Kraus operator. These operators preserve trace in sum. This decoder preserves the coherent term c, returns the excited label with probability q on input one, and attains the bound. At $c=0$ simply distinguish empty from occupied. Its success does not presume any resolution among the occupied states.

### If input one itself has a phase relative to vacuum

Let $w=Q\rho|e\rangle$. The same decoder attains the boxed expression as a lower bound. Removing the off-diagonal block changes the trace norm of the Z term by at most $2\|w\|$. The actual optimum can therefore be higher by at most $\|w\|/4$. If the reflection $R=P-Q$ is available, another pair comparison on input one measures
$$
 \|w\|^2=\tfrac14\big(\operatorname{Tr}\rho^2-\operatorname{Tr}\rho R\rho R\big).
$$
The correction can be necessary. Measure the input label. Output e for zero and $\sqrt{1-q}|e\rangle+\sqrt q|1\rangle$ for one. All original input coherence is lost. Yet optimal discrimination of these two prepared states followed by preparation of the guessed label gives $F_*=(1+\sqrt q)/4$. At $q=.25$ this is .375 instead of .3125. The [program](signswap.py) checks the positive-eigenvector measurement and matching upper bound. This example cannot be an exclusive two-port occupation with the other port providing an orthogonal flag.

## Optical reading and limitations

* Balanced mixing followed by parity of the total number in the difference arm measures exchange on the full bosonic ports. A swap leaves the sum modes fixed and negates every difference mode. This is [established optics](signswap-protocol.md). It needs matched modes, not identification of the vector v.
* With at most one photon per input port, the signed **mean number difference** also suffices. For each internal mode k the difference operator contributes $a_k^\dagger b_k+b_k^\dagger a_k$. Independence factors the means. The signed average field on one arm is $v_k/2$ in the vacuum and one-photon sector, so the signed difference sums to $\sum_k |v_k|^2/2$. With multiphoton sectors the first moment need not measure c. Classical coherent fields also interfere with this intensity law. The recovery interpretation uses the stipulated quantum channel.
* Relative preparation phases and mode matching must be calibrated. Absolute phase cancels from the comparison. A phase common to the two copies can conceal a mismatch with a third reference. [Shared sign control](signswap-shared.csv) averages the two signs jointly and independently. In both cases the one-use channel loses its off-diagonal term. With the common sign the pairs still give $S=.224$ instead of zero. Vary separation and pair unrelated sources to check for correlations. The pair result by itself does not establish independence.
* If only separate populations are accessible, the two cases with $v=0$ and $c=\sqrt q$ can agree exactly on q. If a stable reference or coherent decoder cannot be implemented, optimal return remains a mathematical property. No phase measurement is inferred from a counter click alone.

## Design, precision and tests

Use the exchange **parity** statistic for the following finite-sample limits. Its signed result is in $[-1,1]$. The optical number difference can range from −2 to 2, so using it would require increasing the sampling radius. Calibrate empty-state purity, the block condition, pulse overlaps, the difference arm including two-photon counts, losses, phase alignment, initial independence and the readout. Retain all trials with preassigned signs for missed reads under the bias budget. For the direct comparison use a single known occupied mode and matched decoder on held-out reference pairs. A low return with an arbitrary decoder cannot refute optimality.

Let N be the sample size in each of three arms. With $t=\sqrt{\log(6/.001)/(2N)}$, take radii $t+.002$ for q, $2t+.004$ for S, and $t+.003$ for the observed Bell return. Hoeffding and a union bound give simultaneous coverage .999 for the fixed design. Propagate both endpoints through the boxed formula, clipping to physical limits. Reject the combined assumptions if predicted and observed intervals do not overlap. The full comparison requires $4N$ channel uses since each exchange consumes two.

For 100,000 [simulated trials per arm](signswap-trials.csv) the stable case gives $S=.22534$, predicting .74565 to .77557 and observing .75972. The shared sign gives $S=.22648$ and return .42630. Its intervals are disjoint. The orthogonal-tag control has much wider inferred uncertainty because of the square root at zero. [Sufficient power](signswap-power.csv) applies the radii twice to bound interval movement under the shared-sign fault. At 5,000 per arm it guarantees at least .999 power under the assumed biases. The other variants and sizes are diagnostics. A family of formal comparisons needs a split error budget.

[84 design cases](signswap-data.csv), [144 two-port checks](signswap-checks.csv) and [nine controls](signswap-controls.csv) compare explicit propagation including bunching, parity, intensity, direct state overlaps, a Kraus decoder and the trace-norm upper bound. The optical basis includes zero, one and two total photons, through four modes per input. Residual errors below $6\times10^{-16}$ are separate from sampling. Seed 73013.

**Decision.** A signed comparison and a population fix optimal recovery under the stated empty-state and block assumptions. This permits arbitrary internal mode count. It moves the hardest premise to independence of the two launches and a common phase convention. Conventional optics and quantum decoding already give these effects. Next ask how much of the route can be recorded outside both ports.
