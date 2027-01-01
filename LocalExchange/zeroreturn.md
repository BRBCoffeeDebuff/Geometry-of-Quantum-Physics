# 74L · Two returns bound sharing even with loss

[Index](README.md) · [Prior work and test design](zeroreturn-protocol.md) · [Program](zeroreturn.py) · [Data](zeroreturn-data.csv) · [Checks](zeroreturn-checks.csv) · [Linear programs](zeroreturn-lp.csv) · [Trials](zeroreturn-trials.csv) · [Replay](README.md#replay)

**Try bringing the signal back twice, on different launches.** First leave the two branches alone. Then give one a quarter turn one way and the other a quarter turn the other way. If the first return is bright and the second dark, a lot of the original signal had to be present on both branches. A signal confined to the center would look identical both times. A signal confined to just one branch would only acquire an overall phase.

The two readings use the same return apparatus. It may lose light or mix the paths poorly. It can even vary with the input if it has no separate information about which setting was chosen. There is no division by the number of surviving pulses. Darkness in both settings tells us nothing.

![The guarantee falls with the zero-offset return. In the damped example both returns are weak and there is no guarantee.](zeroreturn.png)

**Example.** In the duration-8 simulation with 70/30 gains and a reset coupling 11% weaker than designed, the two mean returns are .97590 and .00525. These readings alone guarantee that on at least **72.38%** of the simulated inputs both branch intensities at the turn exceeded 20% of the incident normalization. The actual fraction was 100%. Ignoring the imperfect reset would give an unjustified 97.09% guarantee. The loss control below shows how badly this shortcut can fail.

## Which quantities the instrument reads

For each preparation take the complex amplitudes at the turn to be $v$ and $Dv$ up to overall phases, with
$$
 D=\mathrm{diag}(1,i,-i),\quad \|v\|^2\le1,\qquad q_i=|v_i|^2.
$$
Use the same preparation distribution for each setting, including all blanks. The two central-column readings for this preparation have conditional means
$$
 B=v^\dagger H v,\qquad A=(Dv)^\dagger H(Dv),\qquad 0\le H\le I.
$$
For a passive reset $K$ and a central intensity readout this holds with $H=K^\dagger P_0 K$. A common effect is sufficient. The physical angle controls may act during preparation as in [Note 12](../PhaseRouting/README.md) if the resulting columns have this covariance. One can instead apply the diagonal tag after preparation in an optical emulator. The detector must receive no separate setting-dependent field. Randomize the setting independently. Unmeasured variations can be included in the hidden preparation. We need only the two ensemble means, never both readings on one launch.

Compare the [lossless result](quarterreturn.md) where the untagged reset is the adjoint and $B=1$. Here we use **incident** action as the unit even with loss. All fractions and probabilities below are dimensionless. The measured central column can sum over rows. The full overlap with a reference wave would require the appropriate row phases.

## The sharp bound from two means

Write $P$ for the higher mean and $Q$ for the lower, put $a=1-P$, $b=Q$, and let $0\le h<1/2$. Define $c=(1-2h)^2/2$ and $k=\sqrt{1-c}$. Then
$$
 \boxed{\displaystyle \Pr\{\min(q_1,q_2)>h\}\ \ge\
 \max\left\{0,1-\frac{a+b+2k\sqrt{ab}}{c}\right\}.}                     \tag{1}
$$
This also works with the lower setting assigned to $P$, giving no information if $P\le Q$. Use the preassigned order for a one-sided test. With $P=1$ it reduces to [74K, Eq. (2)](quarterreturn.md). The proof needs neither a frequency rule, equal links nor knowledge of the winner.

**1. Geometry at the turn.** Add one unused coordinate $\sqrt{1-\|v\|^2}$ to each vector and extend the effect by zero. This device makes unit vectors $\psi,\phi$ with unchanged readings. Their overlap is
$$
 \langle\psi,\phi\rangle=1-q_1-q_2+i(q_1-q_2).
$$
The sum of the real part and the absolute imaginary part equals $1-2\min(q_1,q_2)$. If the smaller branch is at most $h$, the modulus is at least $\sqrt c$. This includes equality at the threshold. No assumption on the actual coherence of a lost component is needed for the mathematical extension.

**2. Any common passive readout.** Split the inner product using $H+(I-H)$ and apply Cauchy–Schwarz to the two positive forms. On such a failure,
$$
 \sqrt c\le\sqrt{BA}+\sqrt{(1-B)(1-A)}.
$$
This is the known [binary overlap theorem](zeroreturn-protocol.md). Write $x=1-B,y=A$ or exchange $A,B$ to match the order used in the means. The right side squared plus $(\sqrt{(1-x)(1-y)}-\sqrt{xy})^2$ is one. Thus $\sqrt{(1-x)(1-y)}\le k+\sqrt{xy}$. Squaring and cancelling $xy$ gives
$$
 c\le x+y+2k\sqrt{xy}.
$$
Off the failure event the right side is still nonnegative. Average and use $\mathbb E\sqrt{xy}\le\sqrt{ab}$ to obtain (1). Even when the apparatus is unknown, two very similar input rays cannot drive one common binary readout to opposite extremes.

**3. Why the constant cannot improve.** Allow an arbitrary ensemble of preparations and passive analyzers fixed within each pair. At $q=(0,1/2,1/2)$ the two rays are orthogonal. Projection onto the high ray gives the perfect pair $(1,0)$. At $q=(1/2-h,1/2,h)$ the overlap magnitude is $\sqrt c$ and the trial fails. Rephase the high ray to write it as $\sqrt c\,f+k e$ with $f$ the low ray and $e$ orthogonal to $f$. Project on $\sqrt z\,f+\sqrt{1-z}\,e$. The pair is
$$
 (M(z),z)=\left((\sqrt{cz}+k\sqrt{1-z})^2,z\right).
$$
These projections can be implemented by a unitary mixing followed by reading one output.

Let $w=(a+b+2k\sqrt{ab})/c$. For $0<w<1$ use failure weight $w$ and $z=b/w\le c$. The identity $cw-b=(\sqrt a+k\sqrt b)^2$ implies $w(1-M(z))=a$. Mix with the perfect pair to get precisely $(P,Q)$. For $w=0$ use only the perfect pair.

For $w\ge1$ and $Q<c$, the inequality $\sqrt a+k\sqrt Q\ge\sqrt{c-Q}$ gives $P\le M(Q)$. Mix $(M(Q),Q)$ with the equal pair $(Q,Q)$, achievable with center only. For $Q\ge c$, mix $(1,c)$ with $(1,1)$ to get $(1,Q)$ and again interpolate with $(Q,Q)$. All these trials can fail. Swapping the projections' high and low roles covers either order. Sharpness concerns this broad class. A specified Hamiltonian or one fixed known analyzer can carry stronger information.

## When is there a rotor receipt?

In the [original torque model](../PhaseRouting/FollowUp/audit.md#what-the-hamiltonian-actually-conserves), the two normalized changes equal the two branch intensities. Damping requires a qualification. Add amplitude damping $-\gamma_i(t)v_i$ on the forward branches, the same for each row, and keep the programmed detunings, the Hamiltonian link torque and the free rotor rates. Assume no initial branch signal, no direct bath torque on either rotor and no reset torque. Divide by initial action $N$. For $\gamma_i\ge0$ in inverse time units,
$$
 j_i=2\operatorname{Im}(\bar v_i h_{i0}v_0),\qquad
 \dot q_i=j_i-2\gamma_i q_i,\qquad
 J_i=\frac{\Delta I_i}{N}=\int j_i\,dt=q_i(\mathrm{turn})+2\int\gamma_i q_i\,dt .
$$
Here $h_{i0}$ includes its phase. The sign follows from the forward Schrödinger equation and the angular force in Note 15. The integrals run only over the forward sweep. Thus $J_i\ge q_i$ and (1) also bounds simultaneous rotor transfers under these **additional** assumptions. With undamped center, $J_1+J_2=1-q_0$ and the source loses $N(J_1+J_2)$. The sink removes intermediary action. Energy costs of the drive and sink still need their own physical model. This is an open-system extension, with $N$ denoting incident action throughout.

At the duration-32 tie with branch-2 damping .05 in both legs, the smaller branch contains .135997. Its integrated loss is .482505, so its rotor has gained .618502. The other rotor has gained .375828. The opposite return .057551 alone would falsely guarantee a substantial **branch** split in 68% of identical launches. The zero return setting gives only .267801, so (1) correctly guarantees nothing. Both rotor gains in this example exceed .20. A real instrument would have to check those gains separately. Removing the angle coupling to the rotors and programming the same optical phases externally leaves the returns unchanged with zero rotor torque. That is a counterexample to inferring a reservoir transfer from optics alone.

## Checks and failure cases

| Simulated case | Zero offsets | Opposite turns | Guaranteed fraction | Both branches above .20 |
|---|---:|---:|---:|---:|
| Duration 8, ideal | 1 | .005890 | .96727 | 1 |
| Duration 8, reset factor .89 | .975901 | .005246 | .72385 | 1 |
| Duration 8, no reset links | .023498 | .023498 | 0 | 1 |
| Duration 32, tie, reset factor .89 | .997974 | .000035 | .98587 | 1 |
| Duration 32, tie, damping .05 | .267801 | .057551 | 0 | 0 |

* [Direct integrations](zeroreturn-data.csv) evolve both settings with DOP853 and independently integrate currents and sinks. For the ideal duration-8 sweep the opposite means at 64, 128 and 256 midpoints are .00588168, .00588840 and .00589008. The first line uses the exact zero-offset identity $B=1$. The code retains the tiny solver deficit even near the square-root boundary. [74K](quarterreturn.md) gives the independent product integrator comparison. These grid points are quadrature nodes.
* [Checks](zeroreturn-checks.csv) include 60,000 arbitrary launch vectors, passive effects, mixtures and explicit saturating constructions. [Linear programs](zeroreturn-lp.csv) sample projections at up to 8,192 angles. Across the ten finest comparisons the largest absolute gap is below $3.5\times10^{-7}$. Run `python3 -B LocalExchange/zeroreturn.py` in a disposable copy. Seed 74012.
* A reset that reads the setting can pass the central signal only for zero offsets. It fakes $(1,0)$ with empty branches. Even attenuation to .10 intensity on the second setting alone gives a false positive. Blocking only the second forward preparation has the same defect. In contrast, common total extinction gives $(0,0)$ and no guarantee. These controls are in the table with validity flags.

## One prospective decision

Prepare the original 70/30 duration-8 sweep with independent uniform residual shares. Randomize the two settings in balanced order. Collect bounded central return fractions per incident launch. Keep dead runs and use independent bright, blocked and phase calibration runs to assess the normalization, angular accuracy, drift, saturation and setting isolation. The largest risk is the return circuit learning the setting. A calibration of mean meter bias alone cannot exclude this.

Use only the prespecified threshold $h=.20$ and order zero then opposite. For $n=2^{20}$ independent readings per setting and absolute mean bias at most .001 each, substitute
$$
 a=\min(1,1-\overline B+e),\quad b=\min(1,\overline A+e),
 \qquad e=.001+\sqrt{\log(4000)/(2n)}.
$$
Reject a fraction at most .75 only if (1) exceeds .75. By two one-sided Hoeffding bounds the probability of false rejection is at most .0005, conditional on the calibration and common apparatus. The ideal design at the 256-point estimate still gives .8161 if both errors go against us by the full allowance before applying the allowance again. In [20,000 simulated experiments per row](zeroreturn-trials.csv) with binary returns and adverse bias all nominal trials rejected and neither boundary null rejected. At 32,768 per setting none of the nominal trials rejected. This conservative design uses many launches. Trials in the other rows are sensitivity checks. The earlier one-setting design assumed perfect return. Neither design is experimental evidence.

**Comparison and decision.** In a classical emulator, use the above amplitudes. In an ordinary passive quantum network with one incident excitation and vacuum loss, use the same amplitudes and count central returns per incident preparation. Then $q_i$ are probabilities for alternative occupations given that preparation. No simultaneous clicks follow. The common geometric limit explains why contrast restricts the preparation in both theories. It removes exact reversal and a survival calibration from the inference. It still needs phase covariance, independent setting choice and a common measurement. Those conditions and the separate rotor law are the next vulnerabilities.
