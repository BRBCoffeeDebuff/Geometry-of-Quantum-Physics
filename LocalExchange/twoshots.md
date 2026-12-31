# 69Z · Two launches can bound a hidden dimension

[Index](README.md) · [Prior work and test design](twoshots-protocol.md) · [Program](twoshots.py) · [Data](twoshots-data.csv) · [Checks](twoshots-checks.csv) · [Samples](twoshots-sample.csv) · [Trials](twoshots-trials.csv) · [Replay](README.md#replay)

**Repeat the same interference setting twice, even when the first pulse produces nothing.** Two large signed readings in agreement suggest that the hidden modes from the two directions match. The average of their product estimates the square of the match. Also compare the two arms at identical directions. If they agree very well there but match poorly across different directions, they must have room for several independent responses.

The [previous test](fivesky.md) assumed a fixed dipole law. Here we can remove it. In exchange the apparatus needs stable interference and genuinely fresh repetitions. One deliberate phase jump lets even a single amplitude pass for five.

![The same-direction reading bounds how low the mean squared overlap can fall. The trial curves show the registered hypotheses at adverse biases](twoshots.png)

## Two kinds of block

Extract the reversed beam in each arm and rotate its visible polarization and spatial mode to the same reference. Use a predetermined phase convention at each direction, identical for the two arms. The remaining success vectors $f_i,g_i$ may differ between arms and include all hidden modes. Let i be chosen with probability $w_i$ from a common list. Nominally use the twelve vertices of an icosahedron. Keep every launch. Give a bright report +1, a dark one −1 and everything absent 0. The path mixer of [69V](armtags.md) gives
$$
\mathbb E X_{ij,\phi}=\Re(e^{i\phi}f_i^\dagger g_j).
$$
No intensity normalization. Two ordinary coherent fields give the same mean difference with matched gain calibration. The counting risks below use an exclusive single-report instrument.

* With probability $1/6$ choose i, use both arms at i and phase zero, and keep X.
* Otherwise choose i and j independently, including possible equality. Choose 0 or $\pi/2$ with equal probability. Use the same setting and phase for two **independent** launches. Keep $-X_1 X_2$.

Replace any zero score by an independent fair sign. Let $d=\sum_i w_i\Re(f_i^\dagger g_i)$ and $m=\sum_{ij} w_iw_j |f_i^\dagger g_j|^2$. The mean sign is $s=d/6-5m/12$ since the two quadratures average the square to half its value.

## What dimension is tested?

Form the matrix $K_{ij}=\sqrt{w_iw_j}f_i^\dagger g_j$. It factors through the response span of each arm. If either has dimension at most r, rank K is at most r. Then
$$
d^2\le|\operatorname{tr}K|^2\le r\|K\|_{\rm F}^2=rm.
$$
For the second step insert the orthogonal projector onto the range before K and apply Cauchy–Schwarz. This [standard rank lemma](twoshots-protocol.md) works even when K is non-Hermitian. For $m=0$ it forces $d=0$ and gives no lower bound. At $r=4$ the mean sign is at most $d/6-5d^2/48\le1/15$. No gain fit is needed. A four-component Fourier frame with gain .8 reaches the limit.

For matched arms, $m=\operatorname{tr}(\sum w_i f_i f_i^\dagger)^2$, meaning the trace of the squared matrix, and d is its trace before squaring. Thus $m/d^2$ is the purity of the normalized average response. The [five-component example](fivesky.md) at gain .8 has average $.8I/5$ on the sphere and on the icosahedron. To check the latter, its antipodal vertices have vanishing odd moments and the coordinate fourth and mixed moments are $1/5$ and $1/15$ by substitution of the golden ratio coordinates. The projector entries have degree at most four. Thus $d=.8$, $m=.128$ and $s=.08$. An equal gain two-component response with varying direction fails this dimension test as it should.

This bounds the two response spans including unobserved labels. It cannot assign dimension to a particular subsystem, prove a permanent memory or recover a five-component angular law. Two independently calibrated fixed gains or fixed path phases may reduce sensitivity without spoiling the inequality. In particular rotating one five-component implementation can send d to zero.

## Failure test and cost

A single amplitude of gain .8 in both arms gives $m=.64$. If the **second** repeat always slips by a quarter turn, the products average to zero. The same-direction measurement is unchanged. The score rises to .1333 and falsely suggests a large space. This violates replication. Check phase references on both repeats, conditional statistics after every type of first report, source memory, multiple responses, detector recovery and directional crosstalk. Check that neither arm uses the other setting or the test type. Total bias in mean sign must stay below .001. If these conditions fail the test cannot certify dimension.

Use 500,000 independent identically randomized blocks, about 916,667 launches on average. Reject the four-or-fewer null at 268,334 or more positive signs. With adverse bias the exact binomial false rejection and miss risks are below .000030 for the specified comparison. [Program](twoshots.py), seed 69026. Independent explicit amplitude mixing, summing over all nine report pairs and singular values agree to $10^{-9}$. The test also checks 750 unrelated map pairs and 500,000 directly sampled blocks per case with means within two standard errors. The final 50,000 batch runs use the binomial law.

**Decision.** The lower bound survives unequal implementations with stable replicated comparisons. The quarter-turn counterexample shows why arbitrary loss of visibility cannot be counted as evidence for more internal states. Standard waves and standard quantum mechanics already explain the interference.
