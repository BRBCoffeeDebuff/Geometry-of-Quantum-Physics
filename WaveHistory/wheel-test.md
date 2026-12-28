# 27G · Measuring two marks and checking the balance

[Explanation](wheel.md) · [Theory](wheel-proof.md) · [Protocol](wheel-protocol.md) · [Code](wheel.py) · [Plot](wheel_plot.py)

## A local detector proposal

Consider a clocked source and an absorber with a timing record. Let the intended input be two excitations in one known, nearly flat, common pulse mode. The classical comparator supplies two action units with that cumulative shape on every good launch. No unrelated external source can recharge its store on the timescale of interest. The electronics may amplify a mark after its unit payment. A voltage pulse by itself does not certify such a payment. The **physical model** is the object of the test. A conventional photon counter is generally powered.

Use the entire trigger gate including edge padding. Record every launch and all measured times. Score 1 exactly when there are two records with measured gap $0.05<\hat d<0.23$ in cumulative fraction. Score 0 otherwise. For example with an ideal flat one-microsecond gate this is 50–230 ns. A perfectly rectangular pulse is an envelope idealization. For shaped pulses calibrate the nonlinear clock and redo the recovery calculation. The observation gate defines the coincidence window. Full optical carrier timing is unnecessary.

* Independently bound the wrong input fraction, including empty, one-photon and higher-number contributions, by 0.01. Check the mode occupation and time profile with independent source and transfer measurements including number and temporal-mode analysis. A conventional source reconstruction uses quantum theory. A mean flux measurement cannot certify the deterministic alternative on individual shots.
* Bound the chance of extra marks, including dark triggers, electronic splitting or afterpulsing, by 0.002 per launch. Test using blank, single-pulse and bright controls with identical recovery settings. Bound other calibration failures by 0.003. On good launches require at most 0.01 absolute error per fraction including error in when the underlying payment took place. Chirp, timing walk, ringing and uncertainty of the fraction conversion count toward this. Use independent known-delay double pulses for jitter and dead time.
* The quantum power estimate assumes independent marking efficiencies at least 0.79 for resolvable pairs, full recovery at separation 0.04, the single-mode preparation and no unmodeled disturbance to the surviving wave. A simple pair of independent particles in other modes can give different timing. Calibrate the entire two-mark response. Keep an interlaunch guard beyond the detector and source memory. If independence or the calibration bounds cannot be established, this design has no such coverage guarantee.

For the proposed store $B\le1.5$, two genuine marks this close have true gap below 0.25, violating the local two-payment inequality. The probability per launch is thus at most $q_0=0.01+0.002+0.003=0.015$. Dropping real payments cannot manufacture a short spacing between surviving payments that the physical store could not afford. Reduction of the gate with lost records can reduce power. Adding an uncalibrated incident field or a fast recharge can invalidate the cap completely.

The absolute separation of two independent uniforms has tail $(1-d)^2$. Every true gap strictly from 0.07 to 0.21 remains in the test window under the allowed timing errors. After efficiency and failure allowances the quantum probability is at least

$$
 q_1=0.99(0.93^2-0.79^2)\,0.79^2-0.002-0.003=0.1437804472 .
$$

For one prespecified device and one fixed window, reject the bounded model only if $\hat q-\sqrt{\log(100)/(2M)}>q_0$ in $M$ independent launches. The one-sided false rejection probability is at most 1% conditional on the assumed calibration bounds. Calibration confidence errors must separately be included in the total budget. For at least 95% power it suffices that $M>(\sqrt{\log100}+\sqrt{\log20})^2/[2(q_1-q_0)^2]$, hence 454 launches. A measured upper limit below $q_1$ would challenge the given source and instrument model. This is a prospective design. Varying the window or device requires a fresh test or multiplicity correction. No remote setting is involved.

## Simulated detector and controls

[All counts and scores](wheel-test.csv) · [By true input and output](wheel-detector.csv) · [Gap histogram per launch](wheel-gaps.csv). Seed 270701. Use source probabilities $(0.003,0.003,0.99,0.004)$ for 0 through 3 quanta. After true events take independent efficiency 0.8 and Poisson dark marks of mean 0.001 uniformly in the gate. A nonparalyzable recovery interval 0.02 follows accepted triggers. Add independent uniform timestamp error up to 0.005, clip to the gate and order. Low detection efficiency operates at recording of an already paid mark in the alternative. These choices do not model an arbitrarily leaky optical input.

| Mechanism | No mark | One | Two | More | Short pairs per 10,000 launches |
|---|---:|---:|---:|---:|---:|
| Uniform-start wheel | 425 | 3,173 | 6,380 | 22 | 1 |
| Standard single occupied mode | 456 | 3,472 | 6,050 | 22 | 1,940 |
| Preloaded store with capacity at least the total | 474 | 3,468 | 6,031 | 27 | 1,957 |
| External supply driving closely spaced marks | 457 | 3,225 | 6,291 | 27 | 6,278 |

These four synthetic devices illustrate one rule. There is no claim about observed apparatus. The quantum generator sorts independent uniforms. The large-store emulator independently generates exponential spacings normalized to sum to one, including the initial and final gaps. Their constant simplex density follows by changing variables to total and fractions, with Jacobian equal to the total to the power $n$. Cumulative sums have the uniform order-statistics density $n!$. An explicit balance check runs on each emulated pulse. The powered control spends action without having to collect it and makes a pair 0.12 apart. This is an intentional violation. A broad theory permitting that supply has no threshold of this kind.

## Separate numerical controls

* [Independent linear programs](wheel-constraints.csv) optimize capacity, preload and explicit pre- and post-jump levels, imposing the physical balance at each step. Among 39 cases including coincident events and endpoints, largest capacity difference from the formula was below $5\times10^{-16}$, against tolerance $10^{-10}$.
* [Probability comparison](wheel-feasibility.csv) uses separate sets of 200,000 ideal quantum records at $n=2,3,4,8$ and held-out $n=5$. At five fixed store levels the largest absolute discrepancy is 0.002195. Five simultaneous DKW bands covering **all** levels have 99% radius 0.004156, including the held-out case. Nested smaller samples only show refinement. At rare tail levels this absolute tolerance permits substantial relative error.
* [Step refinement](wheel-mesh.csv) directly adds the input on successive time steps for $x(t)=3t^2-2t^3$. It never uses the release times to generate the dynamics. Timestamp overshoot in cumulative fraction is bounded by $1.5/m$ on an $m$-step grid, below 0.000184 at 8192. Mesh rounding alone can raise the inferred span slightly above one. [Starting angle](wheel-angle.csv) moves the first-quarter chance from 0.25 to 0.4375 when the starting fraction changes from uniform to the square root of a uniform. A fixed half turn gives zero. Inputs, cut precision and starting distribution are separate assumptions. Seed 270700.
