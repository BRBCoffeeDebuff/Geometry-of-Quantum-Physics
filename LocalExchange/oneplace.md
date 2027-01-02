# 85L · One station by one deadline

[Index](README.md) · [Prior work and test design](oneplace-protocol.md) · [Program](oneplace.py) · [Data](oneplace-data.csv) · [Checks](oneplace-checks.csv) · [Selection](oneplace-selection.csv) · [Replay](README.md#replay)

Sixteen optical ports reach a station one after another. Send a photon in an equal wave across the ports. On other trials reverse the sign on the last eight. These two patterns are perpendicular in the full space of modes. **By the eighth arrival no reading at the station can distinguish them.** The station can already tell light from a blank on some trials. It has no information about the later change.

At the ninth arrival the best difference in alarm probabilities for the two patterns reaches 14.14 percentage points in our thermal example. When all ports arrive it reaches 40. This is what one station can learn if designed for the chosen deadline. It is a different question from [how fast neighboring receivers can mix light](reachcost.md).

![Best contrast for three alternative preparations as more of the input becomes available, and the apparent improvement from discarding silent shots](oneplace.png)

## Causal premise and accessible state

Use independent hardware inputs with calibrated earliest communication routes to the record. Let $A$ denote the modes that can influence that record by the deadline. Assume no leakage of the source choice, no correlated prior copy and common processing. All events by that deadline, including a timeout or any pattern of timestamps, are measured by effects on the available inputs. This follows by propagating an effect backward through a causal circuit. Gates outside the backward cone cancel because the dual of a trace-preserving map fixes identity. Independent ancillas, even entangled with each other, can be averaged into the effect. An ideal implementation that brings all the indicated modes to the station intact, with storage and enough processing time, can attain the following bounds. Mere inclusion in a backward cone is not a guarantee of this hardware.

This is an engineered port model. Exact support of a positive-frequency electromagnetic pulse in a bounded spacetime region is a separate issue, as discussed in the [literature screen](oneplace-protocol.md). Slots count calibrated route delays after subtracting common readout time.

Write $u_A$ for the subvector of the unit input amplitude $u$ and $f=\|u_A\|^2$. Tracing out the rest gives a vacuum component of weight $1-f$ and an unnormalized one-photon matrix $u_Au_A^\dagger$. The trace removes cross terms with an excitation outside. Independent equal thermal channels commute with tracing unused ports. By [85F](warmfront.md), for two preparations with difference $H$ in these unnormalized one-photon matrices, the best event difference is

$$
 D(H)=\frac{\eta}{2\mu(1+\mu)}
 E\left|\sum_j\lambda_j(K_j-\mu)\right|,
$$

where $\lambda_j$ are eigenvalues of $H$ and $K_j$ are independent blank geometric counts of mean $\mu>0$. Diagonalize $H$ by passive optics and use the positive sign of the weighted sum. The **difference** is diagonal in that count basis, sufficient for this binary objective even if the individual states do not commute. The vacuum weight correction is the centering term. At $\mu=0$ direct summation gives $\eta(\|H\|_1+|\operatorname{tr}H|)/2$.

## Three comparisons

1. Against a blank, $H$ has only one nonzero eigenvalue $f$ when $f>0$. Thus $D=f D_{\rm full}$. For $0<\mu<1$ use any photon in the normalized arrived pattern. The contrast is $\eta f/(1+\mu)^2$. At $\mu=0$ it is $\eta f$.
2. Against a uniform mixture of sites for a uniform wave, let $k=|A|>0$. The eigenvalues are $(k-1)/n$ and $-1/n$ repeated $k-1$ times. Compare $(k-1)$ times the count in the arrived pattern with the sum in the other modes. For one arrived port no contrast is possible.
3. Against a second wave $v$ with the same intensities, put $c=u_A^\dagger v_A$. The two possible nonzero eigenvalues are $\pm\sqrt{f^2-|c|^2}$ from the trace and trace of the square. The minimum of two independent geometric counts has mean $\mu^2/(1+2\mu)$ by summing survival probabilities. Hence $E|K_1-K_2|=2\mu(1+\mu)/(1+2\mu)$ and

$$
 D_{\rm phase}=\frac{\eta}{1+2\mu}\sqrt{f^2-|c|^2}.
$$

For an unchanged part of arrived weight $a$ and a sign-reversed part of weight $b$, the square root is $2\sqrt{ab}$. This formula also holds at zero background. The relevant geometric quantity here is the area from the two **restricted** vectors. The global angle would give the wrong answer before the second part arrives.

## Checks, selection error and a test

Run **oneplace.py** per the index. The [sector checks](oneplace-checks.csv) embed the photon in occupation bits, explicitly trace out unavailable ports, then build the thermal difference operators using all raising and lowering matrix entries at each retained total number. Compare trace norms with scalar sums and the area formula. The held-out complex pair has unequal site weights. The omitted trace-distance contribution is bounded by twice the reported shifted negative-binomial tail probability before the factor two in the table. This follows by bounding each positive number term separately by its size-biased sector mass as in [85H](occupiedrefs.md). All errors including truncation are below $10^{-8}$. Deterministic calculations only.

[Selection control](oneplace-selection.csv) uses vacuum background. At 12 arrivals and $\eta=.6$, only .45 of launches give an arrived photon. Conditional phase contrast .94281 becomes .42426 on all launches. Retain the other 55%. Conditioning away silence would misstate what the station knows on a new trial.

For a single primary test at 12 arrivals with $\eta=.6,\mu=.25$, the bound is .28284. Mix the first eight and next four normalized collective modes equally and count both outputs. Compare the counts, assigning equal counts to no alarm. This implements the eigenbasis test after phase calibration. With 50,000 independently randomized shots per preparation use .01233 two-sided .001 Hoeffding allowance on the difference, plus propagated uncertainty in the transmissions, phase overlap, thermal background and gate timing. Bound multiphoton events, false reports and late leakage independently. Exceeding the upper envelope challenges the input and route model. Falling below the predicted interval tests implementation of the optimal receiver. The other deadlines are theory controls. The eight-port marginal must be identical for the phase twins, including missed and timed reports. Check any effect there as potential source leakage or a clock error before considering new physics.
