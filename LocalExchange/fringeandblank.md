# 77K · What a fringe costs in an ordinary wave model

[Index](README.md) · [Prior work and test design](fringeandblank-protocol.md) · [Program](fringeandblank.py) · [Data](fringeandblank-data.csv) · [Hull](fringeandblank-grid.csv) · [Checks](fringeandblank-checks.csv) · [Samples](fringeandblank-samples.csv) · [Trials](fringeandblank-trials.csv) · [Replay](README.md#replay)

**A fringe costs something in a conventional wave model.** If reversing one path changes the flash rate by 80 percentage points, the two paths together must have at least a 30.55% chance of producing two signal detections with separate idealized readers. This bound even allows the brightness of either wave to change on every gate. A photon delocalized over the two arms can give the same change with zero simultaneous signal detections.

We can measure both quantities with **one** binary detector by randomly changing what reaches it. The first four settings keep the paths distinguishable. The last two deliberately let them interfere. Where [77J](blankchoice.md) treated interference as a source of error, here we control and measure it.

![A coherent pulse sits near the upper edge of the classical region. A photon with stable relative phase is outside. Losing its phase puts it inside at the origin.](fringeandblank.png)

**One classical alternative passes the photon test exactly.** Change the probability of a click from the Poisson formula to a straight line, capped at one. With a fixed total illumination of .8 and equal, aligned waves, all six rates agree with the predictions for one photon at 80% efficiency. This is a detector assumption we can try to test. There is no inference against every classical theory.

## Six settings, two numbers

Use one clocked gate per launch. In the first four settings route neither arm, either arm alone, or both arms in orthogonal modes to the counter. In two more settings combine the original fields at a balanced mixer and read a single output, once with the reference phase and once with a sign reversal. Dump the unused output. The phase choices refer to different scheduled launches. Let $r$ denote the unconditional probability of at least one click for the indicated setting.

$$
C=r_{10}+r_{01}-r_{00}-r_{11},\qquad D=r_+-r_-.
$$

$D$ is an **absolute difference**, with no normalization by brightness. $C$ is the overlap inferred from the four switch rates. Under the independent detection law in [77J](blankchoice.md), it is the two-reader signal coincidence probability times the probability of no dark event. We do not subdivide a single observed click or discard empty gates.

For classical fields with Poisson conversion and matched sensitivity,
$$
\boxed{0\le C\le1,\qquad |D|\le 2\sqrt C-C.}
$$
Equivalently $C\ge(1-\sqrt{1-|D|})^2$. At $|D|=.8$ this is .30557 to five decimals. With no dark events the boundary is attainable for every $C<1$. A known common dark probability $d<1$ rescales **both** axes by $1-d$. The displayed bound is conservative without dark subtraction.

### Assumptions and proof

Represent the two incoming fields by complex vectors $a,b$ in a common space of temporal, spatial and polarization modes, after fixed effective losses. They may be correlated arbitrarily. Set $x=\|a\|^2,y=\|b\|^2$ in dimensionless mean detected photoelectrons, $t=(x+y)/2$ and $z=|\operatorname{Re}\langle a,b\rangle|$. The fields and detector state precede the fresh setting choice. The effective coupling in the mixer must agree with the switch calibration. The two measured intensities after interference are $t\pm\operatorname{Re}\langle a,b\rangle$. In particular $0\le z\le\sqrt{xy}\le t$.

First take one pair of fields and no dark events. For input intensity $u$, the silence probability is $e^{-u}$. Thus
$$
c=(1-e^{-x})(1-e^{-y}),\qquad
|\Delta|=e^{-t}(e^z-e^{-z}).
$$
Write $h=e^{-t}(e^z-1)$. The essential geometric step is again Cauchy–Schwarz, now on the positive powers of the wave sizes.
$$
e^z-1\le\sum_{j\ge1}\frac{x^{j/2}y^{j/2}}{j!}
\le\sqrt{(e^x-1)(e^y-1)}.
$$
Hence $0\le h\le\sqrt c$. Also $h\le1-e^{-z}$ since $t\ge z$. It follows that
$$
|\Delta|=h(1+e^{-z})\le h(2-h)\le2\sqrt c-c .
$$
The last step uses monotonicity on $0\le h\le1$. Average over any ensemble using the triangle inequality and concavity of $2\sqrt c-c$. A setting-independent dark event is a mixture with a trial that always clicks, at $(0,0)$. The same argument covers correlated fluctuations of this probability and the incident intensities, conditional on the past. No finite mean brightness or weak-field expansion is needed.

Set $a=b$, $x=y=-\log(1-\sqrt C)$ to reach the upper boundary, and reverse one sign to reach the lower one. Mixing those two realizations fills the interval between. The edge at $C=1$ requires the infinite-brightness limit. At $C=0$ a classical pair has at least one arm empty almost surely under this response, and the sign cannot matter.

### How much is already known?

On the saturating family of aligned equal arms, even with a random common strength, write $P_h,P_f$ for silence at half and full power after dark correction. Then $D=1-P_f$ and $C=1-2P_h+P_f$. The bound reduces **exactly** to $P_h^2\le P_f$, the [published two-setting test, Eq. (22)](https://arxiv.org/pdf/2601.13869#page=4). Prefer the two-setting test if the task is simply to exclude a Poisson mixture from one adjustable beam. It can also test a dephased single excitation. Our question uses the two original arms, allows arbitrary strength correlations and asks how much simultaneous signal the observed fringe requires.

Alternating strong light between arms gives no overlap despite positive average illumination in both, defeating an inference from the two individual rates alone. Its phase contrast vanishes. The full comparison belongs to the established [convex witness framework](fringeandblank-protocol.md). We make no priority claim.

## Same apparatus in quantum optics

A coherent field has exactly the Poisson prediction. Mixtures of coherent fields fill the region above. For $(|10\rangle+|01\rangle)/\sqrt2$, at matched efficiency $\eta$, Born probabilities before dark events are $(0,\eta/2,\eta/2,\eta,\eta,0)$ in the order blank, left, right, both, plus, minus. A vacuum admixture simply reduces $\eta$ by its survival factor. At $\eta=.8,d=.01$ the measured rates are $(.01,.406,.406,.802,.802,.01)$. Thus $(C,D)=(0,.792)$.

The incoherent 50/50 mixture has $(C,D)=(0,0)$. A photon in each input instead gives $((1-d)\eta^2,0)$, with bunching at the balanced mixer for indistinguishable photons. The [examples](fringeandblank-data.csv) include a coherent pulse with the same mean detected number .8 as the first example. That pulse gives $(.10760,.54516)$ at the same dark rate.

The wave counterexample uses $r(u)=\min(u,1)$ on the six intensities $(0,.4,.4,.8,.8,0)$ and the same independent dark process. More generally the linear rule on the unit interval copies the one-output probabilities for **all** passive analyzer orientations on a normalized single wave. This supplies no consistent prescription for simultaneous records from independent readers. Even a genuine Poisson counter can give a false positive if the mixer receives twice the effective sensitivity of the switch measurements. The [broken controls](fringeandblank-data.csv) show both effects.

## A fixed test with no fitted fringe

Use the tangent at $C=.16$. Its inequality is $D-1.5C\le.4$. Choose any of the four switch settings with probability $3/16$ each and either interference setting with probability $1/8$ each. Count success on a click for blank, both and plus, and on silence for left alone, right alone and minus. A missing record is scored as silence. Thus the mean success is
$$
p=\tfrac12+(D-1.5C)/8\le.55 .
$$

* Randomize after preparation and freeze the phase and sign using separate probes. Match coupling and loss by injecting each arm independently into both routes, then both arms at known phase and randomized phase. Test the intensity response over the accessible range, including saturation, and bound any out-of-range probability. Test the dark rate, switch leakage, trigger jitter, recovery after bright pulses and mode overlap independently. Use one fixed window including both arrival times, a locked guard interval beyond recovery and no postselection. The raw overlap estimates same-gate signal coincidences under the specified law. Check this separately with two counters when available.
* For one predeclared decision allow total conditional success bias .004 with joint calibration risk .001. Include all gain, phase, timing, missing-record and setting errors once. This gives null ceiling .554. At effective single-excitation probability .8 after loss, dark probability at most .01 and at most .01 arbitrary contamination replacing otherwise good trials, the conservative lower probability is $.99(.5+.99\cdot.8/8)-.004=.58901$. Bound multiphoton contamination independently per gate. Include vacuum once in the effective probability. For a memory-dependent experiment these guarantees must hold conditionally on the past.
* At 18,000 scheduled gates reject the calibrated classical Poisson comparison at **10,179 successes**. By [conditional binomial domination](blankchoice.md) the worst sampling tail is .0009713 rounded up. Adding calibration failure gives less than .002. At the stipulated alternative the miss probability before calibration failure is below $7.7\times10^{-11}$. These are [design calculations](fringeandblank-trials.csv), with 100,000 simulated batches per case. No laboratory data. No scanning for a favorable phase, tangent or stopping time.

A violation is evidence against an ordinary classical field **with the stated conversion and matching assumptions**. A null result alone could reflect phase loss. Standard quantum theory predicts the entire contrast for its stated preparations. The geometry has simplified an inequality. It has supplied neither a law of detection nor a universal action unit.

## Reproduction

Run **python3 LocalExchange/fringeandblank.py** with seed 77011 and the [replay environment](README.md#replay). [Numerical hulls](fringeandblank-grid.csv) use direct amplitudes, nine phases, and the two limiting bright points. The maximum discrepancy on 1,001 evaluation points drops from .0303 to .000074 or less. [Random ensembles](fringeandblank-samples.csv) vary mode count, dark probability and number of mixture components. [Independent number sums](fringeandblank-checks.csv) refine each Poisson cutoff from 4 to 64 with final error below $10^{-8}$. All field samples and grid points are computational checks.
