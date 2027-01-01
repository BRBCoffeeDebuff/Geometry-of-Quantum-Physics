# 76Z · Three highs can bound the transfer error

[Index](README.md) · [Prior work and test design](threehigh-protocol.md) · [Program](threehigh.py) · [Data](threehigh-data.csv) · [Flow](threehigh-solver.csv) · [Controls](threehigh-controls.csv) · [Trials](threehigh-trials.csv) · [Replay](README.md#replay)

**Three high readings can say more than two opposite ones.** Give two waves a fixed total action. Put the first just above the lamp threshold and the second below it. Ask whether the second comes out high. Repeat with the relative phase advanced by a third of a turn each time.

If all three answers are yes, an unknown rotation has very little room to tip the measured axis. With only two opposite phases it can tilt sideways and largely escape detection. At total 1.5 the three answers constrain its tilt to .05033 radians under the calibration below.

![The three yes answers confine the rotation axis in a small green region. Two opposite phases give a much weaker error guarantee.](threehigh.png)

In the worked design, test seven totals and use the three phases at each. Passing bounds the error of the stored action by **4.39% of the total** for every split, every phase and every intermediate total. This is a conditional guarantee. It requires independent bounds on distortion and speed variation. Without the latter a simple device passes all 21 checks and can be 100% wrong between them.

## Three cuts on one sphere

Use the [sphere of relative wave states](onefixedcoupling.md). Normalize $(X,Y,D)$ by total action $N$ to get the unit vector $n$. Let $e$ be the north axis. The incident fraction is $(1+e\cdot n)/2$. After a rigid rotation $R$ the stored fraction in the second mode is $(1+m\cdot n)/2$ with $m=-R^{\mathsf T}e$. The desired axis is $m=e$. If their separation is $\beta$ then
$$
 \sup_{|n|=1}\frac{|z-x|}{N}=\frac12|m-e|=\sin(\beta/2).
$$
The first equality is just projection onto a unit vector. No complete rotation estimate is needed.

Take $k$ probes at polar angle $q$ spaced equally in azimuth. Suppose a high reading implies angular distance from the nominal probe to $m$ at most $h$ with $0<q<h<\pi/2$. Among the phases one is within $\pi/k$ of the direction opposite the horizontal component of $m$. The [standard angular coverage argument](threehigh-protocol.md) gives the necessary condition
$$
 \cos h\le \cos q\cos\beta-\cos(\pi/k)\sin q\sin\beta.
$$
Set $a=\cos q$, $b=\cos(\pi/k)\sin q$. The largest possible tilt is
$$
 B_k(q,h)=\arccos(\cos h/\sqrt{a^2+b^2})-\operatorname{atan2}(b,a).
$$
This follows by combining the sine and cosine and taking the last allowed angle in $[0,\pi]$. It covers one probe as well, giving $q+h$. For two opposite probes $b=0$. For three, $b=\sin q/2$ and the tilt enters already at first order.

**Optimality in this design class.** An axis with its opposing direction halfway across a phase gap of length $2\pi/k$ attains equality for the regular layout. Any $k$ phases have a gap at least this large. Placing the opposing direction at its midpoint permits at least this tilt. Thus the equal phases minimize worst-case tilt among high-only probes of **this common latitude and common angular tolerance**. The subsequent error allowances need not all be simultaneously tight. Using different thresholds, different latitudes or analog intensities changes the problem.

## Calibrating a physical rotation model

For a lossless two-mode wave contact of degree at most four, conserving total action, consider
$$
 \dot n=(b_0(t)+N b_1(t)+N C(t)n)\times n,\qquad C=C^{\mathsf T}.
$$
This includes independent time-dependent controls common to all preparations. Indeed, after removing functions of $N$, write the generating energy in the invariant variables $s=Nn$ as $(b_0+N b_1)\cdot s/2+s^{\mathsf T}Cs/4$. The brackets $\{s_i,s_j\}=2\epsilon_{ijk}s_k$ give the equation. A multiple of the identity in $C$ has no effect. This is the usual classical two-mode reduction with intensity dependent terms. It assumes the model class and its coefficients' bounds.

Let $R_N$ be the rotation from the first two terms. Suppose independent calibration gives
$$
 \int |b_1|\,dt\le L,\qquad
 \tfrac12\int(\lambda_{\max}(C)-\lambda_{\min}(C))\,dt\le G .
$$
Both are inverse action in these units. In the rotating frame subtract the spectral midpoint from $C$. Its remaining operator norm is half the range. Path length on the unit sphere then bounds the angular discrepancy from $R_N n$ by $NG$. Similarly, moving from total $N_j$ to $N$ changes each reference axis by at most $L|N-N_j|$, by passing into the frame of one of the rotations. These inequalities require no commuting generators or bound on the common rotation speed.

At a calibrated absolute threshold one, the nominal cap radius is $\theta_j=\arccos(2/N_j-1)$. Use totals 1.2 to 1.8 in steps of .1. Prepare $q_j=\theta_j-.012$ at phases $0,2\pi/3,4\pi/3$. Assume preparation and comparator errors each bounded by .003 radians, including total setting errors in the stated angular and interpolation allowances. A genuine high response implies axis distance at most $h_j=\theta_j+.006+N_jG$ by the angular triangle inequality. These numbers keep the caps smaller than a hemisphere. For an arbitrary input with nearest tested total $N_j$,
$$
 \frac{|z-x|}{N}\le \sin\left(\frac12\min\{\pi,\ B_3(q_j,h_j)+.05 L+1.8G\}\right).
$$
Indeed the three contributions bound the separation relevant to the measured projection, and the chord bound above converts angle to fraction. For $L=.5,G=.005$, the [seven computed bounds](threehigh-data.csv) range from .04027 to .043862. These are assumed, dimensioned budgets. One could bound the controls from independent phase-speed measurements on calibrated basis and superposition inputs, including their time envelopes. Fitting them only to the 21 binary answers would be circular. If the total calibration requires larger separation from the tested totals, replace .05 accordingly.

## A single test, with failure cases

Use independent pulses in randomized order, nine repeats per setting. Declare a pass only if every setting has at least five highs. Count missing readings as low. Qualify the angular budgets, loss, stability, absence of additional modes and independent outlier probability at most .02 per reading with joint calibration failure risk .001. For each passing setting at least one high is genuine unless at least five readings are faulty. The probability of this happening anywhere is at most $21\Pr(\mathrm{Bin}(9,.02)\ge5)<.000008$. Thus a pass rejects a larger worst-case error under the calibrated dynamics at the stated combined risk. A perfect exchange clears the .006 angular uncertainty and passes with probability at least .999992 under the fault budget. Failure of the screen is inconclusive. This is one simultaneous decision. No confidence statement attaches to the illustrative scans.

* At total 1.5 three clustered phases $0,.01,.02$ allow a tilt above 2.46 radians. The triangle needs real phase control.
* The [fast speed control](edgetests.md), $H=\pi(1/2+10N)X$, gives all three highs at each tested total, and **no** highs at the midpoints. At the midpoints it leaves the input actions unchanged. Its $L=20\pi$ violates the assumed bound. The calculation explains why the independent speed information is doing indispensable work.
* [76X's analytic alternative](onefixedcoupling.md) is outside the quartic assumption. A general time-dependent wave mechanism cannot be certified from three binary readings alone.

Run **python3 LocalExchange/threehigh.py**, [environment](README.md#replay), seed 76026. The [checks](threehigh-controls.csv) evaluate the fast example and unseen phases in a noncommuting example with $b_0=(\pi,0,0)$, $b_1=(0,.001,0)$ and $C=\mathrm{diag}(0,0,.006)$. A separate [complex solver](threehigh-solver.csv) and a sphere integrator agree within $3\times10^{-12}$ at the finest setting on the 21 test inputs. An angular search over 65,536 directions with direct half-space intersections checks the formula to $10^{-4}$ radians. [Synthetic campaigns](threehigh-trials.csv) use exact binomial tails and 20,000 simulations.

The simplification is specific. Ordinary optics would determine an axis from analog responses, or a full unitary with more phase information. We use a one-bit readout and independently calibrated dynamics in exchange for a one-sided error bound. Classical wave intensities are the measured quantities. A single photon count is a random outcome and is not this intensity comparator. There is still no explanation of an action unit.
