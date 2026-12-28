# 32D · A distributional energy budget from recombined waves

[Reader's explanation](budget.md) · [Literature, assumptions and registration](budget-protocol.md) · [Code](budget.py)

## What is assumed to exist before the choice?

For the classical comparison take a random pair $a,b$ of vectors in the same real or complex inner product space of field modes at a specified boundary. Their squared norms are energies in units of an independently calibrated $E_*$. Include the entire integration window, transverse modes and polarization. Align the mode bases and delays with known passive optics. No amplitude, carrier phase, number cutoff, hidden winner distribution or upper brightness bound is needed. For ordinary means assume integrability. The capped test below does not require it.

A setting independent of these fields, chosen after preparation, selects straight-through absorption or the balanced unitary
$$
u=(a+b)/\sqrt2,\qquad v=(a-b)/\sqrt2 .
$$
No basis-dependent feedback into the incoming field is permitted. Calibrate both output energies $B=\|u\|^2$, $D=\|v\|^2$ jointly. On the other setting let $X,Y$ be the nonnegative net gains in the two specified pads after capture and before readout or reset. Let $M$ equal the gain in the sole marked pad, otherwise zero. Define $L=\max(X,Y)$. Let $W\ge0$ upper bound the total energy supplied to receiving pads from outside their own incoming arms on that launch. It must cover any positive shortfalls $(X-\|a\|^2)_++(Y-\|b\|^2)_+$. Count transfer between pads once at its destination, include releases from stores outside the measured pads, and charge electrical work. Distinguish this from net work on the apparatus, which can vanish during cross-feed.

## Field bound

Inverting the mixer gives
$$
\max(\|a\|^2,\|b\|^2)
=\frac{B+D}{2}+|\operatorname{Re}\langle u,v\rangle|
\le R(B,D)=\frac{(\sqrt B+\sqrt D)^2}{2}.
$$
Hence $M\le L\le R+W$ for the common classical preparation. Here $R$ denotes an energy bound in this note only, unrelated to the dimensionless adjustment in the baseline race. Choose $u,v$ collinear with the same or opposite sign to put $R$ in either arm. Equality covers zero fields. The smaller arm can then receive $(\sqrt B-\sqrt D)^2/2$. A relative phase near a quarter turn leaves both arms at half the total instead. No claim about the incoming path follows from relative intensity alone.

For nonzero total energy let $f=\min(B,D)/(B+D)$. The maximum fraction is $1/2+\sqrt{f(1-f)}$. This is the familiar two-path tradeoff after exchanging bases. No arm can exceed the total. With $H=M$ or $L$,
$$
E W\ge [E H-E R]_+\ge
\left[E H-\frac{E B+E D}{2}-\sqrt{E B\,E D}\right]_+ .
$$
The second step loses the joint dependence by Cauchy–Schwarz. A dark-port mean **alone** with no total-energy information cannot bound the dose. Arbitrarily large identical fields still have zero difference. The same total and dark means determine the bright mean by lossless conservation.

## Sharp cost when the only direct quantity retained is the marked gain

The unknown coupling between settings cannot be chosen from the observed trials. Minimize over all such couplings. For a given one, $W\ge(M-R)_+$. The least possible expectation, when only the marginal law of $M$ and the joint law of $(B,D)$ are specified, is
$$
K=\int_0^\infty [\Pr(M>t)-\Pr(R>t)]_+\,dt
=\int_0^1 [Q_M(s)-Q_R(s)]_+\,ds .
$$
This is the [standard one-dimensional transport identity](budget-protocol.md) with a one-sided cost. Indeed, $(M-R)_+$ is the length of the set of thresholds where $M>t\ge R$. For each $t$ that event has probability at least the positive tail difference. The ordered coupling $M=Q_M(U),R=Q_R(U)$ for one uniform $U$ makes both threshold sets upper intervals in $U$, attaining the bound simultaneously. Use generalized inverse CDFs. Atoms cause no problem. Conditional on $R$ draw the remaining output information from its original conditional law. Equivalently start with $(B,D)$ and randomize uniformly within the quantile interval of its atom, if present.

For achievability of this **reduced record**, align the two recombined vectors so the chosen arm has energy $R$, discard any surplus and arrange to supply $(M-R)_+$ if needed. Unmarked energy is unrestricted. This permits a preparation correlated with the local mechanism, a suitable dump and a supplemental reservoir. No extra quantum or classical field preparation constraints, other observables or hard ceilings on assistance are held fixed in this extremization. If only transfer of existing energy is allowed the construction may be impossible on some launches. If $K=0$, the same procedure requires no supplemental energy. For equal mean 1, $M=0,2$ with equal probabilities and $R=1$ surely, the means agree but $K=.5$. [Fifty transport comparisons](budget-check.csv) include this failure.

## Photon benchmark and the full record

One occupied input mode has initial weights $(.02,.97,.01)$ at 0, 1, 2, with vacuum in the other input. Common pre-switch transmission .9 changes the weights to $(.1171,.8748,.0081)$. Each surviving excitation is in the same normalized arm state $(1,e^{i\phi})/\sqrt2$ with $\sin^2(\phi/2)=.005$. Straight-through ideal absorption gives a binomial split at .5. The mixer gives a binomial split at .005. Both follow by expanding the occupied creation mode to power $n$ or taking the symmetric product of the normalized one-particle vector. Measure commuting output number energies in each setting and mark a nonempty pad. $E_*=\hbar\omega$ here. The field inequalities above do not assume this identification.

[Exact law](budget-data.csv) · [Means and coupling costs](budget-model.csv). The sole marked-pad mean is .8829, and $E L=.88695$ after including the 11 direct events. From the other sample $E B=.886545,E D=.004455,E R=.445580595$. The reduced answer is $K=.439344405$. For the full joint pad record a stronger lower bound follows immediately by using the larger gain even on double marks,
$$
E W\ge E L-E R=.441369405 .
$$
This last calculation uses extra observed information. It is separate from the primary bounded decision.

**An exact assisted wave construction.** Sample the recombined energy pair before any setting is chosen. For total $n=B+D$, take real amplitudes $\sqrt B,\pm\sqrt D$ with a fair sign and invert the mixer. Do the following only in the straight-through arrangement.

* For $n=0$ do nothing. For $n=1$, both arms have half. Transfer half to the side selected by the fair sign.
* For $n=2$ and $B=D=1$, one arm already has both units. Leave them there.
* For $n=2$ and $BD=0$, each arm has one. Keep both in place with probability $.5/[(1-.005)^2+.005^2]$. Otherwise transfer one to the side selected by the sign.

The sign is immaterial to inversion when one output is zero and can still be a shared random seed. Each energy pair has the required frequency on both settings. Transfer averages $.8748/2+.0081(.5-2(.005)(.995))=.441369405$. This attains the lower bound without external net energy. [The joint construction](budget-assisted.csv) checks both distributions to $10^{-9}$. Its input is deliberately tailored, including a discrete brightness law and a choice of relative phases. It is only a competitor for these two energy records, with time to exchange energy. Another independently specified input phase law, stricter timing or more switch settings could exclude it. No origin for quantization was derived.

## Instrument and bounded inference

An instrument must select between two complete energy measurements with a trusted common input. Use isolated pads, read their energy differences in joules and convert by fixed $E_*$. Record the two flags independently of the amounts. On alternate launches measure both integrated exit energies, correcting for calibrated losses with conservative **upper** limits. Register the switch and herald before detection. Include all missed, double, clipped and anomalous events. Log both local arrival times, unused feeds, readout work, possible radiation and conducted heat. Separate the pulses by a calibrated recovery time. Verify the switch does not prepare a different input, including through reflections. No space-like timing or particular thermal sensor performance is assumed achieved. This is a proposal, not an experimental result.

Let $H(x)=\min(1,\max(0,x))$. It is increasing and 1-Lipschitz, so $H(M)-H(R)\le W$ regardless of unbounded incident energy. With independent samples use the difference of means. If an error bound $\epsilon=.01$ applies to each integrated energy in reference units, score as follows.

* Direct sample. Take $H(\widehat M-\epsilon)$ on a sole flag and zero otherwise. Only the appropriate pad's lower estimate matters.
* Recombined sample. Take $H(R((\widehat B+\epsilon)_+,(\widehat D+\epsilon)_+))$. In the absence of an upper bound for a saturated or missing output, assign this score one. If direct measurements are unavailable count them as zero. Never substitute a dark click threshold for a complete energy accounting.

These one-sided adjustments cannot inflate the energy inference on valid readings. Saturation of the mathematical score is distinct from a failure of the instrument. The simulated sensors have no hardware saturation. [Cell records](budget-cells.csv) record counts, mean readings and score caps. A residual bias bound .020 in the contrast must cover other failures, cross-calibration, drift, any unaccounted losses and correlations with the switch. For example, a fraction of invalid scores contributes at most that fraction to its own sample's mean. Additional uncharged stored energy would change the hypothesis itself.

Use $n=4096$ independent launches per setting, random order, and reject the stated classical model with $EW\le.10$ for contrast $\widehat G>.20$. For bounded outcomes Hoeffding gives a one-sided tail $\exp(-nt^2)$ for a shift of $t$ in a specified direction. The null size is bounded by $\exp(-4096(.20-.10-.020)^2)<4.13\,10^{-12}$. The nominal expected conservative contrast is .33075416 with uniform meter errors on $[-.01,.01]$. The miss bound is $\exp[-4096(.33075416-.20-.020)^2]<1.52\,10^{-22}$. The reference simulation gave .32357544, hence a one-sided 99% lower confidence limit of $.32357544-.020-\sqrt{\log(100)/4096}=.27004$ on the required mean assistance **within this model**. These conditional bounds are for one fixed statistic. Other readings and alternative constructions are sensitivity checks. [Trial comparison](budget-test.csv) · [Design](budget-design.csv).

## What can defeat the conclusion?

1. **Incomplete collection.** Take $B=1,D=0$ and one pad at .5. A meter collecting only .2 in the bright port gives an apparent .4 excess. A meter that underestimates the dark port can also strongly bias the result because of the square root. Pulse heat, detector bias and escaping phonons must be separately accounted for. A measured response peak is insufficient.
2. **Mixer or source changes.** A 90/10 inverse splitter can put .9 in one arm with the same exit energies. Use the calibrated coefficients in the triangle inequality. A preparation that sends all the power to one pad on direct trials and identical waves on recombination trials invalidates the common distribution. The same concern applies to future-dependent routes. This observation does not establish a physical need for future conditions. [Broken controls](budget-broken.csv).
3. **Different detection law.** A coherent state with mean .891 after loss has independent Poisson counts at the exits of each setting. Its sole-pad mean is $.891 e^{-.891/2}=.570689$. The recombined wave cap evaluated on those **energy readouts** averages .448630. The [positive raw excess](budget-coherent.csv) occurs even for light classical in the optical coherent-state-mixture sense. Quantized absorption of a coherent state does not supply fixed classical field energies for both choices of measurement. Under the primary bounded score and errors this control's predicted contrast is only .00383. A test of continuous local delivery differs from a test of the nonclassicality of a source.
4. **No useful interference.** At dark fraction .5 the bound using only means becomes zero. The distributional version can retain power because a surviving single quantum still gives only one exit energy on each launch. A dark fringe is therefore unnecessary if both energies are observed per trial. This dependence tests a physical assumption about what a meter reads. [Parameter scan](budget-scan.csv).

## Numerical checks and limits

[Field checks](budget-fields.csv) vary complex vectors in dimensions 1, 2, 8 and held-out 3, including the zero and equal-arm cases. The photon calculation compares symmetric tensor amplitudes against binomial probabilities to $10^{-9}$. The independent transportation LP uses no ordering assumption and matches ordered quantiles and threshold integrals to $10^{-7}$. Numerical quadrature uses the square substitution on the two independent uniform errors to regularize square roots at zero. [Orders 8, 16, 32](budget-quad.csv) compare deterministic errors separately from sampling. The coherent count tail per port beyond 20 is below $10^{-18}$, with no photon-number cutoff for the classical inequality. All eight bounded sample means fell inside simultaneous 99% Hoeffding checks. Seeds 3204000–1. No claim of empirical significance follows from executing this simulation.

**Balance sheet.** A pair of energies eliminates all the phase coordinates from an upper bound. The quantum prediction uses a state, two unitary matrices and a discrete readout. The classical exclusion uses a common switch-independent field, loss calibration and local energy accounting. It allows the choice of a winner to use the whole hidden history. Changing the distance to be minimized cannot increase the energy of that arm. Allowing energy transport, a different preparation or a discrete exchange law can change the conclusion. No universal energy scale has emerged.
