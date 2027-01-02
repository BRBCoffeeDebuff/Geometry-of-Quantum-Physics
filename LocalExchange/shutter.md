# 74U · What a shutter reveals

[Index](README.md) · [Prior work and test design](shutter-protocol.md) · [Program](shutter.py) · [Data](shutter-data.csv) · [Complete enumeration](shutter-lp.csv) · [Timers](shutter-timers.csv) · [Trials](shutter-trials.csv) · [Replay](README.md#replay)

**Keep every gate, even when nothing lights up.** Choose two of three stations at random. Send half the intensity to each. On half the launches block one of those paths after the split, without redirecting its light. How often is there a report anywhere?

With one ideal photon the answer goes from 50% with the shutter closed to 100% with it open. If each reader has just one possible local input history for darkness and one for half intensity, and readers can only communicate after the first commitment, the increase is **at most 33⅓ percentage points**. Even instant cancellation of every subsequent report cannot change which gates were empty.

![Possible rates of a report with the shutter closed and open. One photon at high efficiency lies above the allowed ceiling.](shutter.png)

The [ruler](endpoints.md) reaches that ceiling at 66⅔% and 100%. The [rotation](turnclock.md) gives 75% and 100%. Both could get the **first** report right before blocking. The experiment moves the question from which reader won to why anything reported at all.

**The limit of this inference matters.** A splitter could mark one outgoing half in advance, choosing fairly between the two, while sending a wave along both. If the marked half is intercepted, nothing reports. This exactly imitates the ideal shutter frequencies. The hidden tag changes what identical half intensity means locally. Testing this class of timers cannot rule out every local mechanism.

## From quiet stations to a sharp region

There are $n\ge2$ fixed readers. Uniformly choose an ordered pair, open the first path, and either open or dump the second. This induces uniform singleton and unordered pair conditions. Every station is live for the same gate, including those in darkness. Count **any** committed mark. Call the probabilities $Q_1,Q_2$. The choice of paths and shutter is independent of the seed, which includes all potential local randomness.

Before the first mark, the history at a station, including its clock, background and any internal drive, depends only on its identity, local illumination bit and seed. No global renormalization after blocking, setting labels, advance messages or signals from the dump. A commitment cannot be erased. These assumptions permit correlated dark events and even a reader that is *less* likely to report when illuminated. They do not require independent readers or identical circuitry.

Fix a seed and list the $J$ singletons for which **all** readers stay silent. Take any two of those singletons. When both arms open, each lit reader has the same pre-report history as in its own silent test. Every dark reader was dark in both. No one can be first. Thus at least $\binom J2$ of the pairs are also silent. This is the physical step. The rest is a [known sharp second-moment bound](shutter-protocol.md) applied after random relabeling.

$$
 1-Q_1=E[J]/n,\qquad 1-Q_2\ge E[J(J-1)]/[n(n-1)].
$$
Put $x=n(1-Q_1)$ and $j=\lfloor x\rfloor$. The integer product $(J-j)(J-j-1)$ is nonnegative. Consequently
$$
 \boxed{Q_2\le 1-\frac{j(2x-j-1)}{n(n-1)}},\qquad
 Q_2-Q_1\le \frac{\lfloor n^2/4\rfloor}{n(n-1)}.
$$
The second inequality maximizes $J(n-J)$ per seed. The first is sharp along the **entire upper edge**. Randomize $J$ between the adjacent integers with mean $x$, choosing $J=x$ at integers. Uniformly designate $J$ stations silent, let all others report if lit and no one report in the dark. The same argument applies by any fixed time inside the gate. A complete observed time curve would require joint consistency across those times.

For $n=3$ this gives the elementary difference bound $1/3$. For a pure single excitation with independent efficiency $\eta$ and zero background, $Q_1=\eta/2$ and $Q_2=\eta$. These exceed the **upper edge** exactly when $\eta>2/n$. Indeed the $n$ possible illuminated readers can have disjoint readiness events of probability $\eta/2$ only up to that point. More stations help only if identical local preparation and the nuisance budget can still be maintained. At $n=2$ one predesignated reader suffices. The tests at other $n$ are diagnostics here.

## Standard comparison with missed gates and multiple marks

Prepare one spatial mode $(e_i+e_j)/\sqrt2$ with matched pulse shapes. The shutter sends the blocked mode to an unmonitored absorber without reflection. The transmitted intensity remains one half per open arm. For a single photon this leaves a half-vacuum mixture at the lone open arm. Include an imperfect source with probabilities .02, .97, .01 for 0, 1, 2 photons in that mode. Let $G(z)=.02+.97z+.01z^2$. For a pure one-photon input use $G(z)=z$. For an ordinary coherent pulse of mean one, $G(z)=e^{z-1}$, also the classical independent Poisson prediction.

Take independent efficiency $\eta$, independent dark probability $h$ per live station per gate, one recorded result per counter, full recovery between shots and coincidences anywhere in the common gate. A subset of $l$ stations containing $k$ open paths is silent with probability
$$
 B(k,l)=(1-h)^l G(1-k\eta/2).
$$
Each photon independently avoids detection there with probability $1-k\eta/2$ under this preparation. With $m$ paths open,
$$
 P_0=B(m,n),\quad
 P_1=m[B(m-1,n-1)-P_0]+(n-m)[B(m,n-1)-P_0],
 \quad P_{\ge2}=1-P_0-P_1.
$$
The untouched arm reports with probability $1-B(1,1)$ for both settings. The same independence of the shutter holds for its unconditional timestamps with matched timing, replacing $\eta$ and $h$ by cumulative detection and dark probabilities through the chosen time. No conditioning on another detector.

| Three live readers, $\eta=.95,\ h=.0005$ | No marks | One | Multiple | Untouched arm |
|---|---:|---:|---:|---:|
| Mixed source, one open | .53121 | .46832 | .00047 | .46826 |
| Mixed source, both open | .06842 | .92614 | .00544 | .46826 |
| Coherent pulse, one open | .62095 | .37867 | .00038 | .37843 |
| Coherent pulse, both open | .38616 | .47040 | .14344 | .37843 |

The rotation prediction with one open follows from the marginal $\Pr(X_i\le1/2)=3/4$ for three uniform simplex shares. With both open at least one reaches threshold. For the ruler a given station is eligible when it is the waiting reader or the successful endpoint, each probability $1/3$. With an instantaneous veto the untouched reader's rate in those two plans changes from .75 and .667 respectively to .50. That is a consequence of the assumed veto. It cannot operate before a causal influence can arrive. Check local records, time distributions and missed events unconditionally. A spurious early dependence should first trigger a check for leaked controls and readout errors.

## One feasible scale and its caveats

Randomize the pair and the blocked path with matched propagation, delays, pulse histories, shutters and gate triggers. Independently calibrate efficiency, source numbers, dark behavior, afterpulsing, recovery, leakage, path balance and reflection. Verify the local premise in an engineered circuit by controlling the inputs and prohibiting interstation logic before commitment. For a real splitter, measuring the same mean intensity alone cannot guarantee identical hidden histories. A small optical mismatch need not imply a small rate error at a sharp threshold.

For the registered comparison use 8,192 independent launches per condition and a separately supported absolute bias of at most .005 per frequency. Reject the specified timer class only for
$$
 \widehat Q_2-\widehat Q_1>1/3+.010+\sqrt{\log(1000)/8192}=.372372\ldots .
$$
Hoeffding gives one-sided error at most .001 for this single test. The nominal mixed-source prediction is .462786, falling to .293859 at efficiency .60. The coherent prediction is .234791. Of 20,000 synthetic experiments per case at adverse bias, all nominal, no low-efficiency and one boundary experiment rejected. A null at low efficiency is inconclusive. Prior [photon anticorrelation experiments](stopdelay-protocol.md) already support the conventional account. No laboratory data are reported here.

**Reproduce** with `python3 -B LocalExchange/shutter.py` in a disposable copy, seed 74021. Enumeration of all $4^n$ local off/on tables through eight stations and independent linear programs reproduce the upper edge to $10^{-9}$. Direct scheduling and optical event simulation with 160,000 draws per condition agree within .007. The [pair tag control](shutter-timers.csv) violates the bound exactly as expected when the local history premise is removed. No detector status was used to postselect trials.

**Decision.** Discard a first-report competition based on fixed local half-fields as an explanation for all loss settings. This required neither reading the shared seed nor assuming a minimum stop delay. It leaves open a transported single marker. To preserve interference the wave in the unmarked arm must remain available for recombination. Test whether local movement of the marker can follow the wave and what, if anything, a minimum-distance rule uniquely fixes.
