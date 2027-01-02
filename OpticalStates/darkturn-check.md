# Numerical checks and the cost of the dark comparison

[Reader](darkturn.md) · [Protocol](darkturn-protocol.md) · [Proof](darkturn-proof.md)

Run [darkturn.py](darkturn.py) and [darkturn_plot.py](darkturn_plot.py) per [Replay](README.md#replay), Python 3.12.14, seed 4910. Five CSVs and a PNG reproduced byte for byte.

* [Rates and bounds](darkturn-data.csv) use $1-\cos h=2\sin^2(h/2)$ and rationalize the difference of square roots. At the smallest step of $10^{-6}$ radians the ideal scaled bound is .6415044. The noisy limits are more sensitive to floating subtraction at very small steps. The limits follow from the series in the proof.
* [Direct channel computation](darkturn-check.csv) uses complex amplitudes at five steps, including the three held out, and four replacement rates. Absolute tolerance $10^{-10}$ on every probability. [Random products](darkturn-random.csv) check the inequality on 5,000 distributions. [Two shared assignments](darkturn-local.csv) reconstruct the five readings from local Bernoulli probabilities wherever the stated construction fits. The 456 recorded cases pass at $10^{-10}$. A nonpositive contrast or an invalid instruction precludes that particular construction. Exclusion from this table has no bearing on locality.
* At $h=.1$, the local model for the five ideal rates has root probabilities approximately $(.47289,.37641)$ and $(0,.09648)$, swapped with probability one half. Its actual angular cap is 2.133 versus a necessary 1.930. At $10^{-6}$ radians the caps are 641.50491 versus 641.50439. A sharp test of speed still admits a local imitation when the allowed speed changes.

## A deliberately conservative precision estimate

Use the [same channel and hardware](twodials-check.md) with $h=.1$ radians, settings selected independently of the source in randomized balanced batches. Count the three registered minuses on every launch at each of the four settings, and the third registered minus alone over all launches at setting 00. All other records including misses count as zero for the corresponding event. Keep the other sign and timing data. The null now concerns the conditional probability of **registering** minus including erasures. Common independent erasures cannot increase statistical distance. The null assumes a fixed common law and local conditional independence. A shared clock or correlated detection failure needs to be included in that law.

The test uses the slightly weaker but simpler score

$$
Z=\sqrt{K_{10}+K_{01}}-\sqrt{K_{11}}-\sqrt{K_{00}}-(h/2)^2\sqrt H.
$$

Under the unit cap $Z\le0$ by (1). For independent .90 efficiency the [prediction](darkturn-test.csv) is .00241442355. Use empirical frequencies and reject the cap above .001207211776145. At or below that threshold reject the specified optical forecast under the controls below. No other angle or background is tested.

For any binomial event the probability that its estimated square root differs from the true root by at least $u$ is at most $2\exp(-n u^2)$. This follows from the two Chernoff tails, since relative entropy dominates squared Hellinger norm and thus a single squared root difference. For example Jensen's inequality on the likelihood ratio gives $D(p\Vert q)\ge-2\log\sum\sqrt{p_i q_i}\ge\sum(\sqrt{p_i}-\sqrt{q_i})^2$. Use the union bound over the five rates, with no independence requirement between these five estimates. Within each setting assume independent identically prepared launches.

A common error $u$ on each root changes the score by at most $(\sqrt2+2+(h/2)^2)u$. Allocate .0001 absolute systematic error per root and .00025332543 sampling error using the unrounded table values. The simultaneous error probability is below .01 with **107,641,411 launches per setting**, about 431 million total. The bias budget is illustrative. At the dark corner it would require background below $10^{-8}$ per launch. Calibrate phases, intensity, state errors, gates, dark counts, multiple occupancy and efficiency independently and check for remote-setting dependence of unconditional records and delays. If these tolerances cannot be independently supported, withhold this inference. For testing unit speed the [coarser reversal comparison](dialrate-check.md) is far more practical. The merit of the dark calculation is its mathematical limit.
