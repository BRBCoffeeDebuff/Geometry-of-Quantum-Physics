# 73G · A short window on the outgoing wave

[Index](README.md) · [Prior work and test design](movinggate-protocol.md) · [Program](movinggate.py) · [Data](movinggate-data.csv) · [Quadrature](movinggate-steps.csv) · [Direct propagation](movinggate-checks.csv) · [Controls](movinggate-cases.csv) · [Power](movinggate-power.csv) · [Trials](movinggate-trials.csv) · [Replay](README.md#replay)

**Divide a recording into four equal pieces. After the outgoing wave is committed, choose just one piece at random and count whether anything reaches a detector.** With an 80% efficient detector, one photon anywhere in the recording has a 20% chance of being seen. More photons cannot lower that chance, even if the photons share the same time slot. If only 2% of trials give a click, at least 90% of the outgoing fields were in the vacuum under this model.

That is enough for the [two-rate experiment](blankmode.md). With 93% acceptance by the separate write meter, we still predict at least **74.7%** joint returns before calibration and sampling errors. We no longer need to watch all four parts of each outgoing wave. We do need assurance that the four parts cover every relevant mode.

![Left, a fixed quarter of a periodic recording becomes almost blind to some combinations of frequencies. Choosing a random quarter protects the full one-photon space. Right, short gates require more trials to constrain the return.](movinggate.png)

A clock with no known last arrival is a different problem. No random choice of finite expected listening time can give a uniform guarantee on the whole time line. A pulse can come too late. This is a limitation of the proposed inference even with a perfect clock.

## The exact coverage needed

Use the [73F setup](blankmode.md) with the entire discarded system a bosonic field P on a one-particle Hilbert space H. Replace it by its vacuum. Let $a=\langle0|G|0\rangle$ be its vacuum population for the uniform input mixture. The gate operates in the calibration arm **instead of** the write detector. It is independent of the state and there is one setting j for the entire launch. For that setting, let $0\le L_j\le I$ be the one-photon click effect, including all modeled passive losses. Assume ideal threshold counting after the passive optical map with empty auxiliary inputs. Multi-photon blindness or a bypass around the assumed coupling would change this premise.

Let c be the pooled click probability and define
$$
 \lambda=\inf_{\|u\|=1}\langle u|\mathbb E_j L_j|u\rangle .
$$
Then
$$
 c\ge\lambda(1-a),\qquad
 a\ge\max(0,1-c/\lambda)\quad(\lambda>0).
$$
This is the best possible uniform coefficient. It is a property of **one-photon coverage**. It does not require a dimension bound, commuting effects, incoherent pulses or an upper bound on the number of photons.

**Proof.** In sector $n\ge1$ the silence effect is $(I-L_j)^{\otimes n}$ restricted to symmetric vectors, by [the standard passive detection formula](movinggate-protocol.md). Equivalently embed a single photon into the observed and lost spaces by $u\mapsto\sqrt{L_j}u\oplus\sqrt{I-L_j}u$. Projecting the n-fold isometry onto all photons lost gives the formula, also on separable spaces. Since $0\le I-L_j\le I$,
$$
 I-(I-L_j)^{\otimes n}\ \ge\ L_j\otimes I^{\otimes(n-1)} .
$$
Use this as a quadratic-form inequality on symmetric vectors. Average over j and sum the nonvacuum sectors. The effects preserve photon number, so cross-sector coherences contribute zero. The one-photon sector approaches the infimum, and mixing with vacuum gives equality or arbitrarily close agreement at any nonvacuum weight. If $\lambda=0$, a nonempty field can have arbitrarily small click probability. Exact zero may demand a true blind mode.

**A common mistake.** For two photons in one bin, one shared quarter gate gives $[1-(1-.8)^2]/4=.24$. Two photons in different bins give .40. Averaging first and then taking a tensor power predicts .36 for both. These three procedures are inequivalent. A coherent pulse with known bin intensities $I_j$ in mean photon units gives the conventional average of $1-\exp(-.8 I_j)$ over bins. A classical field of arbitrarily small nonzero intensity has no corresponding lower click probability. The field vacuum assumption and photon counter model enter explicitly.

## Finite boundary versus open time

Suppose all one-photon modes are mapped **isometrically** into a known recording space, possibly with polarization and other internal channels. Let $P_j$ resolve the identity there on four disjoint intervals and V be the map. For calibrated efficiency $\eta$ take $L_j=\eta V^\dagger P_j V$. Uniform selection gives $\mathbb E L_j=\eta I/4$ exactly. A lower efficiency bound suffices. The same applies to uniform translations of a gate of fractional duration f around a clock circle, with $\lambda=\eta f$. One needs a complete record over a period or a known recording frame. A periodic phase alone cannot fold an unknown number of delayed pulses into it.

In the example with period normalized to one and d consecutive harmonics, a centered fixed quarter has matrix entries $.2\,\mathrm{sinc}((k-l)/4)$ using $\mathrm{sinc}(x)=\sin(\pi x)/(\pi x)$. Its least eigenvalue is positive for finite d because no nonzero trigonometric polynomial vanishes on an interval. It tends to zero. For example the normalized powers of $1-e^{2\pi i t}$ concentrate at $t=1/2$ away from the gate. Their squared mass inside tends to zero exponentially by comparison with any small neighborhood of $1/2$. Adding a positive carrier changes no intensity. On the full recording space the worst coverage of any random gate with mean fraction f is at most $\eta f$ by testing a constant intensity wave. Uniform coverage attains that optimum.

On the line let $w(t)=\Pr(t\text{ is watched})$. Finite expected watching time implies $\int w<\infty$ by Tonelli. For any normalized pulse u, the averaged capture of $u(t-b)$ is at most
$$
 g(b)=\int w(t)|u(t-b)|^2\,dt,\qquad \int g(b)\,db=\int w(t)\,dt .
$$
Hence there are arbitrarily late shifts with capture approaching zero. Translations keep the same spectrum, so finite bandwidth by itself cannot rescue a positive lower bound. Two orthogonal polarizations can carry a whole label at those delays. A bypass mode gives an exact counterexample. This argument concerns time gates with unrestricted delays. Propagation that actively stores and releases the pulse in a fixed frame is extra apparatus.

## Checks and proposed measurement

The [frequency table](movinggate-data.csv) uses 78-digit eigensolutions. The fixed minimum falls from .2 at one tone to $2.22\times10^{-10}$ at eight and about $1.47\times10^{-32}$ at 24. Negative double-precision estimates beginning at 16 in this scan are roundoff. [Midpoint quadrature](movinggate-steps.csv) at 24 tones reduces operator error from .0102 at 16 points to $1.44\times10^{-7}$ at 4,096 points. This accuracy cannot resolve the smallest eigenvalue. The analytic matrix supplies the plotted result. [Explicit four-output propagation](movinggate-checks.csv) through four photons agrees with the silence calculation within $3\times10^{-15}$ and includes noncommuting settings. [Occupation and delay controls](movinggate-cases.csv) include a hidden mode and a source informed of the selected window. Both defeat the naive guarantee.

For a proposed implementation, independently measure the whole optical transfer and the efficiency floor on the admitted mode space. Test timing edges, polarizations, out-of-band loss, dead time, the randomizer and any leakage of its setting back to the source. Samples of convenient waveforms cannot by themselves certify an infinite-dimensional floor. Monitor dark rates with blocked inputs. Extra clicks alone weaken the bound, but saturation that prevents real clicks needs a missed-event allowance. Include every launch.

Use three independent arms and one-sided exact binomial limits at $.001/3$ each. Increase the click upper limit by .0005, decrease the acceptance lower limit by .002 and increase the return upper limit by .003, clipping probabilities. Insert $\lambda=.78/4$ and use $a_L=\max(0,1-c_U/\lambda)$. Reject when $F_U<a_L\max(0,a_L+p_L-1)$. These budgets are assumptions. Uncertain calibration needs a separate allocation. A failure challenges the combination of coverage, storage, inverse and readout. Joint probability counts failure of either stage as zero.

In the [simulated 100,000 launches per arm](movinggate-trials.csv), 2,041 clicks and 92,954 acceptances give $a_L=.88474$ and a return floor .71619. The intact interaction returned the pair 74,739 times. A detached copy gave 37,415 returns and upper limit .38238 rounded up. Reversal rates use the independent [73F model](blankmode-data.csv) with the residual in one photon. No physical data were collected.

[Precision estimates](movinggate-power.csv) use the .9995 upper quantile for calibration clicks and .0005 lower quantile for acceptance under adverse biases, then multiply the sufficient independent return probability by .999. For the detached copy the first tested sizes guaranteeing over .998 power are 1,000 per arm for the full frame, 2,000 for a quarter and 10,000 for a sixteenth. The design assumes nominal .80 detection for these power examples and allows .78 in the inference. Choose one design and size before data collection. The grids, two simulated sizes and intact and detached examples are sensitivity checks. Repeated formal comparisons would require splitting the error budget. Run the [program](movinggate.py) with seed 73007 and the [recorded environment](README.md#replay).

**Decision.** A short random sample works under a complete boundary recording assumption. We have replaced a simultaneous full measurement by a requirement on average coverage. Conventional quantum optics already predicts this. That simplification supplies neither an irreversible outcome nor an argument that a real boundary contains the whole physical state.
