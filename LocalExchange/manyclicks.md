# 73P · One click can hide many photons

[Index](README.md) · [Prior work and test design](manyclicks-protocol.md) · [Program](manyclicks.py) · [Data](manyclicks-data.csv) · [Bright input](manyclicks-bright.csv) · [Click patterns](manyclicks-patterns.csv) · [Power](manyclicks-power.csv) · [Trials](manyclicks-trials.csv) · [Replay](README.md#replay)

**A lamp that flashes once might have received five photons. Can we still limit what a hidden device knows about the flash?** Yes, with a specific counting rule. Give the reader one point only if it names the sole flashing signal detector. Count a flash at the bypass against the reader even if other detectors flash too. On separate interference trials also count every flash at the nominally dark output, including coincidences. Keep silent launches in the denominator.

This works with an unrestricted number of photons, even when the three efficiencies differ. The key is to compare **the first successful registration** in each possible measurement. Once any photon lights a given lamp, more photons cannot make that lamp any brighter in the record.

There is a trap. Correcting a click as if there had been just one photon can fail. In an example with five photons in one port that calculation caps the chance of a correct sole click at **36.28%**. The real probability in the same model is **40.95%**. At the other extreme, mismatched detectors can sometimes be calibrated so that the one-photon coefficient is exactly right at every brightness.

![A single-photon correction fails as brightness rises. With calibrated weights a deliberately leaked choice of measurement can still be detected.](manyclicks.png)

## What the reader predicts

Keep the late random choice and isolated outside reader of [73O](darkreference.md). On a direct trial read the bypass and every signal detector. Let H be the probability of a sole signal click and a correct prediction of its label. Let B be the probability of **any** bypass click on a direct trial. For setting i mix the bypass with signal i using the previous difference ratio $k_i>0$. Let $D_i$ be the probability its difference detector clicks. Use all trials of each setting. The reader's reward now concerns a registered pattern. Photons in unregistered modes or in a missed pulse need not have taken the predicted route.

Assume passive linear optics, reset on/off counters, independent loss per photon and no background initially. Let signal, bypass and difference efficiencies be $s_i,r,d_i\in(0,1]$ within each accepted mode. Write $x_i=k_i^2$. Choose any $\lambda>\max_i x_i s_i/r$. Then on the full optical space,
$$
 \boxed{H\le\lambda B+\sum_i b_iD_i,\qquad
 b_i=\frac{(1+x_i)s_i}{\bar d_i}
       \frac{\lambda}{\lambda-x_i s_i/r},\qquad
 \bar d_i=\min\left\{d_i,\frac{1+x_i}{1/s_i+x_i/r}\right\}.}
$$
With equal efficiencies the factors reduce to [73O](darkreference.md) with no division by the efficiency. The common-loss version follows from the [known random-photon reduction](manyclicks-protocol.md). With unequal efficiencies the second argument of the minimum is a weighted harmonic mean. Below that cap the coefficients are individually sharp at fixed bypass weight. Above it we assert sufficiency only.

## Derivation in two steps

First fix the reader's guess i and omit the index. Work in the one-photon space, with the optical modes of the reference and selected signal aligned and padded. The signal and reference detection effects are $J=s\Pi_j$ and $R=r\Pi_R$. The difference effect $D=d\Pi_-$ measures the normalized amplitude $(v-k u)/\sqrt{1+x}$ for signal v and reference u. Put $D'=\bar d\Pi_-$. The one-photon version of the [completed square](darkreference.md#one-inequality-for-every-reader) gives
$$
 J\le\lambda R+bD'.
$$
Indeed the right minus left quadratic form is $\|\lambda r u-k s v\|^2/(\lambda r-xs)$, with zeros on unused paths. Cauchy–Schwarz also gives
$$
 \|v-ku\|^2\le(1/s+x/r)(s\|v\|^2+r\|u\|^2),
 \qquad D'\le J+R.
$$
The latter is exactly the reason for the cap. Where the cap is inactive, make the first square zero by taking $v=\lambda r u/(ks)$ and match every other signal to its own multiple of the reference. There is then only one nonzero difference cost. Normalize this one-photon input and always guess i. This proves sharpness over all optical inputs for that coefficient. At $\lambda r\le xs$ no finite coefficient works, by matching or perturbing the matched amplitude.

Second, allow any photon number n. In an ordered tensor representation restrict to the symmetric space at the end. The labels are bookkeeping and have no physical order. For any single-particle detection effect A, the on/off click effect is
$$
 C_n(A)=I-(I-A)^{\otimes n}
 =\sum_{\ell=1}^n(I-A)^{\otimes(\ell-1)}
 \otimes A\otimes I^{\otimes(n-\ell)}.
$$
The sum partitions events by the first detection in this ordering. Requiring a signal click and **no bypass click** has effect
$$
 (I-R)^{\otimes n}-(I-J-R)^{\otimes n}
 =\sum_{\ell=1}^n(I-J-R)^{\otimes(\ell-1)}
 \otimes J\otimes(I-R)^{\otimes(n-\ell)} .
$$
Requiring all other signal ports quiet can only decrease it. Replace the middle factor J by $\lambda R+bD'$ and the final factors by I. In the R term increase each preceding factor to $I-R$. In the difference term increase each to $I-D'$ using the cap inequality. These are tensor products of positive operators on **different** slots, so no operator monotonicity of an ordinary power of a matrix is required. The sums are now at most
$$
 \lambda C_n(R)+b C_n(D')\le\lambda C_n(R)+b C_n(D).
$$
The last step uses $D'\le D$ and the tensor-product order again. This proof even permits rewarding a click in the guessed signal when other signals also fire, as long as the bypass stays silent. We use only sole signal clicks here.

Passive networks with these detectors are block diagonal in total number. The vacuum contributes zero and the effects are bounded, so the result holds for arbitrary photon statistics and coherences, with no mean energy cutoff. Sum over the outside measurement outcomes as in 73O. Each guess has its own difference term, bounded by the full unconditional rate for that setting. Each bypass term has the same coefficient and sums to $\lambda B$. Outside information and unresolved modes can be entangled with the optical field. The detector effects and delayed choice are premises.

## How the one-photon extrapolation fails

Take $s=r=.10,\ d=1,\ x=.50,\ \lambda=.85$ and always send n photons down just the guessed route. All other paths, including the reference, are empty. Direct detection succeeds with probability $1-.9^n$ and the bypass never fires. The difference detector fires with probability $1-(1/3)^n$. If we omit the cap, the one-photon coefficient is .364286. At $n=5$ it gives a [false ceiling](manyclicks-bright.csv) of .362787 for a success rate of .40951. Even one of the [four-photon superpositions](manyclicks-data.csv) violates the uncapped matrix inequality for the selected pair. The five-photon example needs no superposition. Its two click probabilities both approach one, so a coefficient below one cannot work at unlimited brightness. The safe coefficient here is 3.64286, which is too loose for this input. The exact smallest coefficient above the cap remains to be found.

## An experiment retaining every record

Use ratios squared .70 and .30, with efficiencies .65 in the signal arms, .85 in the bypass and .60 in each difference measurement. At $\lambda=.65$ both coefficients are sharp, $b_1=10.43611$ and $b_2=2.17652$. One can calibrate the couplers on independent path and phase probes and each counter on weak light, then test its response across brightness, frequency, polarization and arrival time. A finite scan cannot establish a law over unbounded brightness. Restrict the admitted modes or account for untested sectors. Use one fixed gate per launch, reset after the measured recovery time, log afterpulses and dark firings on empty gates, and count all detectors firing in the same gate as a coincidence pattern. A prior dead gate or saturation that changes the no-click law requires a separate error allowance.

Send a mode of path probabilities .50, .35 and .15 with probabilities .15, .75 and .10 for zero, one and two photons. As a comparator send a coherent pulse with mean one in that same mode. For a subset of counters A the conventional probability that all are silent is
$$
 (1-\delta)^{|A|}\ G\!\left(1-\sum_{i\in A}\eta_i p_i\right),
$$
where $p_i$ are the path probabilities, $\eta_i$ are detector efficiencies, $\delta=10^{-5}$ is the per-counter background probability and $G(t)=.15+.75t+.10t^2$ or $\exp(t-1)$ respectively. Inclusion–exclusion gives [all eight patterns](manyclicks-patterns.csv). Independent classical Poisson detection of a fixed intensity gives the same coherent-state formula. A single-mode classical mixture of intensities with Poisson detection cannot give the finite mixture's photon number law at the source, since every positive intensity puts weight above two. That fact alone does not separate models on a finite set of recorded patterns.

| Direct preparation | All silent | Exactly one click | Two or more | Correct sole signal | Bound from both comparisons |
|---|---:|---:|---:|---:|---:|
| Specified mixture | .34374 | .62419 | .03207 | .18718 | .25083 |
| Coherent pulse | .47235 | .41921 | .10844 | .12067 | .22518 |
| Early leak control | .34474 | .65525 | .000013 | .28762 | .23909 |

The first two rows use a fixed first-signal guess. The last controller knows the setting, draws one route in the stated proportions and puts the entire pulse there on direct trials, revealing the label to the reader. For a bypass label the simulated control abstains, earning zero. On interference trials it sends the matched wave. All three rows include the same small background. The leak is deliberately inconsistent with a common preparation.

**Statistics.** Choose direct readout with $g=.25$ and each comparison with $c_i=.75b_i/\sum b_i$. Score H events $1/g$, bypass clicks $-\lambda/g$, difference clicks $-b_i/c_i$ and everything else zero. Use a worst-case .005 allowance on the conditional mean including backgrounds. A spurious hit probability $\delta$ in the guessed counter can increase H by at most $\delta$ while background clicks on cost channels only increase their costs. For example, remaining errors bounded by .001 on H, .001 on B and .00025 on each difference probability fit this budget with $\delta$. Such bounds must be obtained separately, including their uncertainty. For efficiency ranges use conservative coefficients over those ranges, keeping the same $\lambda$ only if valid throughout. Unbounded mode mismatch or early access to the setting invalidates the test.

The [73O product argument](darkreference.md#delayed-choices-shared-signs-and-a-finite-test) with factors $1+.012(Z-.005)$ for score Z and crossing threshold 1,000 gives false rejection probability at most .001 under those bounds. It remains valid under drift with fresh private settings. The primary [simulation](manyclicks-trials.csv) used 300,000 launches. The idealized early leak including background crossed at launch 20,468. From the exact outcome probabilities, the final log product for this alternative has mean 118.889 and standard deviation 8.671. Cantelli's inequality gives [power at least .9940](manyclicks-power.csv). Other variants are diagnostics.

**Numerical checks.** The [code](manyclicks.py) compares 1,125 two-mode Fock matrices through 24 photons with 315 overlapping full tensor calculations through six photons and 180 additional calculations with two internal modes. Restricting the tensor operator to symmetric occupation vectors agreed with a separate rotation generated by creation and annihilation matrices within $5.7\times10^{-12}$. With the cap every tested minimum eigenvalue exceeded $-1.4\times10^{-15}$. The experiment simulation samples individual optical paths and firings and compares them with inclusion–exclusion. No physical measurements were made.

**Decision.** Drop the one-excitation assumption for this observable. The direct counting rule, calibrated independent loss and a common late choice do the work. The proof gives an upper limit on successful predictions of a sole recorded click. It does not imply a sole photon, a definite unmeasured path, a universal action per flash or a departure from quantum mechanics.
