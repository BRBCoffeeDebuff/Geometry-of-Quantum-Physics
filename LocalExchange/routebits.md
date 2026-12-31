# 69C · How much an outside record can hold

[Index](README.md) · [Prior work and test design](routebits-protocol.md) · [Program](routebits.py) · [Data](routebits-data.csv) · [Checks](routebits-checks.csv) · [Random](routebits-random.csv) · [Trials](routebits-trials.csv) · [Replay](README.md#replay)

A reader might know something useful even when it rarely guesses a whole sequence correctly. For eight pulses with at most 0.15% wrong interference signs, **the maximum information in any outside system about the four middle routes is 0.0532 bits**. A perfect copy of four fair bits would contain four bits. A device that copies all four on just 0.3% of trials has 0.012 bits on average. Both kinds of meter can give the same mean interference.

The first number counts information held in a quantum system. It bounds what a measurement can extract. In our example a particular measurement extracts 0.0132 bits. Neither the type of measurement nor its heating follows from the interference score.

![Maximum information compared with rare complete writes and the long train limit](routebits.png)

## Why the boundary matters

Keep the setup of [69B](routeguess.md). A route phase reversal on a middle pulse changes two of the local signs, two positions apart. Think of separate lists for odd and even starting positions. Any collection of such reversals changes an **even** number of signs on each list. Conversely every such change is possible. Ignoring these two restrictions would allow 0.0974 bits in the example.

The two extra pulses at each end must stay out of the reader's hands. With one target pulse at site 3, for instance, $X_2 Z_3 X_4=+1$ allows a reader of sites 2 and 4 to infer the route perfectly. No negative sign is needed.

## Sharp bound

Write R for the classical result of reading the m interior Z values, E for the outside system and $\rho$ for the visible $m+4$ pulses. All entropies below are in bits. We seek $\chi=I(R:E)$, the Holevo information. It is enough for an upper bound to give E a purification of $\rho$. Let $\Delta$ discard coherences between distinct interior words. The [conditional entropy identity of Coles](routebits-protocol.md) gives
$$
 H(R|E)=S(\Delta\rho)-S(\rho)=D(\rho\Vert\Delta\rho).
$$
Indeed the conditional visible and outside states of each word have the same nonzero eigenvalues by purity. Dephasing adds the word entropy to the mean conditional visible entropy.

Let W be the hypothetical joint pattern of negatives of the $Q=m+2$ commuting signs, with parity pair P for its two lists. Joint measurement here is a proof device. Only the mean of one random sign is required experimentally. Dephasing is the average over all products of interior Z operations. A site changes the two neighboring entries of its list. These elementary pairs span the even changes without redundancy, by working from the first entry along the list. Thus after dephasing the distribution is uniform within each of the four parity classes, of size $2^m$, with class probabilities unchanged. Applying the measurement to both sides of the relative entropy and using data processing gives
$$
 H(R|E)\ \ge\ m-H(W|P),\qquad
 \chi=H(R)-H(R|E)\ \le\ H(W|P).
$$
No independent-error assumption enters.

Put $n_1=\lceil m/2\rceil+1,n_2=\lfloor m/2\rfloor+1$. Weight each negative by $z=e^{-\beta}$ for $\beta\ge0$. The sum of weights in one list of length n is $[(1+z)^n\pm(1-z)^n]/2$, with plus for even parity. Both even maximizes the product. Comparison of each conditional distribution with the normalized weights, by nonnegativity of relative entropy, yields
$$
 \boxed{\chi_{\max}(\epsilon)=\inf_{\beta\ge0}
 \frac{\beta Q\epsilon+\ln Z(\beta)}{\ln 2}},\qquad
 Z(\beta)=\prod_{j=1}^2\frac{(1+z)^{n_j}+(1-z)^{n_j}}{2}.
$$
Here $\mathbb E|W|/Q\le\epsilon$. Equality requires an example. Choose the normalized weights on the even-even class with mean $Q\epsilon$. The mean decreases strictly with $\beta$ because its derivative is minus the variance. Use the limiting point mass at zero error and uniform weights at or above $\epsilon=1/2$ ($1/3$ if $m=1$).

Let $w(k)$ be the sign pattern obtained by applying the interior phase mask k to the ideal state of [69B](routeguess.md). It enumerates the entire even-even class. Define $p_k=z^{|w(k)|}/Z$. Write on a fresh meter the pure state
$$
 |\eta_x\rangle=\sum_k\sqrt{p_k}(-1)^{x\cdot k}|k\rangle
$$
controlled by the interior route x, leaving x intact. The ideal input has uniform route probabilities. The meter average is diagonal with weights p by character orthogonality. Tracing it out applies the phase masks with probabilities p, giving exactly the required sign distribution. Hence $\chi=S(\rho_E)=H(p)$ achieves the bound. The parameter $\beta$ is a dimensionless multiplier, with no bath assumed.

At fixed $0<\epsilon<1/2$ the maximum per route tends to binary entropy $h_2(\epsilon)$. The upper bound is $Q h_2(\epsilon)/m$ by subadditivity and concavity. For a lower bound use independent errors of probability $\epsilon$ conditioned on both lists being even. Each conditional mean per entry is $\epsilon[1-(1-2\epsilon)^{n-1}]/[1+(1-2\epsilon)^n]\le\epsilon$. They tend to $\epsilon$, and the log of the parity conditioning probability is bounded by two bits in magnitude. The conditional entropy per site therefore tends to $h_2(\epsilon)$. At zero and above half use the endpoints. The [complete guess probability](routeguess.md) has a different limit.

## Checks and interpretation

Direct sign matrices and pure tags for one through five routes reproduce the bound and dephased entropy identity to $10^{-9}$. The calculation of the Fourier readout uses its conditional probability matrix. A separate 144 purifications, including near-ideal complex perturbations, test the upper bound. Seed 69003. Simulated sampling of $-\log_2 p_k$ at two sample sizes agrees within five standard errors. Those samples check the constructed meter only. They are not experimental estimates of arbitrary quantum information.

Use exactly the [69A certificate](outlet.md#experimental-and-numerical-checks), counting losses as failures, on 18,000 independent identically distributed blocks with calibrated sign bias at most .0001. At most eight failures certify both limits from the same event, with false certification probability below .000066. No selection on observed signs or second test is used. A failure to certify rules out neither model. The meter can be replaced by an independent inaccessible noise source applying the same random masks, leaving the designated reader empty and the visible density matrix unchanged. This experiment gives **no positive minimum** on what that reader actually stores. It supplies no detector energy scale.
