# 31U · Temporal probabilities from exchange and one restart comparison

[Start with the example](silent.md) · [Prior results and fixed protocol](silent-protocol.md) · [Reproduction record](README.md)

## Domain and assumptions

Work on a single, known input mode with square-integrable temporal envelope $\psi(t)$, allowing vector polarization. The weight of a segment $A$ is $w(A)=\int_A\|\psi(t)\|^2dt$. A full packet has weight one. In seconds the amplitude has units $\mathrm{s}^{-1/2}$. Successive blocks concatenate without overlap and their weights add. Allow any cut, duplication, shifting the origin of a trial, and physical preparation of scaled segments as fresh inputs. The cumulative weight is continuous, so a cut at exactly half weight exists even with dark intervals. This ideal time-mode assumption would require a separate approximation for finite bandwidth and detector response. No conclusion below selects the squared norm as the physical calibration of the field.

Use an ideal instrument with **one exclusive, exhaustive time record** and ordinary probability addition within each trial type. Prepare packets independently with the same ready instrument. Use half-open time intervals consistently. For $w(A)+w(B)=1$ define $P(A;B)$ as the chance of the record falling in the first block of $AB$.

* **Causal consistency.** $P(A;B)=P(A;C)=P(A)$ for every allowed continuation. An earlier segment includes its timing and phase reference. This requires the preparation history available to the detector to be fixed, without a correlated source tag. Bare absence of superluminal communication would not suffice.
* **Exchange.** $P(A;B)+P(B;A)=1$. The complement of the second event is exactly a report somewhere in the moved A. This compares different preparations. It says nothing directly about the middle member of three blocks.
* **Half restart.** For $w(H)=1/2$ and a normalized remainder $XZ$, prepare $H(X/\sqrt2)(Z/\sqrt2)$. The **joint**, unconditional probability that the record falls in $X/\sqrt2$ is $(1-P(H))P(X;Z)$. This requires only timing probabilities after a half. It is a substantive equivalence between a quiet interval and preparation of a normalized remainder. No quantum state-update map, coherence of that remainder in a subsequent interferometer, or resetting mechanism is implied.

The nearest [operational and functional equation results](silent-protocol.md) already treat consistency, binary self-similarity and normalization. This is a conditional analysis for an arrival instrument. Additivity over exclusive records and the relation between physically distinct packets are both used explicitly.

**Cross-check against [27F](../WaveHistory/halves-proof.md), added during the 31W audit.** Its Eq. (1) already analyzes the same binary recursion, with an initially arbitrary half bias and a common response function supplied. Its Eq. (2) adds a nine-of-twelve test to fix the bias. Here exchange and causal consistency imply a common response and remove the bias, so only a second-half restart is needed. The finite comparison is different. The recursion itself is established and both routes still start with one record.

## Proof with a stability bound

By causal consistency and exchange with any common complement, every two initial blocks of weight $x$ have the same chance, say $F(x)$. In fact their chances both equal one minus the chance of that complement. Thus $F(x)+F(1-x)=1$ and $F(1/2)=1/2$. One fixed half pulse H now suffices for all restart tests. A record by the end of $H(X/\sqrt2)$ occurs either in H or in its following segment, giving

$$
F((1+x)/2)=1/2+F(x)/2.
$$

Taking the complement gives $F(x/2)=F(x)/2$. This is the balanced form of the [binary recursion in Kawamura, Eq. (1)](https://arxiv.org/pdf/1012.5535). With $D=\sup_{[0,1]}|F(x)-x|$ it implies $D\le D/2$. Since probabilities are bounded, $D=0$. Every individual bin now has its weight by taking differences. A gap has zero chance. The derivation needs no smoothness, differentiability, absence of atoms or assumed independence of successive reports.

**Approximate version without assuming a common $F$.** Keep causal consistency. Suppose the absolute exchange residual for every admissible pair is at most $\sigma$, and the unconditional half-restart residual at most $\rho$ for every tested half and tail, uniformly over the domain. Comparing H with itself shows $|P(H)-1/2|\le\sigma/2$. Define $D=\sup_A|P(A)-w(A)|$ over all initial blocks. If $w(A)\ge1/2$, write $A=H(X/\sqrt2)$. Subtract $1/2+w(X)/2$ from $P(H)+(1-P(H))P(X)$. The result is

$$
(P(H)-1/2)(1-P(X))+(P(X)-w(X))/2 .
$$

Hence the error is at most $\rho+\sigma/2+D/2$. If $w(A)<1/2$, exchange with any complement first, costing at most another $\sigma$. Therefore

$$
D\le \min(1,2\rho+3\sigma).
$$

This sufficient error bound assumes access to every relevant cut and normalized remainder. Actual finite tests warrant only the corresponding restricted deductions. No optimality assertion for the error constants.

**A finite certificate.** In the [three-pulse comparison](silent.md) put $p=P(A)$, $r=P(H)$, $s=P(HY)$. The normalized Y is literally A including the amplitude, timing relative to the new origin and polarization. Thus $|p+s-1|\le\sigma$ and $|s-r-(1-r)p|\le\rho$. Elimination gives

$$
|(2-r)p-(1-r)|\le\sigma+\rho.
$$

For an exactly balanced half this gives $|p-1/3|\le 2(\sigma+\rho)/3$. For an imperfect half, add $2|r-1/2|/3$ inside the numerator $\sigma+\rho$ and divide by $2-r$ to bound the error about $1/3$. The ideal two orders constrain a specific probability. The result for all shapes requires the full hypotheses.

## Counterexamples

* **Drop half restart.** Let the first report occur when cumulative weight crosses $U\sim\mathrm{Beta}(2,2)$, so $F(x)=3x^2-2x^3$. This respects causal consistency, one report and exchange. At the example cuts $p=7/27$, $r=1/2$ and $s=20/27$. The middle probability is $13/54$ instead of $7/54$. A causal minimum rule of the form “first time the accumulated weight reaches a threshold” can thus have the wrong statistics. A uniform threshold gives the target statistics by supplying the distribution.
* **Drop exchange, keep even exact half balance.** Set $F(x)=2x^2$ up to $1/2$ and $F(x)=1/2+F(2x-1)/2$ above it, with $F(1)=1$. This is increasing and continuous. Draw $K$ with $\Pr(K=k)=2^{-k-1}$ for $k=0,1,\ldots$ and independent uniform $V$. The threshold $U=1-2^{-K}(1-\sqrt V/2)$ has this law by conditioning on the first step. After a quiet half the rescaled threshold again has this law. Yet $p=2/9$, $s=11/18$ and $p+s=5/6$. This rival passes the designated timing contrast.
* **Drop causal consistency.** On bounded packets choose the report density proportional to $\|\psi(t)\|^4$ divided by its integral over the whole packet. It respects exchange and restarting on every normalized tail, since a common scale cancels. At fixed early A, compressing the later H from .25 to .07 seconds changes the early probability from .31915 to .12883. A source could specify the full packet in advance, but a genuinely late random control with no earlier tag cannot affect an already closed record this way. The [integration checks](silent-fields.csv) use complex amplitudes, gaps and a first pulse narrowed to .002 seconds. The pulse edges align with all three integration grids. Near-machine precision tests normalization here, not a general quadrature rate for arbitrary edges.
* **Remove the ideal record.** With independent efficiency $\eta$ an ideal first-half report is seen with probability $\eta/2$. Silence includes permanently missed excitations. For $HYA$ the chance of seeing Y among trials with no observed H is $(\eta/6)/(1-\eta/2)$, or $3/11$ at .90. Using this as a state-update test would reject a correct model. With several photons the argument also fails. Two independent photons in the same packet give first-record probability $1-(1-x)^2$ by weight $x$. The probability of at least one arrival is not the probability for a specified exclusive excitation.
* **An alternate geometry.** If the conserved, additive calibration of a packet were $\int\|\psi\|^\alpha$ and a fresh preparation scaled by $2^{1/\alpha}$ after a half, the same argument would give that weight. This highlights the norm premise. The quartic control above instead keeps the original squared normalization while privileging a future-dependent integral.

## Independent checks and what a grid misses

For a weight-only threshold model, complement and half restart relate the error at $x$ to the error at $|2x-1|$ with magnitude halved. A rational target reaches a cycle because the denominator never increases and divides the original denominator. Include every visited coordinate, its complement, zero, a half and one. The resulting finite linear program uses only monotonicity, endpoints, half balance and the selected comparison rows. The code independently minimizes and maximizes the target. It does not set the interior values to the proposed solution.

[Finite ranges](silent-grid.csv) collapse to the predicted values at $1/3,.70,.25,.61$ on these closed lists. With each comparison uncertain by .002, keeping half balance exact, the ranges at $1/3$ and $.70$ become $[.330667,.336000]$ and $[.6954,.7046]$. On a grid of fourths, $.70$ is bounded only between $.50$ and $.75$. A finite collection of other cuts cannot determine an arbitrary omitted point. Choosing a different monotone interpolation between two adjacent cuts preserves all the finite threshold data. The grid exercise assumes a common scalar law. The general stability proof above does not.

The [curves](silent-curves.csv) check all three threshold laws. [Direct simulation](silent-test.csv) draws the hidden variables and compares their first crossings to analytic CDF differences using 99% simultaneous binomial ranges over 48 cells. [Exact readouts](silent-data.csv) separate detection loss from statistical fluctuations. The [solver](silent.py) and [plot](silent_plot.py) reproduce from the [index](README.md) with seeds 3121001–2. Algebraic tolerance $10^{-9}$, refined field integration $10^{-6}$. Numerical grid cells are not detector trials.

## Experimental comparison

Use a triggered single photon in three separated temporal bins, normalized squared amplitudes $(1/3,1/2,1/6)$ for A,H,Y. Prepare the cyclic orders randomly, with Y a scaled copy of A. Start all bins in the same spatial mode and polarization, calibrate temporal profiles with an independent fast detector and verify the ordered controls do not alter the source. Choose separations exceeding timing uncertainty. Log the full raw pattern, including no detection, early or late readings, multiple detections and recovery intervals. Score only the first registered bin, with zero contribution for any unscored record. Inspect multiples independently. Qualify any claim that the future was actually free to vary by closing the earlier record before setting a tail switch.

Ideal time-resolved quantum photodetection gives $\|P_I\psi\|^2$ in time set $I$ by projection in the one-photon temporal mode. Conditioning on no earlier detection leaves the normalized remaining one-photon mode. Ordinary waves predict the same fractions of integrated energy without giving any first record. The threshold controls add a variable and a stopping rule to that wave description.

For a single predeclared test let $\widehat C$ be the observed fraction reporting A first in AHY minus twice the observed fraction reporting Y in the middle in HYA. Common independent thinning multiplies the contrast by $\eta$. The null gives zero, the smooth control gives $-.20$ at $\eta=.90$. Verify the relative efficiencies, clock spillover, accidental reports, multiple emissions, loss and bias of the weight preparation. Demand an absolute combined contrast bias at most .010. Reducing middle efficiency alone to .60 with .90 at the first bin fakes a contrast of +.10 under the null. Source jitter, detector recovery and past trial correlations require their own controls.

Use $N=65,536$ independent triggered launches per order. Reject the designated zero contrast only for $|\widehat C|>.040$. Hoeffding with coefficient ranges $1/N$ and $2/N$ bounds false rejection by $2\exp(-2N(.030)^2/5)<1.14\times10^{-10}$ and missed rejection at the stated alternative by $\exp(-2N(.15)^2/5)<10^{-250}$. These [conditional numbers](silent-design.csv) exclude failure of the calibration assumptions. The smaller run is exploratory. Simulated large-run contrasts are $-.00243,-.20268,-.00681$ for the squared, smooth and half-only laws. Only the smooth rival is rejected. A separate exchange test would need its own error budget and efficiency calibration.

**Decision.** Keep the one-third proof as an explanation and the threshold failures as limitations. The probability assignment for one given time measurement follows from substantive preparation and timing assumptions. Equal probabilities for every subsequent polarization or interference measurement after silence have not been shown. Whether a stronger physical equivalence can be inferred from local tests of the tail is the next issue.
