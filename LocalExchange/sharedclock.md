# 78N · One random angle can coordinate four receivers

[Index](README.md) · [Prior work and test design](sharedclock-protocol.md) · [Program](sharedclock.py) · [Data](sharedclock-data.csv) · [Angular grids](sharedclock-mesh.csv) · [Samples](sharedclock-samples.csv) · [Arc controls](sharedclock-controls.csv) · [Trials](sharedclock-trials.csv) · [Replay](README.md#replay)

**A clock can show a random time and still show everyone the same time.** Imagine that each receiver agrees to answer during its own segment of the dial. Each sees only the wave arriving at its own door. The source starts each pulse at an unpredictable angle. If everyone reads that same angle with synchronized instruments, exactly one can answer on every launch.

![The three intervals for setting 1 cover the dial. Even independent digital phase changes can preserve the coordination. Independent continuous phases disrupt this example.](sharedclock.png)

This is a counterexample to relying on the lack of a phase lock **to the source**. Tiny changes in the mixer can move a sufficiently fine angular response into just the right place. The scheme copies all the ideal direct photon records of [78G](samerow.md), including which device answers how often. Each single receiver still has the same marginal probability when its path is repeated. A common convention for the quarter-turn $J$, mutual receiver synchronization and knowing the starting angle are three separate things.

## A construction with just one response rule

Use [the original seven bases and the same four receiver addresses](samerow-data.csv). Send the classical waveform proportional to the real unit vector $\psi=(0,1,-1,0)/\sqrt2$, normalized to unit input power, with a fresh common optical phase $\theta$ uniform on a circle. Assume this draw is independent of everything fixed before the setting, including all receiver references. Each mixer row may be multiplied by a fixed phase specific to its occurrence. Direct one-photon counting gives $\eta|u\psi|^2$ at that row, independent of this change. The classical local squared magnitudes are $0,1/4,1/2$. Each setting has either two halves or a half and two quarters.

Give every classical reader the **same** noiseless rule, with a common angular zero. Choose an even positive integer $K$. On complex input $z$ set $c=\cos(K\arg z)$.

| Local power | Answer yes when |
|---|---|
| zero | never |
| one half | $c\ge0$ |
| one quarter | $c<-1/\sqrt2$ |

Even $K$ removes the signs of the real amplitudes. Consider the angle $K\theta$ modulo $2\pi$. In a three-output setting put zero phase on the half and $+\pi/(4K),-\pi/(4K)$ on the two quarters. The half covers the semicircle around zero, while the quarters cover $(\pi/2,\pi)$ and $(\pi,3\pi/2)$. In setting 5 use $+\pi/(2K),-\pi/(2K)$ on the two halves. They cover complementary semicircles. Endpoints have probability zero. All four flags, including the guards, therefore have exactly the predicted joint probabilities. A common independent blank with probability $1-\eta$ gives the entire uniform-loss law, including no multiple reports. This last step imitates records without modeling loss inside a photon detector.

The maximum phase change is only $\pi/(2K)$ radians. For $K=65536$ it is below .000024 radians. At **zero** changes the two quarters fire together and both halves in setting 5 do the same. The construction requires selected relative shifts, a stable shared reference and increasing precision as shifts shrink. There is no claim about the capabilities of ordinary photodiodes. Neither a packet size nor a photon state was derived from a classical power.

## How to break the coordination

* **Phase-blind local rules.** Multiplying a whole local waveform by an arbitrary phase cannot change its answer. With precommitted tapes a repeated path then has one bit. Seven settings with paired bits cannot all give one supported report. The ceiling is $6/7$.
* **Independent continuous phase plates.** After commitment rotate the entire local waveform at each port by a fresh, private, independent uniform angle. Assume that the only difference between the two appearances of a supported path is its overall phase. Condition on all earlier variables, even the source angle. Uniform angular averaging makes each pair's yes probabilities equal. The four remaining draws factor within a setting, so one can sample just one bit per path and reuse it in both settings. The same ceiling follows for arbitrary measurable receivers. In the particular imitation above the two halves now give exactly one report with probability $1/2$. In each other basis it is $(1/2)(3/4)^2+2(1/4)(3/4)(1/2)=15/32$. The average is $53/112$ before blanking. Direct photon probabilities are unchanged even jointly.
* **Independent digital plates.** If each port instead uses one of $M$ equally spaced phases, any even multiple $K$ of $M$ ignores every such rotation. Increasing $M$ alone gives no uniform control over all receivers. Applying a single common random rotation to all ports also leaves the imitation intact.

## A separate assumption that suffices for finite controls

For each fixed tape and local waveform assume the firing region during a complete phase turn consists of at most $K$ connected arcs. Allow empty and full circles. In this section $K$ is an upper bound, which the preceding rule attains. For example a single threshold on a nonconstant real trigonometric polynomial of degree $K$ with simple crossings suffices. Multiplication by $e^{iK\theta}$ reduces its threshold equation to a polynomial of degree at most $2K$. A finite reference energy alone does not establish such a restriction for arbitrary classical electronics.

1. With just the common uniform angle, shifting one arc by $\Delta$ radians changes membership on length at most $2|\Delta|$. If each occurrence differs from its nominal phase by at most $h$, the chance of any disagreement across ten pairs is at most $\min(1,20Kh/\pi)$. Couple the choices using the same common angle. Outside this exceptional set parity still applies. The success probability is at most $(6+\min(1,20Kh/\pi))/7$. This needs uniformity **conditional on** the response tapes and the unrotated fields.
2. With independent private $M$-point grids the number of hits on one fixed arc changes by at most one under **any** translation. In units of the mesh the interval contains either of the two adjacent integer counts bracketing its length, with a possible endpoint correction for integral length depending on the fixed inclusion convention. In all cases the range has width at most one. Sum over disjoint arcs. Thus each paired conditional probability differs by at most $d=\min(1,K/M)$. The [independent flag bound of 78K](privaterows.md#a-sharp-bound-from-paired-probabilities) gives
$$
 P(\text{exactly one supported report and no guard})\le
 [6+\max\{d,2d(1-d),3d(1-d)^2\}]/7.
$$
This bound needs no smallness of the original phase differences or randomness of the source phase. A fixed grid offset per appearance is fine. Errors distorting individual grid points need their own budget.

## What a laboratory would count

With $K\le32$ and $M=512$ the ideal classical ceiling is .880685. Retain all **2,048** scheduled four-bit gates with fresh independent choices. Allow .005 probability of an adverse change to the whole record on either model per launch, conditional on the past. Require **1,858** sole supported reports. The conditional binomial upper tail is .000939 or less, with power above .999999 at a protected photon rate .945. Count .001 for joint calibration, for a total prospective allocation of .034 since 77S. Other grids and harmonic choices are controls.

Calibrate single-excitation purity, nonuniform loss, dark and simultaneous counts, fixed windows, recovery and failed gates separately. Check rotations interferometrically across every admitted time and spectral mode and audit randomness and isolation. A phase-dependent power change or a timing cue violates the premise. A measured angular scan averaged over hidden states cannot certify the per-state arc limit. This is a conditional design, with no demonstrated instrument satisfying the assumptions. Rejection excludes the specified family. A successful classical imitation here does not cover other input states or imply such an imitation for photon physics generally.

## Reproduction and decision

Run **python3 LocalExchange/sharedclock.py** in the [recorded environment](README.md#replay), seed 78014. The program uses the real optical matrices with complex phases, then thresholds each actual field. It checks all 16 patterns on 16, 256 and 4,096 shifted cells per period at harmonics 2, 32 and 65,536, including common blanking at .95 efficiency. Maximum probability error is below $10^{-10}$ on these partitions. In independent simulations of 100,000 launches per case the largest absolute frequency error was .00499. The grid control checks sharp one-arc counting by placing many small intervals in register. Angular partitions are numerical checks, not separate experimental trials.

Direct photon counting uses one squared projection and the efficiency. The imitation needs the same power classes, an angular threshold, synchronized local references and chosen mixer phases. It clarifies a failure of the reference assumption at the cost of extra structure. How many **independent** private phase controls are actually needed to recover the parity test?
