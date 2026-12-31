# What to monitor and how it can fail

[Reader](realbalance.md) · [Proof](realbalance-proof.md) · [Literature and protocol](realbalance-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B realbalance.py
OPENBLAS_NUM_THREADS=1 python3 -B realbalance_plot.py
~~~

[Code](realbalance.py) · [Plot](realbalance_plot.py) · [254 rows](realbalance-data.csv)

## Checks

Seed 55614. Compare direct weighted records for ten input sizes through 220 including vacuum and one photon, four splitter ratios and ordinary, threshold, random and parity responses. The first rows compare actual scores with the corresponding balanced score and its geometric lower bound. Coherent rows use independent Poisson counts with mean input one and 99% efficiency. This is also the ordinary semiclassical Poisson prediction.

For the random transmissions, average each local reader over the conditional binomial loss by Gauss–Legendre integration. The integrand at input $n$ is polynomial of degree at most $n$. Check two orders at tolerance $10^{-8}$ through 112 photons. Independent samples draw the multinomial, the three transmissions and three binomials. Compare 10,000 and 120,000 samples against the integral within six standard errors. The threshold case at 112 gives $0.40158\pm0.00146$ against 0.40083. The integration nodes are not trials. In mixing rows the n column denotes relative imbalance, comparison gives the loss range $d$ and common gives $\alpha$.

## Two failures

* For relative imbalance 0.02 and three transmission levels $1,1-0.08/3,0.92$, all nine scaled fractions are distinct. A local reader tuned to the known input number chooses the nearest of the nine fractions and lights only for a first-port fraction. By concentration, the error tends to zero for large number. The same rule is installed everywhere. The finite menu had zero observed error in 100,000 trials at $10^8$ photons. Zero samples do not establish exact zero probability. Continuous variation over the enclosing interval has the positive [common-component bound](realbalance-proof.md). The sampled continuous example uses a fixed threshold, with no optimality claim.
* Suppose 99% of inputs are single photons and 1% have $10^8$ photons at the same imbalance. Let $f(1)=0.999$ and otherwise fire only above $1.01\times10^8/3$. For a bright input, departures capable of changing the desired record require at least one allocation fraction to deviate by more than 0.003. A union of three two-sided Hoeffding bounds times the maximum charge four gives a contribution below $10^{-12}$. Hence $e\le0.000990000001$. A broken monitor with quiet probability 0.999 at **both** inputs passes a one-photon calibration and would falsely certify over 99.4% single photons at $r=0.999$. The actual weight is 99%. Its high-number response violates the required condition.

## Proposed primary test

Random assignment to three routes after phase-averaged preparation. Use fixed gates and 100,000 independent assigned launches per route. Track the full source count, the two transfer bits including coincidences, and monitor silence on separate inputs. Include losses, dark events and missed detections. Independent calibration must cover capture of the input mode, balance, background, monitor high-flux behavior, reader matching, recovery, timing and isolation. Suppose it establishes $r=0.999$ as admissible and score bias budgets 0.001 for each main observable and 0.0001 for the monitor. This is an assumption to test, not a claim that a finite calibration certifies an arbitrary high-number curve.

Prespecify the equal-weights transfer test. For $m$ per route, take $a=\sqrt{\log(400)/(2m)}$, $e_U=\hat e+4a+0.001$, $S_L=\widehat{B-D}-2a-0.001$, and $H_L$ the exact one-sided binomial lower limit on silence minus 0.0001. Allocate 0.0025 failure probability to each bound and the joint calibration. Use $W=(H_L-6e_U)/r$ only under the conditions in the proof. Reject $F\le1/2$ if $1-(1-S_L)/[(1-\sqrt3/2)W]>1/2$. No second decision on the alternative settings.

At $\hat e=0.01$, difference 0.99 and 100 monitor clicks, the 100,000-launch design gives $W=0.8020$ and $F\ge0.7957$ conservatively. These example frequencies are the expectation for ordinary one-photon identity, 99% readers and a 0.1% monitor. The million-launch row is a prospective scaling comparison only. No laboratory results are claimed.
