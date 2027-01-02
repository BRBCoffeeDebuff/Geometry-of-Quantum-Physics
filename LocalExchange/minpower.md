# 64H · How much must reach a meter that can waste energy?

[Index](README.md) · [Prior work and test design](minpower-protocol.md) · [Program](minpower.py) · [Data](minpower-data.csv) · [Phase](minpower-phase.csv) · [Optimization](minpower-steps.csv) · [Trials](minpower-trials.csv) · [Replay](README.md#replay)

Suppose each port can throw away as much of the incoming energy as it likes. It can even do this differently on every trial. **Can that rescue the picture in which an ordinary continuous incident wave supplies each observed deposit?**

Two measurements put a lower bound on what must have arrived. Use a balanced interferometer with one empty input. At random let the other path traverse the same device once or twice before recombination. In the first configuration keep the **larger** port energy $X$. In the second keep the **minus** port energy $Y$. Use separate launches. If the incident wave has mean energy $M$, then the passive continuous-wave account requires
$$
 \boxed{8\,\mathbb E X+4\,\mathbb E Y\ \le\ 9 M.} \tag{1}
$$
Keep zeros. No ceiling on the energy of an individual launch is needed.

![The cheapest phase for two equal requests is pi over three. At high capture the minimum supply exceeds the incident mean in the example](minpower.png)

For an ideal single excitation with unit energy, choose the short phase so both ports are equally likely. In the longer configuration the excitation goes to the minus port with certainty. At equal capture probability $\eta$, the two means are both $\eta$. The bound would require $4\eta/3\le1$. Capture above **75%** excludes this particular energy accounting, given the other assumptions below. This number is specific to the two summaries, optics and example. It is not a universal detector or Bell-test threshold.

## What the comparison assumes

* Each launch has a possibly random classical field $f$ in an energy Hilbert space with $T=\|f\|^2$. Its law is independent of the randomized configuration and $M=\mathbb ET$ is measured or bounded separately. Spectra, phases, mode correlations and per-launch energies can fluctuate arbitrarily.
* One arm is the reference. The other applies a common contraction $U$ or its square $U^2$, in matched reference coordinates. Use ideal balanced couplers with the other input empty. No setting-dependent source, added field, secret power channel or unmatched return.
* A reported **retained** nonnegative energy at each output cannot exceed the integrated incident energy in that same port. Arbitrary discard, even correlated between ports or dependent on setting, is allowed. Detector energy used for amplification, a binary tag calibrated as a fixed energy by definition, and a triggered release of stored energy do not satisfy this premise automatically.

These last conditions concern an actual energy measurement on each launch. Standard quantum mechanics does not posit a divisible input field energy already present in those proportions on that launch. In the one-excitation example the total energy can be fully conserved whichever detector receives it. Identifying a click with the energy budget of a classical output wave is what fails.

## Short proof

Condition on an input $f$. Use the real inner product of the complex space, $c=\operatorname{Re}\langle f,Uf\rangle$. The larger short output is bounded by
$$
 X\le \max_\pm\|(I\pm U)f/2\|^2\le(T+|c|)/2 .
$$
In the real inner product, both $U^*f$ and $Uf$ have projection $(c/T)f$ onto the line of $f$ and norm at most $\sqrt T$. The orthogonal parts can oppose each other by at most $T-c^2/T$. Hence $\operatorname{Re}\langle f,U^2 f\rangle\ge2c^2/T-T$. For the longer route,
$$
 Y\le\|(I-U^2)f/2\|^2\le T-c^2/T .
$$
Blank is trivial. Combining,
$$
 8X+4Y\le 9T-4(|c|-T/2)^2/T .
$$
The two upper envelopes are functions of the same incident field. Integrate each against its common input distribution, giving (1) without measuring both settings on one launch. Equivalently, couple any recording randomness in the two settings conditionally on that field.

The bound is tight for equal requests. Use a phase $\pi/3$ on one traversal. A fraction $3/4$ of incident energy goes to the larger short port and $3/4$ to the long minus port. An input supplying $4/3$ units delivers one in each of the alternative settings. This field has a different phase on one traversal from the target quantum example. It is permitted because the bound grants the competing source full spectral freedom. A known spectrum can add restrictions.

## Sharp minimum from both histograms

For two nonnegative requests $x,y$ define
$$
 C(x,y)=
 \begin{cases}
 y & y\ge2x,\\
 4x^2/(4x-y)&0\le y<2x .
 \end{cases}
$$
In particular $C(0,0)=0$. The least incident energy consistent with those two requests is $C$. At fixed $T$ put $v=|c|/T$. The output limits are $T(1+v)/2,T(1-v^2)$, both attained by a phase with cosine $v$. If $y\ge2x$, take $v=0,T=y$. Otherwise the first limit requires $v\ge2x/T-1$ for $T<2x$. Insert this in the second to obtain $y\le4x-4x^2/T$. Equality at $T=C$ gives the claimed minimum, with unused power discarded. A larger $T\ge2x$ cannot improve it.

For measured marginal distributions with finite means the sharp supply infimum for these summaries, in the class with free phase modes and arbitrary discard, is
$$
 M_{\min}=\int_0^1 C(F_X^{-1}(p),F_Y^{-1}(p))\,dp . \tag{2}
$$
Here $F^{-1}$ denotes the lower quantile. To see why, $\partial_{xy} C=-8xy/(4x-y)^3\le0$ below the join and zero above it, with matching first derivatives across the join away from the origin. Thus pairing a larger $x$ with a larger $y$ never increases the sum of two costs compared with crossing the assignments. Sorting proves the claim for equal finite masses. Approximation by quantiles extends it to finite means because the separate derivatives are bounded by one and the cost is continuous at zero. This is the established [rearrangement principle](minpower-protocol.md).

For achievability draw a common rank, assign the minimizing phase and energy just constructed to the incident field, then choose the configuration independently. For finite distributions a fixed diagonal device with those phase modes suffices. A delay and narrow spectral packets approach the same costs by approximation, allowing a vanishing energy margin. General laws can use arbitrarily close upward approximations to the requests. This is an infimum with freely selectable spectra and no obligation to fit the unrecorded port, a third configuration, a prescribed arm spectrum or a fixed detector transfer curve. The two settings can discard energy after splitting. A claim of achievability with a specified physical source and detector would need more.

For constant-ratio binary marginals with probabilities $\eta$ of reading one in both settings, (2) is exactly $4\eta/3$. At 70% the result does not reject a unit mean supply. At 85% it requires at least 1.1333. The linear inequality alone reaches the optimum for these equal marginals.

## A finite-width experiment

Use [64G's pulse](doublepass.md) with uniform single-excitation density on $[1,1.2]$, short delay $\pi/2.2$ and probabilities 0.02, 0.95, 0.03 of zero, one and two excitations in the same mode. The standard quantum comparator uses a passive interferometer with vacuum in the empty input and independent loss with capture probability $\eta$ before ideal energy readout. An absorbed excitation of frequency $\omega$ contributes energy $\omega$ in these calibrated units. The loss channel carries the rest. Pulses are separate, with a common observation gate that includes all arrivals and reset before the next launch.

The incident mean is $1.01\times1.1=1.111$. A single captured excitation contributes its full energy to $X$. If two land in opposite ports the smaller energy is omitted from $X$. In the long configuration, $Y$ counts the captured energies in the minus port.

| Capture | Mean larger short | Mean long minus | Linear minimum (1) | Sorted minimum (2) |
|---|---:|---:|---:|---:|
| 100% | 1.09500 | 1.10348 | 1.46377 | 1.46663 |
| 85% | 0.93279 | 0.93796 | 1.24602 | 1.24818 |
| 70% | 0.76986 | 0.77244 | 1.02763 | 1.02918 |

**Check without the mesh.** Short ports are balanced in total, so two detected excitations separate with unconditional probability $0.03\eta^2/2$. At most 1.2 energy is lost from the maximum then. Thus $\mathbb E X\ge1.111\eta-0.018\eta^2$. The long minus probability is symmetric about the band center and its mean on the band is $[1+\sin(0.2\tau)/(0.2\tau)]/2>0.99323$ by the alternating sine expansion, $\tau=\pi/2.2$. Therefore $\mathbb E Y>1.111\eta\times0.99323$. At 85%, (1) requires more than 1.2447, comfortably above the available 1.111.

**An independent certificate at all three efficiencies.** Write $h=0.1$, $z=\omega-1.1$ and $s(z)=\sin(\tau z)$. Conditional on two captured marks at frequencies $\omega,\omega'$, the probability of separation is $(1-s(z)s(z'))/2$. For independent uniform frequencies, $\mathbb E\min(\omega,\omega')=1+2h/3$. The expectation of that minimum times $s(z)s(z')$ is
$$
 K=\int_{-h}^h\left[\frac{\cos(\tau t)-\cos(\tau h)}{2h\tau}\right]^2dt
 =\frac{h[1+2\cos^2(\tau h)]-3\sin(2\tau h)/(2\tau)}{4h^2\tau^2}.
$$
To obtain the integral, write the minimum as the lower edge plus the integral of the indicators that both frequencies exceed a common level. The lower-edge term drops out by oddness of $s$. Thus $\mathbb E X=1.111\eta-0.03\eta^2(1+2h/3-K)/2$. Run **python3 -B LocalExchange/checks/energy_bound.py**. [Rational interval bounds](checks/energy_bound.py) using alternating series give a linear minimum strictly between 1.246017 and 1.246018 at 85% capture.

There is a complementary upper bound on what (2) can demand. Each statistic is stochastically dominated by the total captured energy in both ports. The latter has the same law at both settings under uniform independent loss. Thus both ordered quantiles lie below the corresponding total quantile. Since $C(t,t)=4t/3$ and $C$ is increasing in each variable, (2) is at most $4\eta M/3$ in this preparation. At 70% even the full marginal comparison cannot force an excess. The contrast between the two efficiencies survives without relying on a numerical transport calculation.

For the primary design clip each energy statistic at 2.4, including zero for invalid or missing signals, and count every launched pulse. Clipping can only lower the left side. Independently bound the incident mean from above, including missed pulses and tails without applying that clip to the input estimate. Calibrate actual retained energy and any offset, dark, recovery, stray input and arm matching errors. A bound on the transfer mismatch must apply to the occupied modes. For example an output amplitude operator error at most $\rho$ in each tested map increases the corresponding energy ceiling by at most $(2\rho+\rho^2)T$ from the norm triangle inequality. Include its weighted contribution in the systematic budget.

With combined systematic allowance 0.025 on the linear excess over the independently bounded mean, reject the passive model for an excess above 0.06. At 100,000 independent launches per setting the one-sided sampling risk for (1) is at most
$$
 \exp[-2(100000)(0.035)^2/(2.4^2(8^2+4^2)/81)]<3\times10^{-19}.
$$
This assumes the separate input and bias limits really hold. Their own uncertainties must be included. The full-distribution diagnostic and held-out efficiencies are not additional primary tests. An external energy calibration may be far harder than the counting experiment.

## Controls and decision

Run **python3 -B minpower.py**. A [phase minimization](minpower-phase.csv) agrees with the cost to $10^{-7}$. A finite linear program with all couplings on the small meshes checks the sorted solution. [Refinement](minpower-steps.csv) to 512 cells changes the sorted answer by less than $2\times10^{-7}$. The [trial logs](minpower-trials.csv), seed 64008, give a [simulated linear excess](minpower-data.csv) of 0.13414 at 85%.

Two broken controls get both unit readings with just one unit of incident energy. Add 0.25 from a powered receiver after a phase of $\pi/3$, or use short map $I$ and unmatched long map $-I$. Each violates a named premise. Neither is a passive repeat of the same device with faithful energy accounting.

This yields a test of a class of classical wave explanations under more general loss than 64G. It predicts no departure from quantum mechanics. An arbitrary stochastic receiver attached to an external supply remains a viable way to produce the reports. The issue is whether the cost of the missing energy can be observed when storage and return are accounted for.
