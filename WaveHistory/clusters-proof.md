# 27I · A fixed-capacity obstruction from many disjoint windows

[Reader's overview](clusters.md) · [Originality screen](clusters-protocol.md) · [Two-mark precursor](gaps-proof.md)

## Upper bound for any timing logic

Use the [continuous action law](gaps-proof.md#physical-assumptions) with instantaneous unit payments and store capacity $B$ in the same units. Count $M$ disjoint slots of length $L$. Let $E$ be the event that at least $K$ slots each contain at least $k>B$ reported marks. A true payment time has error at most $eL$, where $0\le e<1/2$. Allow a probability $\beta$ per launch that any report is spurious, mistimed beyond tolerance or otherwise fails the assumed link to payments. Hidden extra payments and dumped action are permitted. No auxiliary charging.

Let the full optical band have width $W$ in cycles per second. Let $a,h$ be input actions inside and outside that band on the launch, with independent calibration of their unconditional means $\bar a,\bar h$. Orthogonal projection in frequency is essential. Arbitrary correlations with initial charge, event times and pulse duration within the observation gate are allowed.

On a valid launch in $E$, choose any $K$ qualifying slots. Enlarge each by $eL$ at both ends. Within each enlarged interval $I_j$, at least $k$ units are released, so the incident action there must be at least $k-B$. By [the interval bound](gaps-proof.md#what-a-mean-spectrum-controls), with $h_j$ the action of the out-of-band component in that enlarged interval,

$$
 \sqrt{k-B}\le\sqrt{W(1+2e)L\,a}+\sqrt{h_j}.
$$

No point belongs to more than two enlarged intervals, except for irrelevant endpoints. Thus $\sum h_j\le2h$ even though the intervals were selected **after** the reports. Average the last inequality and use concavity of the square root. Square after applying the triangle inequality in mean square across launches, as in 27H. This gives

$$
 \boxed{P(E)\le \beta+
 \frac{\left[\sqrt{W(1+2e)L\,\bar a}+\sqrt{2\bar h/K}\right]^2}{k-B}}. \tag{1}
$$

There is no union over window choices. The same input action bounds the peak throughout a launch. The timing device need not be a wheel. For a fixed pointwise power bound and zero jitter, the underlying interval argument is also the familiar rate-plus-burst constraint in [RFC 3290](clusters-protocol.md).

## Why ordinary light gives a different answer

Use a single mode with normalized temporal density $W\operatorname{sinc}^2(Wt)$, where $\operatorname{sinc}(y)=\sin(\pi y)/(\pi y)$. Its rectangular spectrum is centered at a positive carrier above half the bandwidth. A coherent state with average occupation $n$ factorizes into coherent states on disjoint time slots. Equivalently mix the [multinomial law](wheel-proof.md#setup-and-ordinary-prediction) over Poisson occupation. The generating function for bin counts is $\exp(\sum_j n p_j(z_j-1))$ where $p_j$ is the mode fraction. This is the independent Poisson law. Semiclassical shot-noise counting at the same intensity gives it directly. Both use the same subsequent response. Ordinary classical propagation alone specifies no counting process.

Center the gate on the pulse with $WML=0.4$, hence $|Wt|\le0.2$ in the gate. Hold $c=nWL$ fixed. Independent loss of efficiency $\eta$ precedes a nonparalyzable counter with recovery by $RL$. An attempt during recovery is ignored without extending it. Independently bounded timestamp errors of at most $eL$ are sufficient, and the timing bound itself need not be stochastic. The rate of attempts per slot length is everywhere at least $\eta c\operatorname{sinc}^2(0.2)$.

Keep a homogeneous Poisson subprocess of rate $\lambda=0.95\eta c\operatorname{sinc}^2(0.2)$ per slot length. Thin independently in time to obtain that rate. In each unit slot restrict the subprocess to its interior from $R+e$ to $1-e$, length $\ell=1-R-2e$. Seek exactly $k$ attempts in this interior with consecutive spacings greater than $R$. For each such attempt at $s$ either it is recorded or a previously accepted one occurred in $[s-R,s]$. These intervals are disjoint and their records remain inside the original slot after timestamp error. Extra attempts cannot destroy the guarantee, even if they originate in the preceding slot. This statement is about the guarantee, since adding a trigger can in general change which attempts survive.

Conditional on $k$ attempts, their locations are sorted uniforms. Subtracting $0,R,\ldots,(k-1)R$ leaves a simplex of volume $[\ell-(k-1)R]^k/k!$ when positive. The unconditional success probability of each independent sufficient event is

$$
 p_* = e^{-\lambda\ell}\frac{\lambda^k}{k!}
       (1-2e-kR)_+^k,\qquad
 P(E)\ge P(\mathrm{Bin}(M,p_*)\ge K)-\beta. \tag{2}
$$

Here $x_+=\max(x,0)$. No independence of the actual recorded bins was assumed. The bound needs the nonparalyzable model or another argument guaranteeing a nearby recorded trigger. An extending dead time, a recovery ramp with no efficiency guarantee or correlated trigger losses could spoil it.

**Fixed occupation.** Sample an infinite list of independent mode times and independent thinning coins. The first $n$ times model a number state. Take the first $N'$ from the same list for $N'\sim\mathrm{Poisson}(0.95n)$, independent of the list. After efficiency thinning this Poisson process still contains the stated homogeneous subprocess in the gate. Except on $N'>n$, all its sufficient attempts are present in the number-state experiment. The previous disjoint-interval argument remains valid. Subtract $P(N'>n)$ in (2). This is an unconditional coupling bound, with no conditioning on a successful list.

## Any fixed capacity

For each finite $B$, choose integer $k>B$, and physical slot length $L$ long enough that $2e+kR<1$ at the fixed timing tolerance and recovery. Select a fixed positive peak occupation $c$ per slot length with $(1+2e)c<k-B$. Let $M$ grow and set $W=0.4/(ML)$ and $n=cM/0.4$, restricting to integer occupations or rounding with a vanishing relative error. For this family the peak rate $nW=c/L$ is constant. Illumination becomes longer and narrower. One family can be chosen for every proposed fixed store, without requiring a faster detector as $M$ increases.

If $\bar a\le n$, $\bar h=0$ and $\beta=0$, (1) stays bounded strictly below one. In (2) $p_*>0$ is fixed. For constant $K$, or $K=\lfloor Mp_*/2\rfloor$ once positive, the binomial probability tends to one and the coupling error tends to zero. This proves the incompatibility under the stated premises for both preparations. With growing $K$, an outside allowance $o(M)$ also vanishes from the upper bound. A sufficiently small fixed fraction can be tested directly in (1). Fixed positive per-launch errors require a margin exceeding their sum. A fixed dark rate per second over indefinitely growing gates need not satisfy a fixed per-launch allowance. No asymptotic robustness to that error is assumed.

The construction is not a practical method for excluding every store. For example, at these timing fractions and peak rate the [duration estimates](clusters-scale.csv) give about $10^{11.4}$ slots for thirty **sufficient** windows against an eight-unit store with $k=10$. This is a conservative design quantity, not a lower bound on all possible tests. If $kR+2e\ge1$, the chosen construction gives zero power even in the infinite-length calculation.

## Finite comparison

Take one local central gate. Prescribe $L=1$ microsecond, $M=12000$, $W=33\frac13$ Hz full width, $n=21600$, $c=0.72$, $k=4$, $K=12$, $B=2$, $e=0.002$, $R=0.01$, $\eta\ge0.90$ and $\beta\le0.02$ per model. Bound $\bar a\le21700$, $\bar h\le0.10$ over the **entire** incident pulse, including its tails. This is a narrow optical spectrum and a demanding bound on out-of-band energy. The full-band carrier normalization, support of the rectangular mode and independent preparations are ideal assumptions. Isolation of adjoining launches matters.

Equation (1) gives $q_0=0.5014638371$ rounded up. The guarded probability $p_*=0.001723577$ gives 0.98488329 before calibration failures. The Poisson coupling cost for exact occupation is below $4\times10^{-14}$. With the allowance, $q_1>0.96488$. For $m$ independent launches reject only if $\hat q>q_0+\sqrt{\log100/(2m)}$. At 128 launches this requires 82 or more successes. By both one-sided Hoeffding bounds, 35 suffice for 95% power at a 1% false rejection limit given the stated assumptions. [Parameters](clusters-design.csv). This is a single predetermined test. The extra controls are diagnostics. Calibration uncertainty must have a separate budget.

Verify the spectrum and any usable auxiliary inputs on separate runs, including leakage in spectral tails, saturation and the credibility of average bounds on rare bright pulses. Independently measure the phase and temporal mode, relative efficiency, response to pairs and longer trains, time offsets, false marks and memory between launches. Bound stored action and link each tag to the time of the physical removal. A timing test on a powered photodiode alone cannot do this. No inference about a universal action scale, changes to quantum mechanics or distant settings follows.

## Computational audit

[Code](clusters.py) · [Plot](clusters_plot.py) · [Gates](clusters-gates.csv) · [Summary](clusters-summary.csv) · [Duration](clusters-duration.csv). Seed 270900 with two spawned streams. Nominal efficiency 0.92, uniform jitter up to 2 ns, recovery 10 ns and dark mean 0.005 per gate. Coherent attempts use homogeneous proposals and time-dependent acceptance. The powered control uses a separate Poisson count and inversion of cumulative intensity. The fixed-number simulation samples 21,600 independent times and keeps the central observation gate. The wheel interpolates uniformly shifted action crossings in the gate. Its separation exceeds one slot even at the peak, so no four-mark windows occur before dark events. Recovery operates on all attempts, including dark counts. The left boundary starts live in the simulation. The bound permits a preceding recovery interval. The large input is a simulated control, not a proposed number-state source.

For slot probabilities $p_j$ from the integrated mode, the exact expected number of qualifying slots before dark attempts, jitter and recovery is the sum of Poisson upper tails at $\eta n p_j$, or of binomial tails at $(n,\eta p_j)$ for fixed occupation. These give 49.29 and 49.28 versus simulated means $49.00\pm0.66$ and $48.15\pm0.60$ sampling SE. The sufficient-event calculation checks the ordered simplex by numerical integration and the binomial tail by direct summation, tolerance $10^{-10}$. The [shorter gates](clusters-duration.csv) vary $W,n$ together to hold the rate fixed. No grid integration drives the Poisson event generator. Every simulated launch, missing event count, dead-time loss and bin multiplicity group is retained in the gate summaries. These are finite-window tests of the model, not experimental evidence.
