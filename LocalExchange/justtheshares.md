# 79I · Only the arriving intensities

[Index](README.md) · [Prior work and test design](justtheshares-protocol.md) · [Program](justtheshares.py) · [Data](justtheshares-data.csv) · [Directions](justtheshares-fixed.csv) · [Angular integration](justtheshares-angles.csv) · [Mixtures](justtheshares-edges.csv) · [Curve](justtheshares-curve.csv) · [Design](justtheshares-design.csv) · [Batches](justtheshares-trials.csv) · [Replay](README.md#replay)

**What reaches the decision device besides the light?** Let a receiver see the two incoming intensities and remember anything it knew before the analyzer was set. Hide the freshly chosen analyzer direction. The large saving from small tilts in [79H](almostaligned.md) disappears.

At 99% mean alignment, the most economical such receiver can move **33.0833%** of the incident amount on average. One that knows the analyzer direction and the input tilt can manage **30.9548%** with a simple ring of tilts. These two receivers have exactly the same yes rates at every angle. The second rule uses a reference the first does not have.

![The linear motion range for share-only decisions contrasted with a direction-aware ring. The test rejects only the latter among the simulated examples.](justtheshares.png)

A simple way to attain the first number uses a choice made at the source. On 97% of launches send a perfectly aligned wave and use a uniform random threshold. On 3% send the familiar tilted [hemisphere ensemble](../Receivers/hemisphere-proof.md) and choose the fuller pad. Tell the device which recipe was used. Neither recipe needs the fresh analyzer angle. This spends one source flag and assumes a mechanism to put the whole amount in one pad.

## Exact cost interval

As in [79F](movetheanswer.md), let a normalized classical Stokes vector $r$ with $|r|\le1$ face a fresh independent uniform setting $n$. Write
$$
 z=n_3,\quad t=n\cdot r,\quad q=(1+t)/2,\quad Y=2f-1,\quad S=Y(t-z)/2 .
$$
Here $q$ is the actual pre-transfer plus fraction and $f$ the final binary answer. Let $A=E r_3=1-\eta$. The null premise is precise. Conditional on the **entire** pre-choice state, including $r$, the answer distribution may depend on the current setting only through $t$. Randomness, detector memory and nonmonotone responses are permitted. A second channel carrying arrival time, phase or a correlated control signal could violate the premise.

Under this premise, without any target rates,
$$
 |ES|\le\eta/4 .
$$
To see this, write $r=\rho v$ with $|v|=1$ and $u=v_3$. The projection $x=n\cdot v$ is uniform on $[-1,1]$. At fixed $x$ the mean of the corresponding latitude circle is $xv$, so $E[z\mid x,r,\text{pre-choice information}]=ux$. The response only uses $\rho x$ for that state. Thus its conditional contribution to $ES$ equals $(\rho-u)K$ with $K=E[xY\mid\text{pre-choice information}]/2$ and $|K|\le1/4$. At $\rho=0$ use any $v$ and $K=0$. Since $|\rho-u|\le1-\rho u$ by squaring, averaging proves the result.

Direct transfer is $W=E|f-q|=1/2-E[tY]/2$. The desired angular rate gives $E[zY]=1/3$. Therefore
$$
 \boxed{\quad 1/3-\eta/4\le W\le 1/3+\eta/4.\quad}
$$
The lower bound also applies to gross motion. Extra motion can violate the upper bound. Only the angular moment is needed for the inequality. If it differs from $1/3$ by at most $\delta$, widen each side by $\delta/2$.

**Both edges are attainable with the full angular response for $2/3\le A\le1$.** An aligned wave with random threshold has $(A,W)=(1,1/3)$. The [cosine hemisphere](../Receivers/hemisphere-proof.md) has $(2/3,1/4)$. Reverse the incident vector and choose the emptier pad in the second recipe. The answers stay identical and the pair becomes $(-2/3,3/4)$. Mix the aligned recipe with the original or reversed hemisphere in proportion $3\eta$ or $3\eta/5$ respectively. These are valid probabilities in the stated range. Interpolating the two mixtures at the same alignment fills the interval. This sharpness check was [added after the first simulations](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a72d78c658979744a92576f6599d4ceb380790f2).

## A single fixed rule is more restrictive

If every wave is fully polarized and the same signed mean response $g(t)=E[Y\mid t,\text{pre-choice information}]$ applies to every input, $K$ is constant. Then $AK=1/6$ and $W=1/2-1/(6A)$. At positive alignment this requires $A\ge2/3$. This identity is necessary. Existence at every intermediate alignment is open here.

An intermediate example shows why restricting the shape of the response matters. Take a uniform ring of unit vectors with $r_3=a=\sqrt{3/5}$ and
$$
 g(t)=[3t/a-(t/a)^3]/2 .
$$
This odd response takes values between $-1$ and 1, reaching its maximum at $a$ and **decreasing** from there to 1 in the input coordinate. Given $z$, azimuthal averaging gives $E t=az$ and $Et^3=a^3z^3+3az(1-a^2)(1-z^2)/2=a^3z$. Thus $Eg(t)=z$ exactly. This is the zero of the third Legendre polynomial. The mean motion is .28483426. A receiver whose answer rate must increase with its own share cannot use this example.

## An instrument test that does not assume the answer frequencies

On each classical pulse record the setting height $z$, the two initial action fractions giving $t$, and the final sign $Y$. Independent uniform analyzer choices are essential. Measure both pads again after the decision to check loss and exhaustiveness. Keep every launch. If measurements, extra supplies, missing readings or splits exceed the allowances, the idealized test cannot be certified. Independently check the incident degree of polarization with calibrated analyzer taps on repeated preparations. Bound the **mean single-launch impurity** $D=E(1-|r|^2)$. A tomographic average alone can overestimate it because random orientations reduce the mean vector.

The isotropic second moment $E[n n^T]=I/3$ gives
$$
 E S^2=\tfrac1{12}E|r-e_3|^2=\eta/6-D/12,\qquad
 E[S-1.5S^2]\le D/8 .
$$
This is a constraint on recorded pairs and a purity budget alone. The following [single registered test](justtheshares-protocol.md) looks for unusually small motion. Bound $D\le.004$ and absolute error in each $S-1.5S^2$ by .001. Calibrate intensity balance against known opposite inputs, setting offsets and meter disturbance before the test. An absolute error in $S$ below .00025 suffices on $[-1,1]$. Check setting independence and stray angle signals separately.

For 2,048 independent launches multiply the factors
$$
 1+.35(S-1.5 S^2-.0015).
$$
Reject above 100 at the end. The factors are positive, with expected value at most one even with the adverse error. Independence and Markov's inequality bound false rejection by .01. For memory across launches this guarantee needs the same conditional bounds on each launch given the past. The geometric inequality itself allows pre-choice memory.

**Specified alternative.** Choose the pure ring $r_3=.99$ and, using the angle, answer plus when the cosine of the relative transverse azimuth exceeds $-\sin(\pi z/2)$. Its probability is $(1+z)/2$. [79H](almostaligned.md) gives $W=.3095478213$, $ES=.0237855121$, $ES^2=.01/6$. Further $|S|\le\sqrt{.01/2}$. Each factor differs from one by at most $b=.35(\sqrt{.01/2}+.0075+.0025)<.03$ allowing either sign of meter error. By $\log(1+w)\ge w-w^2$ in that range the worst mean log is at least $.35(ES-.0025-.0025)-b^2>.0057769$. The log range is below .06. Hoeffding gives miss probability below $7.1\,10^{-7}$ using the [unrounded constants](justtheshares-design.csv) for independent launches. This power statement is specific to this ring. It is conditional on the demanding calibration budget.

## Checks and limits

Run `python3 -B LocalExchange/justtheshares.py` with the [pinned versions](README.md#replay). Seed 79009, [250,000 samples per mechanism](justtheshares-data.csv), [160,000 per selected direction](justtheshares-fixed.csv), and [separate angular refinement](justtheshares-angles.csv). Four equally spaced azimuths integrate the cubic exactly. Moving its ring off the root spoils the result. The [follow-up mixtures](justtheshares-edges.csv) use seed 790091 and 200,000 launches per edge at seven alignments.

In [640 independent batches per case](justtheshares-trials.csv), the reference-aware rule crossed the threshold every time. None of the five controls did. One control always chose the fuller pad on the .99 ring. It passed this information test while giving **wrong frequencies**. Passing only means this comparison found no violation. A rejection would first challenge the limited input information, polarization model, readout or randomization. It would not establish nonlocality or an extra physical time direction.

A standard classical splitter supplies continuous shares. A pure single photon supplies the target frequencies in an ideal projective measurement without simultaneous access to undisturbed pre-transfer shares. This is an engineered classical receiver test. No new single-photon prediction follows, and the exclusive final payment remains imposed.
