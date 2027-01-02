# 92U · A dark port for the difference between routes

[Reader guide](six-stations.md) · [Screen and planned test](tenpaths-protocol.md) · [Program](tenpaths.py) · [Costs](tenpaths-data.csv) · [Enumeration](tenpaths-extrema.csv) · [Monitor](tenpaths-monitor.csv) · [Leaks](tenpaths-leaks.csv) · [Optical forecast](tenpaths-optics.csv) · [Power](tenpaths-power.csv) · [Background](tenpaths-background.csv)

**Compare the routes with one pulse.** In the [six-station experiment](six-stations.md), each detector has ten possible pairs of partners. How do we check whether its share of light gives those partners away? Comparing histograms on different launches fails. The detector might have a timing reference or a memory that our meter lacks.

On separate, randomly interleaved launches pick one station and divide the incoming wave equally among its ten possible routes. Pass the returning pieces through a mixer that sends ten identical pieces to a single bright output. Any light in the other nine outputs measures a difference between routes. This is the familiar [multiport comparison](tenpaths-protocol.md). One input is divided ten ways. No unknown pulse is copied.

**A quiet comparison only helps if we know what a tiny difference can do.** For the test below add a small independent random field at each detector on signal trials. At a detector with no access to the random setting this blurs small clues, even if the detector can measure its incoming wave perfectly. The random light costs energy and makes extra flashes. We charge it to the optical forecast.

![Two upper bounds from the same monitor and the effect of a few alarms on the count score.](tenpaths.png)

With two monitor alarms in 20 million comparisons the restricted model's mean score is at most .009313 before instrument bias. The forecast for the ordinary optical experiment is .012302. At four alarms the proposed rejection cutoff already exceeds that forecast. **This design requires exceptionally low background and a trusted optical comparison.** A route that changes only when the ten paths are driven together can make the monitor perfectly dark while giving the active detectors the whole answer.

## A distinction between three kinds of change

Fix the state of the source, detectors and any shared information before choosing a group. At one detector write down its ten flash probabilities, each averaged over its fresh private randomness. In [92T](partnerclue.md) we bounded the largest spread allowed at *every* station and prior state. Here measure average spreads, allowing a few launches with large changes.

| Limit on conditional responses | Smallest allowance reproducing all ideal active patterns |
|---|---:|
| Largest range anywhere, [92T](partnerclue.md) | 17.2673 percentage points |
| Average of the ten-entry range over sites and prior states | 3.90625 percentage points |
| Average absolute difference over the 45 pairs, sites and prior states | 0.89286 percentage points |

Each row optimizes a different cost. The ideal benchmark in the table has no background or added field. Those are included below in the proposed experiment. None of these numbers is a difference in the **observed** single-site rates, which can all be identical. The comparison measures an upper bound on a hidden response cost under the added assumptions.

## Proof of the two average costs

Call the second and third quantities $A$ and $B$ in probability units. Assume a uniformly chosen triple, independent of the prior state. Conditional on both, the three remaining local responses are independent. Score the count with $(0,-1,3,-18)$ divided by 21 as in [92Q](threeslips.md), calling this range-one score $Y$. Then
$$
            \mathbb E Y\ \le\ \min\{12A/35,\ 3B/2,\ 1/7\}. \tag{1}
$$

At each site use a single independent uniform random number to realize all ten possible answers by thresholding at their probabilities. This gives the required product law in every actual group. The chance that the column of answers varies is precisely its range. A pair differs with probability equal to the absolute probability difference. This [known binary coupling](tenpaths-protocol.md) reduces the problem to deterministic yes or no tables. For such a table let $k$ columns vary and let $C=\sum_i t_i(10-t_i)/45$, where $t_i$ is the number of yes entries at site $i$. Then $\mathbb E k=6A$ and $\mathbb E C=6B$.

Let $F$ be mean points before dividing by 21, averaged over the twenty groups. We show $F\le(6/5)k$ and $F\le(21/4)C$.

* With $k=0$ the old [list bound](threeslips.md) is zero. With $k\ge3$ use $F\le3$ and $C\ge k/5$.
* With one or two variable columns and $r$ fixed yes sites, optimize each group separately. If it contains $j$ fixed yes and $s$ variable sites, take the largest points among counts $j,\ldots,j+s$. There are $\binom rj\binom ks\binom{6-r-k}{3-j-s}$ such groups. For $k=1$ the twenty-group means, in order of increasing $r=0,\ldots,5$, are $0,.3,1.2,1.2,-1.2,-7.5$ as upper bounds allowing a declared variable column to be constant. For $k=2$ they are $.6,1.35,2.3,1.95,-1.2$. In particular $F\le1.2k$.
* For the pair cost, if any variable column has at least two of each answer, it contributes at least $16/45$ to $C$. For $k=1$ this covers 1.2. With two variable columns the other adds at least $9/45$, covering 2.3 after multiplication by $21/4$. Otherwise each variable column has just one exceptional entry. Replace each by its majority answer. The resulting table has nonpositive mean, and undoing each change can improve the sum by at most 21 points. Thus $F\le21k/20=(21/4)C$.

Averaging and dividing by 21 proves (1). In the ideal optical example $\mathbb E Y=3/224$. Therefore $A\ge5/128$ and $B\ge1/112$. Here are [separate exact constructions](tenpaths-data.csv). Start with all silent, two fixed yes sites, or two fixed yes plus a variable site. Choose the identities uniformly in advance.

| Cost minimized | Silent | Two fixed | Two fixed and a variable | When the variable says yes |
|---|---:|---:|---:|---|
| Range $A$ | 53/128 | 45/128 | 30/128 | Exactly one fixed yes is present |
| Pair $B$ | 13/28 | 15/56 | 15/56 | Fewer than two fixed yes sites are present |

For the range strategy the variable component has six singles, ten doubles and four blanks in twenty groups. For the pair strategy it changes precisely the one forbidden triple of a three-yes list to a double. Both mixtures give $(17,9,6,0)/32$, and symmetry gives the full pattern law. The two optima differ. A rare all-or-nothing change can be cheaper on average than spreading a smaller change over every launch.

## What the monitor bounds

At fixed prior state, let $v_j$ be the complete classical wave at the chosen active site for its $j$th partner pair, after calibrated transmission and before adding random light. Squared norm is energy divided by a reference photon energy at a single carrier. Include all accepted temporal, polarization and reference modes in that calibration. For broadband light a separate mode normalization would be needed.

Assume that feeding all ten routes in parallel delivers exactly $v_j/\sqrt{10}$ to the mixer. This is a substantive demand on linearity, phase, isolation, identical path losses and the switching procedure. A change to the source statistics or unrelated calibration replicas would not suffice. For $\bar v=\sum_jv_j/10$ unitarity of the Fourier mixer gives
$$
 D=\tfrac1{10}\sum_j\|v_j-\bar v\|^2,\qquad
 \max_{j,k}\|v_j-v_k\|^2\le20D,\qquad
 \tfrac1{45}\sum_{j<k}\|v_j-v_k\|^2=\tfrac{20}9D .
$$
The first formula subtracts the energy in the common output from the total. The inequality uses the two deviations from the mean and the final identity follows by expanding squares. Opposite deviations with the other eight at the mean attain the diameter bound.

For signal launches add an independent normal displacement of standard deviation $\sigma=.05$ per real component at every active detector. No local side path may carry the displacement, group, or the original wave. At fixed prior state the total variation for two shifted inputs at distance $r$ is $\operatorname{erf}(r/(\sqrt8\,\sigma))$, by [30P](../Absorption/noise.md). Thus for each station the conditional range is bounded by $\operatorname{erf}(\sqrt{2.5D}/\sigma)$. Averaging over pairs first and using concavity in squared distance gives the same bound with argument divided by three for the pair cost.

Require that the raw monitor alarm probability conditional on the fields be at least $1-e^{-\xi D}$ with $\xi=.8$ including monitor loss. This **independent meter calibration** need not hold for arbitrary classical detectors. A merely measured blank rate does not imply it. Write $q$ for unconditional raw alarm probability averaged over prior states and a uniform site. Then
$$
 A\le H_1(q),\quad B\le H_3(q),\qquad
 H_j(q)=\operatorname{erf}\sqrt{c_j[-\log(1-q)]},\quad
 c_j=\frac{2.5}{j^2\xi\sigma^2}.
$$
Indeed, the function increases and is concave when $c_j\ge1$, as here. With $x=-\log(1-q)$ its derivative in $q$ is $\sqrt{c_j/\pi}\,e^{(1-c_j)x}/\sqrt{x}$, decreasing in $x$. Apply Jensen to the conditional alarm probability, taking continuous endpoint values. This also covers rare large waveform errors and saturated monitor responses. No tail bound on source energy was used. The conversion from the monitor to the costs is an upper bound. We do not claim its sharpness as an optical design.

## Identical optical comparison and decision

Randomly interleave two million signal and twenty million monitor trials with independent, identically distributed launches and separate recovery intervals. Use half vacuum and half two photons in one input. Keep every setting, gate, time and active bit, including silence. The monitor checks the ten transfers to one uniform site. In the forecast they coincide, so the orthogonal outputs are empty and the independent **combined** monitor background is $10^{-8}$ per monitor trial. Include missing monitor logs as alarms.

On signal trials split equally among the chosen three, with transmission .75 before displacement, then ideal threshold counters and independent .0001 dark probability per gate. The external random field adds mean energy $2\sigma^2$ in reference units per mode. With $m$ admitted modes at a station, put $h=.9999/(1+2\sigma^2)^m$ and $e=.75/(1+2\sigma^2)$. Ordinary phase-averaged displaced photodetection gives the probability of silence at $j$ specified active sites
$$
              h^j[1+(1-je/3)^2]/2 .
$$
This follows from the [single-mode no-click integral](../Absorption/noise.md) and independent routing. A discrete particle model with the same effective loss and background also matches the signal law. The monitor comparison additionally needs a law of coherent recombination. For one mode the count forecast is $(.524129,.287335,.187587,.000949)$ and mean .0123018. For eight modes it falls to .0070600. Retaining the noise-free score would overstate the separation.

**One prospective decision.** Let $U$ be the one-sided 99.5% Clopper–Pearson upper bound on $q$ from all monitor alarms. Use one for all alarms. Evaluate $L=\min(12H_1(U)/35,3H_3(U)/2,1/7)$. Give a missing signal log the minimum score. Reject the specified wave-response model only for
$$
           \overline Y > L+.0003+\sqrt{\log(200)/(2N_{\rm signal})}.
$$
This spends .005 on the monitor and .005 on the signal by Hoeffding, conditional on all physical premises and a separately justified .0003 adverse mean allowance. Both functions use the same upper confidence limit. The rule makes one decision. The monitor and signal comparison use different settings of the apparatus.

At two alarms or fewer $U\le4.637\times10^{-7}$ and the cutoff is at most .010764. With .0003 subtracted from the forecast, the [joint power lower bound](tenpaths-power.csv) is .99669 using only this event. This calculation uses independence across trials. Summing conservative power across alarm counts gives .99937 at the intended background but only .76735 at $10^{-7}$. The latter is a weaker guarantee, not an upper bound on achieved power. At four alarms the cutoff is .01230210. More modes or more background can erase the design margin. No measured monitor performance is available.

**Broken controls.** [Bypassing the switch during calibration or omitting a mode](tenpaths-monitor.csv) leaves the comparison dark with different signal fields. [Disclosing the random displacement](tenpaths-leaks.csv) allows exact subtraction and label recovery in all tested cases. Independently verify source purity, recovery, loss, phase and mode transfer under parallel drive, absence of alternative paths and the conditional alarm law. A single untested control channel could invalidate the bound.

**Reproduction.** Run `python3 -B LocalExchange/tenpaths.py` in the [pinned environment](README.md#replay). Seed 92021 generates synthetic test fields. The program exhausts 1,022 nonconstant binary columns and their 1,044,484 ordered pairs for each distinct fixed count, reconstructs all eight patterns for every group, propagates the fields by Fourier transformation, checks the two distance identities and inverts the binomial tail. Independent optical enumeration with 8, 16 and 32 radial nodes agrees to $10^{-8}$. [Background variants](tenpaths-background.csv) are sensitivity checks only.

**Decision.** The geometric gain is a way of comparing potential inputs within a single launch, replacing a worst-case bound by an average. The cost is a trusted coherent transfer and a monitor with an assumed physical response. A hidden wave might reveal partner choices outside those modes. Even a successful experiment would only test the specified response model. Neither the size of one transfer nor an extra direction of time follows.
