# 81O · How often can the dial stop in the middle?

[Index](README.md) · [Prior work and test design](pursemeter-protocol.md) · [Program](pursemeter.py) · [Data](pursemeter-data.csv) · [Effects](pursemeter-effects.csv) · [Optimization](pursemeter-grid.csv) · [Controls](pursemeter-controls.csv) · [Trials](pursemeter-trials.csv) · [Replay](README.md#replay)

Imagine that the pulse is worth exactly one token and the detector is allowed to write decimals. On its two calibration inputs the dial should read **one** and **zero** on average. If this works perfectly, it has no freedom to fluctuate at either end. Now secretly mix equal numbers of these inputs. Every reading is at an end. In the usual qubit description an equal mix of two opposite balanced waves gives exactly the same input to the meter. Neither of them can ever produce a decimal in the middle.

That leaves a sharp practical question. **How many middle readings can a slightly imperfect device give on one balanced wave?** If the two mean pole errors average 5%, readings from one quarter to three quarters inclusive can occur at most **25⅓%** of the time. A four-value meter reaches that number. The two balanced waves need not have the same distribution.

![Maximum rates of intermediate values for three bands and one four-value meter that saturates the quarter-band bound](pursemeter.png)

## What is being measured

The incoming system is one two-level system with poles $|+\rangle,|-\rangle$. There is one fixed apparatus including any initially independent auxiliaries. No preparation label, second copy, state-specific protection or retained runs only. Its record includes $0\le Q\le1$ available to an observer. This could be a proposed programmed fraction at one pad, with $1-Q$ at the other. Count a missing readout as unknown in this range for a bound on the latent meter, or use a prespecified replacement to test the resulting recorded variable. A thresholded click does not measure a fractional deposit.

Under ordinary quantum mechanics there is a positive operator measure $E$ with $P_\rho(dq)=\mathrm{tr}[\rho E(dq)]$ and total $I$. Equivalently require affine probabilities for every bin on the entire Bloch ball. A bounded affine probability has the form $b+\mathbf v\cdot\mathbf r$ with $0\le b\pm|\mathbf v|\le1$, hence effect $bI+\mathbf v\cdot\boldsymbol\sigma$. Additivity follows by testing all states. This equivalence already assumes an experimentally substantial geometry of mixtures.

## Exact and noisy results

Write $\mu_\pm=\mathbb E_\pm Q$, $d=(1-\mu_++\mu_-)/2$, $C=\mu_+-\mu_-=1-2d$. Swap the names of the poles if necessary in the theoretical statement so $0\le d\le1/2$. For a test fix the names in advance. With $d=0$ the mean operator $A=\int q E(dq)$ has diagonal $(1,0)$ and lies between zero and identity. Positivity forces zero off-diagonal. All interior outcomes together have zero trace and therefore zero effect. Thus $P_\rho(Q=1)=\rho_{++}$ and this exhausts the law together with $P_\rho(Q=0)=\rho_{--}$. Even if the final sign is a different binary output, exact sign calibration on the same trials forces agreement. The effect for a disagreement also has zero trace. This recovers the [known single-copy result](pursemeter-protocol.md) by using only the poles.

Take a balanced input $x=(|+\rangle+e^{i\phi}|-\rangle)/\sqrt2$ and the opposite $y$ with the relative sign reversed. Put $r=2q-1$ and $M=\int rE(dq)$. The contrast is $\mathrm{Re}\langle y|M|x\rangle$. Cauchy–Schwarz on the vectors $E^{1/2}y$ and $r E^{1/2}x$, integrated using the trace measure and its effect density, gives

$$
 C^2\le \mathbb E_x r^2,\qquad
 \mathbb E_x Q(1-Q)\le d(1-d).
$$

This is also immediate from positivity of the intrinsic noise operator in the [review](https://arxiv.org/pdf/1312.4393#page=6). The second inequality is tight by reporting $1-d,d$ in an ordinary pole measurement. Set $u=1-2a$, $0<a\le1/2$. Inside the closed band $B=[a,1-a]$, $r^2\le u^2$ and elsewhere $r^2\le1$. Hence

$$
\boxed{P_x(B)\le\min\left(1,\frac{d(1-d)}{a(1-a)}\right).}
$$

This constrains each equatorial input separately. The proof does not extend unchanged to every input. Reporting 1 and .10 on the two poles has $d=.05$ and gives moment .09 on the second pole, above .0475.

### Why the bound is attainable

In basis $(x,y)$ use two signs at each magnitude $v\in\{1,u\}$ and report $Q=(1\pm v)/2$. If $C>u$, set $w_u=(1-C^2)/(1-u^2)$ and $w_1=1-w_u$. Use

$$
 E_{v,\pm}=\frac{w_v}2
 \begin{pmatrix}1&\pm v/C\\ \pm v/C&v^2/C^2\end{pmatrix}.
$$

Every matrix is positive of rank at most one. The sum is $I$ since $\sum w_v v^2=C^2$. The off-diagonal of $M$ equals $C$ and both diagonals vanish, giving the full affine mean $d+C\rho_{++}$ on every state. The desired band has weight $w_u$ on $x$. Repeated midpoint labels at $u=0$ can be combined. For $C\le u$ use just the pair at $u$ with diagonals $1/2$ and off-diagonals $\pm C/(2u)$, or always report $1/2$ when $C=u=0$. These effects may be implemented by stacking their square roots into an isometry and reading its output label. The construction optimizes for a specified probe phase.

### Independent checks and ways to break the claim

For optimizing this band it suffices to retain values $0,a,1-a,1$. Randomly round within each of the three adjacent intervals to its endpoints preserving the conditional mean. This can only add band mass. In basis $(x,y)$ the inputs are real up to overall phase. Taking the real part of the effects preserves their probabilities and positivity. Split each real effect into rank-one terms proportional to $I+\cos\theta\,Z+\sin\theta\,X$ in this basis. A linear program on 32 to 2,048 uniformly spaced angles chose the weights with only normalization and contrast fixed. At the finest resolution the largest absolute gap was $4.82\cdot10^{-6}$ or less. The proof gives the continuum limit independently. A separate complex change of basis and 400,000 simulated launches per input gave .252960 at $a=.25,d=.05$ and measured error .0502172. Grid points are design variables. Only the random launches have sampling error.

* An ordinary calibrated wave with split intensities can report $Q=p$ deterministically, as can a label-aware controller. It gives only halves on a balanced wave. It distinguishes the two secret mixtures in the opening paragraph perfectly. A macroscopic wave supplies more than one unknown qubit.
* With **two** independent copies and the sample mean of pole detections, a balanced wave gives exactly half on half the trials even at zero error. This is consistent with standard estimation theory.
* Without bounds, report half with probability one half and otherwise report $-1/2$ or $3/2$ according to a pole measurement. The mean is right everywhere. Such a record cannot be two nonnegative shares of one payment.

## An instrument test

Randomly interleave calibrated polarization poles and a balanced polarization with fixed relative phase, shield the source setting and monitor other modes, flux and extra copies independently. Record both pad energies in units of an independently fixed $E_0$ on every launch, checking the sum and the time of the record separately. A ratio made from two arbitrary deposits tests only the ratio. In a programmable analogue one can instead log the control word $Q$. The latter test cannot certify pad energies.

Predeclare $a=.25,t=.9,k=1-u^2=.75$. Bound the linear score

$$
 2t(\mu_+-\mu_-)+kP_x(B)\le1+t^2
$$

by $2t C\le t^2+C^2$. For $n=10{,}000$ independent launches per setting the single one-sided .01 Hoeffding margin is $\sqrt{(8t^2+k^2)\log(100)/(2n)}= .04027$ to rounding. Use the formula. Count only definite band events, use the lowest allowed north and highest allowed south readings, and charge source errors too. For trace distance bounds $\epsilon_j$ on the complete input states, subtract $2t(\epsilon_++\epsilon_-)+k\epsilon_x$ from the score. Use deterministic bounds or split the error budget with calibration. An excess of .10 in band frequency at fixed contrast adds .075 to the score before allowances. Intermittent preparation labels or multiphoton pulses are leading false positives. Reject only the conjunction of the single-copy, fixed apparatus, calibrated range and input assumptions. A violation calls for checking those conditions first.

## What got simpler

Two endpoint means replace estimating a requested fraction from an unknown qubit. A conventional projector already supplies the entire ideal law. We have assumed one qubit, affine readout, a trusted range and an output on every start. The result does not derive why an apparatus writes a record or why the total payment has any particular action $E_0/\omega$. Next remove the global affine law and ask which finite mixture checks recover the noisy bound.

Run `python3 -B LocalExchange/pursemeter.py` with the [replay environment](README.md#replay). The angle, effect, control and trial tables separate optimization, construction, failed premises and sampling.
