# 38P · Why no finite blank branch survives

[Reader](stopping.md) · [Screen](stopping-protocol.md) · [Exchange example](stopping-atoms.md) · [Finite test](stopping-test.md)

## A precise claim

The input is a coherent displacement along a fixed normalized pulse mode $u$, with real amplitude $m/2$ in that mode and all other preparations fixed. In the conventions of [38K](meter-proof.md) its displacement label is $q=mu/2$. The same physical protocol is used for every $m$, including independent randomness, measurements, feedforward and a possible failure to terminate. The protocol is not given the displacement setting. Let $b(m)$ count a designated blank outcome per launch, without any conditioning on termination. A physical outcome, possibly a union of records, has a fixed effect $0\le E\le I$ on the input mode after other initial systems are accounted for.

**Finite branch assumption.** After displacing the input back to vacuum, each finite segment of the readout at a fixed history must reduce to an $m$-independent evolution and a bounded drive $mB(t)$ with
$$
w=\int(\sup\sigma(B(t))-\inf\sigma(B(t)))\,dt<\infty.
$$
The independent evolution may itself involve unbounded generators provided it has a unitary interaction picture and the transformed drive is strongly measurable with integrable norm after scalar subtraction. Probe operations and readouts have fixed Kraus operators at each history in this frame. Different branches may use different drives and different apparatus. Intermediate results are recorded classically. For coherent alternatives that can interfere again, charge the whole coherent operation, including relative phases, before splitting the records. An outcome qualifies as finite when it is completed after finitely many such segments and finite total width. A waiting interval with no registered event can be a segment if it has the indicated realization.

**Theorem.** If $b(m)\le C e^{-c m^2}$ on the real line for finite $C$ and $c>0$, the probability of every finite blank completion is zero for every $m$. If $b(m)$ equals a nonzero Gaussian on any open real interval, then the same conclusion holds and that blank outcome cannot consist solely of finite records.

The exact ideal vacuum effect has $b(m)=e^{-m^2/4}$. An inefficient ideal counter with constant efficiency $\eta>0$ and independent probability $p_d<1$ of a dark event gives $(1-p_d)e^{-\eta m^2/4}$. The [calibrated translation](level-proof.md) gives $e^{-m^2/4}/\sqrt2$. The theorem applies to each target within the branch assumptions. A positive background of *false blanks* at arbitrarily high amplitude changes the premise.

## 1. Analyticity of the observed scan

The action of the full apparatus can be quite complicated. Only a bounded effect on one input mode is needed. In the number basis,
$$
b(m)=e^{-m^2/4}\sum_{j,k\ge0}
E_{jk}\frac{(m/2)^{j+k}}{\sqrt{j!\,k!}} .
$$
Since $|E_{jk}|\le1$, the series extends to an entire function of one complex variable by absolute local uniform convergence. Equality with a Gaussian on an open real interval implies equality everywhere. This argument uses a line of coherent preparations. It does not reconstruct all matrix elements from that line. It does not apply to arbitrary input-dependent mixtures of protocols or infer exact agreement from finitely many measurements.

## 2. Stop the accounting at width L and depth n

Let $f_{L,n}(m)$ count just blank records completed by both caps. Decide membership from the recorded history and the protocol. A stage exceeding a cap cannot contribute. In particular
$$
0\le f_{L,n}(m)\le b(m).
$$
The budget can be entirely different on different trials. A cutoff on the elapsed time alone need not give any width cutoff.

For clarity take a pure initial vector, purifying extra systems if needed. At a fixed history subtract the scalar midpoint of the drive spectrum. On the real axis this only changes a phase of that record. The centered interaction-picture propagator is entire in $z$ by its Dyson expansion, with operator norm at most $e^{w|\operatorname{Im}z|/2}$ by [the norm estimate](pulses-proof.md). Put the unnormalized final vector of each selected record in an orthogonal output channel. If $A_h(z)$ is that vector and $w_h$ the total width to that leaf, then
$$
\sum_h e^{-w_h|\operatorname{Im}z|}\|A_h(z)\|^2\le1 .
$$
Indeed on each edge its exponential weight compensates the norm growth, and summing the squared norms over all instrument outcomes contracts by Kraus completeness. Pruning the tree only removes terms. Applied inductively this also handles different lengths and classical randomization. For a classical distribution of protocols integrate the same inequality. For continuous outcome densities the sums can be integrals when the protocol has a measurable Kraus representation with the same completeness and analytic branch vectors.

By Cauchy–Schwarz the analytic continuation $\sum_h A_h(\bar z)^\dagger A_h(z)$ is bounded in absolute value by $e^{L|\operatorname{Im}z|}$. For countable histories, local boundedness of partial sums and pointwise convergence give analyticity. For densities, absolute local integration follows from the same bound on the sum of absolute values. On a compact disk the integral of the supremum on a smaller disk is bounded using the submean estimate on the larger one for each scalar analytic integrand. Dominated integration then gives analyticity. Equivalently this reasoning can be assumed for a norm limit of finite capped instruments. A formal continuous monitor without an identified dilation or convergence argument is outside the claim.

## 3. Positivity makes random budgets ineffective

Write $f=f_{L,n}$. It is entire with the exponential-type bound above and has Gaussian tails on the real line by positivity. Its real-line Fourier integral therefore extends to an entire function of frequency. Yet it vanishes outside $[-L,L]$. One direct proof for $\xi>L$ inserts $e^{-\epsilon x^2}$ in $\int f(x)e^{-i\xi x}dx$ and shifts the contour down by $(\xi-L)/(2\epsilon)$. For each fixed $\epsilon>0$ the vertical sides vanish by Gaussian damping. The integral has modulus at most
$$
\sqrt{\pi/\epsilon}\exp[-(\xi-L)^2/(4\epsilon)].
$$
Send $\epsilon$ to zero by dominated convergence on the real line. Shift upward for $\xi<-L$. The identity theorem and uniqueness of the Fourier transform force $f=0$. This is a direct use of the classical support obstruction in the [screen](stopping-protocol.md).

Take the increasing union of integer caps $L=n=1,2,\ldots$. Every finite completion lies in it. Its probability is zero. No moment assumption on the cost was needed. In fact even a terminal label assigned to an infinite record with total width bounded by $L$ is excluded if its probability is a pointwise limit of effects with the same exponential-type bound, by normal families. This last qualification matters for singular limiting protocols.

The result concerns an unconditional blank record. A detectable signal may occur at finite time. If a scheme calls nontermination a blank and has no other resources for blanks, at least $b(m)$ of launches never finish. Any positive such probability gives infinite mean time to a completed record. Calling the remainder a missed event preserves the loss of probability.

## 4. Why this can apply to a history of real light

In the free-field interaction picture displace all incident field operators by the known *shape* of the coherent wave, keeping its amplitude as a parameter. For a linear coupling $\sum_j A_j(t)\otimes\Phi_j(t)$ with bounded matter operators and real field quadratures, conjugation by the input displacement sends $\Phi_j(t)$ to $\Phi_j(t)+m c_j(t)I$, where $c_j(t)$ is the classical field change per unit $m$. The new drive is $B(t)=\sum_j c_j(t)A_j(t)$ before passing to the interaction picture of the zero-drive dynamics. Unitary conjugation preserves its width. No mutual commutation of the field quadratures at different times is required. The field at the end is traced out, or is probed by further interactions accounted for in the same way. The transformation is [standard in quantum optics](stopping-protocol.md).

This is where the time history matters. Its normalized mode can be chosen using the [minimum action of a harmonic extension](clock-proof.md). The width, however, also uses the actual couplings to the receiver. The same time-history distance permits different widths and records.

* If a displaced mode enters an ideal direct photon-number test, the effect itself changes in the displaced frame. A direct vacuum projection is a counterexample to extending the result to every detector. A beam splitter swapping the input with an oscillator uses an unbounded drive on the second mode.
* Measuring a perfect quadrature and then using a nonlinear coin similarly supplies another instrument. A controller given $m$ could simply toss the desired coin. An aperture cutoff can support excellent approximation without exact identity.
* Coherent sums of amplitudes can cancel. The inequality $f\le b$ only holds for a genuine subset of classical outcomes. Applying it to intermediate quantum paths would be incorrect. A finite truncation of the allowed input number states also removes the coherent family used in §1.

This proves a limit on finite disclosures by the specified matter probes. It does not derive the measured outcome, the action unit, or a general impossibility of optical detection.
