# 73R · The same flashes can hide different amounts

[Index](README.md) · [Prior work and test design](equalclick-protocol.md) · [Program](equalclick.py) · [Data](equalclick-data.csv) · [Exact margins](equalclick-rational.csv) · [Patterns](equalclick-patterns.csv) · [Power](equalclick-alarm.csv) · [Trials](equalclick-trials.csv) · [Replay](README.md#replay)

**One lamp flashes by itself on 20.4256% of direct trials. How much did it absorb on those trials?** In one simulated source it takes in an average of 1.03008 photons. In a second source the average is 4.94648. Both give exactly the same probabilities for every combination of lamps in the [three settings](onebright.md). We can make the second average as large as we like.

The trick is to put one big pulse in a hundred thousand launches, aimed entirely at the first signal detector. When a lamp is already on it cannot report extra light. Adjusting four probabilities for dim pulses hides even the small changes in the interference checks. A meter that actually measures the absorbed energy can separate the examples.

![Every combination of on and off lamps has identical probability across a family of sources. The mean number absorbed during sole registrations can nevertheless increase without limit.](equalclick.png)

These sources also pass a substantial part of the previous test. Their common record certifies **at least 68.346%** weight in the specified one-photon subspace at the population level. Certifying a high fraction of good launches and establishing the mean amount taken up in one kind of record are different tasks.

## Fix the apparatus and the meaning of action

At one angular frequency $\omega>0$, take the [73Q](onebright.md) path order bypass, first signal, second signal. Record **all three** on/off outputs in each setting, with reset between launches and the entire pulse in one gate. Each photon independently reaches an ideal absorbing counter after .80 efficient transmission. Any positive number absorbed by a counter gives one mark. There are no backgrounds or dead gates in the identity. On a direct launch write F for a sole first-signal flash and K for the number absorbed there. Assume that each absorbed photon delivers $\hbar\omega$ to the absorber. The action associated with the optical energy received before amplification is then $K\hbar$. This assumption grants the conventional scale in advance. The detector's later powered output is a separate variable.

The sources mix one photon in the matched three-path mode with probability .70 and a component localized in the first signal path with **unnormalized** number generating function
$$
 G(t)=.291+.003(t+t^2+t^3).
$$
Its mass is .30. The localized component can include vacuum. This is a source at the analyzer input, as allowed in 73Q. It need not have come through a trusted upstream splitter.

### A finite list of questions to ask the source

Each pattern is fixed by the probabilities that specified subsets of counters are silent, via inclusion–exclusion. On n photons in one input mode with single-photon output probabilities $p_a$, the silence probability on subset S is $(1-.8\sum_{a\in S}p_a)^n$ by the passive multinomial law. Thus this component enters the entire table through values of G at just four arguments.

* Direct and second comparison leave this mode in one output. They probe 1 and $1/5$.
* In the first comparison the two populated outputs have probabilities $10/17$ and $7/17$. The additional arguments are $9/17$ and $57/85$.

The other component is identical throughout. For reference, these are the [full pattern data](equalclick-patterns.csv) summed by multiplicity.

| Setting | Silent | One detector | Two or more |
|---|---:|---:|---:|
| Direct | .431744 | .568256 | 0 |
| Compare first | .431744 | .5656517093 | .0026042907 |
| Compare second | .431744 | .568256 | 0 |

### Exact equality for arbitrarily large pulses

Let Z be the four arguments above. Let $L_z(t)=\prod_{y\in Z,\ y\ne z}(t-y)/(z-y)$ and $P_N(t)=\sum_{z\in Z} z^N L_z(t)$. For any integer $N\ge4$ take
$$
 G_N(t)=G(t)+10^{-5}\big(t^N-P_N(t)\big).
$$
The two functions agree at every measured argument, including normalization. This property is exact for every N. For each power j from zero to three the coefficient removed has magnitude at most $10^{-5}\sum_z |[t^j]L_z|$. The [exact rational margins](equalclick-rational.csv) after this worst-case removal are all positive, with the smallest $477/448000$. Thus every member is a physical mixture with finite power. No infinite pulse is needed.

On F the measured occurrence is fixed at
$$
 p_F=.70(.35)(.80)+G_N(1)-G_N(.20)=.204256 .
$$
Every absorption at the first detector on these direct trials occurs without a mark elsewhere. Consequently
$$
 \mathbb E[K\mid F]=
 \frac{.80\big(.70(.35)+G_N'(1)\big)}{p_F}.
$$
The derivative of $P_N$ at 1 stays bounded while the derivative of $t^N$ there is N. The incident mean $.70+G_N'(1)$ and the mean on F both diverge. Because the F probability is positive and fixed, the same example defeats an upper bound on absorbed number per launch and per launch with any click. No fixed upper action per individual F event follows either.

The population equality also means the full record of any number of independent launches has the same distribution. Adaptive choice from these settings based only on earlier records cannot distinguish the sources. Changing detector efficiency to .65 distinguishes this particular family, though the differences in [the table](equalclick-data.csv) are below one part per million. Adding a finite list of other passive settings adds only finitely many arguments for single-mode inputs. Starting with positive weights on enough low occupations repeats the construction with a sufficiently small fixed tail. A redesigned family may be needed.

### When the obstruction holds

There is a useful general rule for a fixed input direction and finitely many strictly interior silence arguments $0<z_i<1$, all distinct. Put $v_n=(z_1^n,\ldots,z_m^n)$. For a **feasible exact** vector y of measured averages, there are two cases.

1. At an interior point of the closed convex hull of the $v_n$, the compatible mean number is unbounded. The hull is full dimensional by the Vandermonde determinant for $n=0,\ldots,m$. Its interior is in the ordinary convex hull, as seen by taking a small surrounding simplex and approximating its vertices by finite mixtures. The points $v_N$ are bounded. A small fixed $\epsilon>0$ makes $(y-\epsilon v_N)/(1-\epsilon)$ interior for every N. Thus a fixed mass at arbitrarily large N is possible.
2. A boundary point lies on a supporting plane. Every representing distribution is supported where a nonzero affine combination of the sequences $1,z_i^n$ vanishes. For large n the first nonvanishing term in order of decreasing base dominates. There are only finitely many integer zeros. The occupation is therefore bounded in this restricted source family.

A zero argument would measure vacuum mass separately. One can fix that mass and apply the positive-argument rule to the remaining distribution shifted by one, if nonempty. This dichotomy does not classify arbitrary multimode sources. For the full [73Q exact zero-cost case](onebright.md) there is already a rigorous bound of one under its hypotheses. An arbitrarily small nonzero error allowance around such a record admits rare localized pulses. [Prior work](equalclick-protocol.md) already contains the general moment method and high-number warning.

## Independent checks and a meter that distinguishes two sources

The [program](equalclick.py) checks the interpolation with exact fractions through N=4096. Separately it rotates single-photon amplitudes and repeatedly updates an eight-state fired-detector mask with the per-photon detection probabilities. This does not use the generating-function inversion. All tested pattern discrepancies through $10^9$ photons are below $10^{-9}$. Tiny powers at large N underflow in floating point. The polynomial identity is the proof there. Moving the same rare mass from vacuum without compensation changes observable probabilities.

To compare the baseline with $N=256$, add an energy-sensitive reading of the **same absorber** before powered amplification. On direct trials flag F with energy at least four quanta, assuming calibrated discrimination between three and four. Do not split off another copy of the signal. The baseline has no such events. The second source has rate $10^{-5}\Pr\{\mathrm{Binomial}(256,.80)\ge4\}$, essentially $10^{-5}$. Verify response with independently calibrated energy pulses, including the bright range, pileup, heating, recovery and background. A change to the absorption law requires redoing the comparison. A meter that saturates below the threshold cannot implement it.

Require false flags at most $2\times10^{-7}$ per launch and sensitivity at least .90. At two million independent direct launches, rejecting the baseline on five or more flags has [size at most .00006125 and power at least .99991](equalclick-alarm.csv). The [simulated run](equalclick-trials.csv) gave zero and 26 flags respectively. The 100,000 diagnostic was inconclusive. Misses and non-F records stay in the sample. This tests only those source and detector assumptions. One additional finite alarm cannot give a distribution-free upper energy bound. A true upper certificate needs a tail constraint, a suitably unbounded measurement with statistical controls, or a change in the physical event being scored.

**Decision.** Reject the inference of a fixed deposit from the full click and path table. Even giving the model the conventional optical energy step leaves the mean per sole flash undetermined. A classical wave with a saturating indicator also illustrates the loss of information, although independent Poisson counting of coherent waves cannot attain this high one-photon certificate. Next test a physical split of the registered mode into two monitored parts. Keep every coincidence in the cost of bounding the deposit.
