# 67G · Two meter readings can replace a fixed input

[Index](README.md) · [Prior work and test design](bothlight-protocol.md) · [Program](bothlight.py) · [Data](bothlight-data.csv) · [Checks](bothlight-check.csv) · [Controls](bothlight-control.csv) · [Trials](bothlight-trials.csv) · [Patterns](bothlight-patterns.csv) · [Replay](README.md#replay)

Brighter pulses could pay the bill on the rare occasions a lamp must write twice. [The two-pulse test](twodark.md) failed for this reason when we knew only the mean input. How much can changing the brightness hide?

Suppose the two direct lamps start with a half-unit reserve each. Each success uses one whole unit. Use independent gates, either lamp equally likely, and allow at most one direct signal per gate. Keep the average wave energy at one unit per pulse. **Perfect cancellation is possible up to a reporting probability of $2(\sqrt2-1)$, about 82.84%.** Above that rate the required payments force some energy into the dark output. This is a threshold in the specified wave model, with no special status in quantum mechanics.

![Energy needed at the marked lamps exceeds the perfect-cancellation budget. Above 82.84% the dark energy rises continuously.](bothlight.png)

## Why two measurements suffice

Use the [same three schedules](twodark.md). DD measures two consecutive direct arrivals, M recombines on the first gate and ends, and DM recombines on the second gate after a direct first reading. A fresh downstream decision is made only after the incoming fields are set. Keep all trials. A blank at the first direct gate still leads to a second choice.

In DD, count a half unit for every sole report, plus another half if the same lamp reports alone twice. Call the result $C_{\rm block}$ and its mean $C$. A lamp has at most half a unit available before a gate. Thus it needs at least half from the current wave to pay a mark. For a repeat the same lamp needs at least 1½ from the two waves combined. A double report contributes no credit in its gate and cannot trigger the repeat bonus. The other gate still counts. False signals that cost nothing require an error allowance.

In M and DM, measure **both** outputs. Denote the sum of the two schedules' mean bright energies by $B$, and the corresponding sum of dark energies by $D$. These are in units of the calibrated mark and are unconditional within each schedule. The two sums refer to two pulses in total. The first field has the same law in M and DD and the second has the same law in DM and DD. This remains true with memory of the first direct observation.

**A necessary inequality is**
$$
 C\le \frac{(\sqrt B+\sqrt D)^2}{2}.
$$

To prove it, let $b,d$ be the complex bright and dark amplitudes the balanced mixer would give for a direct input. Inverting the mixer, either incoming arm has energy at most $(\|b\|+\|d\|)^2/2$. Sum on the two gates and average. The two cross terms together involve $\sum_t\mathbb E\|b_t\|\|d_t\|\le\sqrt{BD}$. The energy in the marked arms has to fund the credited amount. The inequality has no upper bound on a single pulse, no alignment assumption and no division by a success probability. Optical energy here means an actual local resource, proportional to the squared norm. An ordinary quantum amplitude need not have that interpretation on each run.

## A sharp frontier for these means

For independent exclusive marks with total success probability $\eta$ and equal destinations, $C=\eta+\eta^2/4$. With $B+D=2$, the right side is $1+\sqrt{D(2-D)}$. Thus the least possible summed dark energy is
$$
 D_{\min}=\begin{cases}
 0 & C\le1,\\
 1-\sqrt{C(2-C)} & 1<C\le2 .
 \end{cases}
$$

Here is an explicit way to attain the bound. Draw the intended direct record in advance independently of the optical choices. Write $w_t=.5$ on a sole report, zero on a blank and $.75$ on each gate of a repeat. By symmetry $\mathbb Ew_t=C/2$. Giving the marked arm $w_t$ on that gate is sufficient, starting with full stores. Two different marked arms have their initial reserves, and a repeated arm retains .25 between gates.

* For $C\le1$ give **each** arm $w_t+(1-C)/2$. Even the faintest required report is funded. The means sum to one per slot, and the aligned equal waves cancel.
* For $C>1$ send $w_t$ to the marked arm and $w_t(2-C)/C$ to its companion. Use the same shape and phase. These give the stated mean and equality in both norm inequalities. At $\eta=1$ the mean dark energy per gate is .0158771, below [67F's fixed-total requirement](twodark.md) of .0334936 for ideal independent reports.

More generally the two-mean inequality is sufficient for matching those sums and the symmetric target direct record in this generous class. For $C>0$ assign hypothetical bright and dark energies $Bw_t/C,Dw_t/C$. Choose their relative sign so the desired arm receives the coherent sum. This gives at least $w_t$ there. Invert the mixer before the setting is known. For $C=0$ choose any inputs realizing the two means and never mark. These constructions need common preparation instructions and programmed payments. They do not reproduce all correlations with the bright reading or derive a material Hamiltonian.

The [independent allocation check](bothlight-check.csv) separates repeats from other reports and optimizes how much companion light each group gets. The direct simulation through a mixer and this numerical minimum agree with the bound within $10^{-7}$. At $\eta=.8$ perfect cancellation works. At $.85$ it already fails, though the least mean dark energy is only .000235 per gate.

## A bounded test for real meters

Unbounded energies can make estimates of a mean unreliable. There is a bounded alternative. For each gate let $B_t,D_t$ be the bright and dark energies. Either arm's energy $u_t$ obeys
$$
 \min(1,u_t)\le .55\min(2,B_t)+5.5\min(1,D_t).
$$
Before clipping, apply $2xy\le .1x^2+10y^2$ to the cross term. If either output clips, the right side is already at least one. Clipping a required income at one still covers a single payment. On a repeat both incomes are at least half and together at least 1½, so the clipped sum also covers 1½. Capping the bright reading at *one* instead fails. For two identical arms of unit energy the right side would be just .55.

For the meter hypothesis, the conditional means of the reported readings, bounded by 2 and 1 respectively, must be at least .95 times the corresponding **true clipped energies** on every admitted waveform and prior apparatus state. This is a strong independent calibration. A measured quantum efficiency on a known photon input does not establish it for arbitrary classical waves. Define $M=(.55\,B_{\rm read}+5.5\,D_{\rm read})/.95$. With equally likely schedules multiply the contribution of each block by three. Credit $C_{\rm block}$ in DD and subtract $M$ in M or DM. Its expected score is at most zero. The loss of information from clipping does not require a bound on the largest pulse.

## Standard calculation, simulation and a failed control

Use independent preparations with number probabilities .005, .99, .005. On direct measurement each photon is equally likely to go to either lamp. For mixing the bright probability per photon is $(1+V)/2$ with $V=.998$ and independent phase noise. Use .97 efficient direct latches, .95 efficient count-resolving mixer readout and independent false-event probability .0001 per channel, merged with direct signals or added once before clipping at the mixer. All channels recover between gates. There are no remote settings or conditional deletions.

Let $G$ be the number generating polynomial, $a=.9999$, $e$ the direct efficiency. The sole probability per side is $p=aG(1-e/2)-a^2G(1-e)$. Thus $C=2p+p^2$. At bright detection probability $h=.95(1+V)/2$ per photon, the expected capped reading is $h\mathbb EN+.0001(1-P(N=2)h^2)$. The dark mean is $1-aG(1-.95(1-V)/2)$. [Independent route enumeration](bothlight-data.csv) agrees to $10^{-10}$.

| Comparison | Mean credit | Sum of monitor charges | Score |
|---|---:|---:|---:|
| Primary | 1.19463 | 1.11117 | .08345 |
| Held-out .95 contrast | 1.19463 | 1.34871 | −.15409 |
| Earlier .90 direct efficiency and .988 contrast, with the current source | 1.09360 | 1.16066 | −.06706 |

The last two designs would fail the test. A setting leak also defeats the reasoning. A source that receives warning can route a whole unit to the chosen direct lamp but equal waves whenever probed. See the [controls](bothlight-control.csv) including random four-component fields over three intensity scales.

[Three million simulated independent blocks](bothlight-trials.csv) give .08409 with standard error .00150, seed 67007. In the [pattern table](bothlight-patterns.csv) choices 0, 1, 2 mean M, DM, DD. Each gate code is twice the first reported number plus the second. M pads the absent gate by zero. The score range has width $3(1.5+6.6/.95)$. With the registered threshold .045 and at most .012 adverse score bias, Hoeffding gives false rejection below $3.9\,10^{-5}$ and miss probability below .00145. These conditional bounds exclude bad calibration. One would need a controlled energy transfer per direct record, independently measured storage, good isolation of the late switch, calibrated meter saturation over all modes, and bounds on sensor noise and recovery. The simulation establishes none of them experimentally.

**Decision.** Two bounded meter readings can replace the fixed energy of each incident wave under the stated response condition. Ordinary optics remains simpler for calculating the record. The geometric result tells us which received energies can fund it. Next ask how the budget changes when the store has to fund a longer sequence.
