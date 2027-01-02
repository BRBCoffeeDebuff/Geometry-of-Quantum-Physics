# 77P · When a random mixer removes path information

[Index](README.md) · [Prior work and test design](turnbefore-protocol.md) · [Program](turnbefore.py) · [Data](turnbefore-data.csv) · [Checks](turnbefore-checks.csv) · [Moments](turnbefore-moments.csv) · [Quadrature](turnbefore-quad.csv) · [Trials](turnbefore-trials.csv) · [Replay](README.md#replay)

**A meter can respond differently to a short bright flash and to two dimmer flashes with the same total energy.** Consider two time slots, each containing one unit. A meter clicks if either slot exceeds .85. A single slot at full power always fires it. Both together do too. Dimming both by half leaves every slot below threshold.

This gives the four click rates $(1,1,1,0)$ and a false positive in [the dimming test](halfsum.md). The meter is monotone in each slot. Randomly swapping the slots does nothing. A fresh random optical mixer can help, provided it acts on the modes the meter actually sees.

![An ordinary peak threshold gives a false positive unless the slots mix. With a specially chosen directional response even 24 rotations can give a perfect false positive.](turnbefore.png)

## A sufficient symmetry

Treat a complete stored classical pulse as a vector in $\mathbb C^m$, with squared norm proportional to action in the selected band. Put the two inputs in orthogonal modes or subspaces. Keep all of [77O's settings](halfsum.md#a-test-of-the-whole-response-class). Their squared norms are $sx,sy,b(x+y),h(x+y)$ with $b\ge s$ and $2h\ge s$. After choosing the connection, rotate the entire resulting field by an independent uniform passive unitary $U$. Use the same device and the same distribution on every setting.

Condition on all earlier history, apparatus state and emitted fields. A detector's click chance $f(v)$ can depend on the complete waveform and absolute phase relative to a local oscillator, with just the following intensity restriction. For each unit vector $w$, $f(\sqrt I\,w)$ is nondecreasing for $I\ge0$. It must not receive the setting or mixer controls separately. $U$ is independent of all conditioned quantities. Both the field and the applied rotation refer to a single launch.

Uniform rotation makes $Uv/\|v\|$ uniform on the complex sphere for every nonzero $v$. Thus the effective response is
$$
g(I)=\int f(\sqrt I\,w)\,d\omega(w).
$$
It is common to all connections and nondecreasing by averaging. At zero it equals $f(0)$. Apply the scalar ordering from 77O to obtain
$$
r_L+r_R\le r_B+r_H.
$$
This is Haar invariance followed by two elementary comparisons. No assumption about the speed of change of $f$ along a ray is needed. In fact monotonicity of the spherical average alone suffices. The result survives detector memory through conditioning. It need not survive electronics that report the current mixing parameters to the detector.

For two modes the first output's fraction of any fixed pulse is uniform on $[0,1]$. This follows by normalizing two independent complex Gaussian samples, whose squared lengths are independent exponentials. For total $I$ the peak meter therefore has probability $\min(1,\max(0,2-1.7/I))$ for $I>0$. At unit route transmission and half dimming we get $(.3,.3,1,.3)$, success .325. The unmixed success was .75.

## Why a finite list fails for this detector class

Fix any finite family of two-mode lossless mixers. For single inputs the possible directions form a finite set of rays. Choose a relative phase of two equal-strength inputs for which no mixed total ray lies in that set. This is possible since the inverse image of a ray under any one unitary is one ray, and only finitely many are excluded. The dimmed total has the same direction. Use a detector accepting exactly small neighborhoods of the single-input rays, above a low positive intensity. The neighborhoods can be disjoint from the finite set of total rays. All individual settings then click and neither combined setting does, so success is **one**. The detector is monotone along each ray. Smoothing the edges of disjoint neighborhoods does not change the example.

Even accurate moment checks can miss this effect. Represent a normalized two-mode ray by its unit Bloch vector. Rotate by the 24 proper signed coordinate permutations. The orbit of any input has mean zero and second moment $I_3/3$. The two singles are poles. The total with relative phase $\pi/4$ has coordinates $(1,1,0)/\sqrt2$ up to signs. A receiver accepting a nonzero pulse when some absolute coordinate exceeds .99 separates the orbits perfectly. In contrast a uniform rotation places any ray in these six disjoint caps with probability .03. [The moment check](turnbefore-moments.csv) includes the different fourth moments. Even continuously rotating polarization leaves a peak detector in two separate time bins unchanged if arrival times are untouched.

### Calibration limit

If for every admissible input and history the mixed direction law is within $\epsilon$ in total variation of the same uniform law, any bounded click probability changes by at most $\epsilon$. Thus the success ceiling can rise by at most $\epsilon$. A finite list has distance one from the uniform distribution. Agreement of a few measured moments cannot certify this error allowance. A continuous physical randomizer would still require an independent model of its distribution and transfer matrix. Random phase and reflectivity, angular coverage, residual delays and leakage of the control setting all matter. The ideal theorem does not certify a laboratory implementation.

## Quantum reference and fixed decision

Prepare one photon per accepted mode. Use the same two-mode mixer, flat route transmissions $s=.96,b=.98,h=.50$ and output efficiencies $\eta_1=.98,\eta_2=.94$. An ordinary quantum on/off counter has independent single-photon losses and a common dark probability $d$ per gate. For a single photon the missed probability before dark events is $1-s(\eta_1+\eta_2)/2$. For both photons at transmission $t$ use $a=1-t\eta_1,b'=1-t\eta_2$. The probability of no signal is
$$
\frac{a^2+ab'+b'^2}{3}.
$$
Indeed the random mixer averages the two-photon state uniformly over its three occupations. Directly, for first-mode transmission fraction $z$ the two bunched probabilities are each $2z(1-z)$ and the split probability is $(2z-1)^2$. Each averages to $1/3$. This is [standard passive optics](turnbefore-protocol.md). The losses commute with uniform attenuation before mixing. At $d=.01$ the [four click probabilities](turnbefore-quad.csv) are .922384, .922384, .996404 and .732271.

Keep [77O's scheduled gate and controls](halfsum.md#a-single-fixed-decision) and count success for a click on either single or silence on either total. Keep all missed triggers with the silence fallback. Independently verify photon preparation, mode matching, optical transmission, the efficiency curve, gate spacing beyond recovery, dark probability no higher than .01 and isolation of controls. Include unknown modal response and randomization error in a combined .004 conditional success allowance, with joint calibration risk .001. For power allow .01 per-gate arbitrary source replacement in addition. The classical ceiling is .504 and the controlled alternative floor is .519733.

In 30,000 scheduled attempts reject the stipulated null from **15,389 successes**. The [sampling risk](turnbefore-trials.csv) is below .001 by [conditional binomial domination](blankchoice.md) and power exceeds .9906 before calibration risk. This is one proposed decision with total false rejection risk below .002. Without a justified direction law or an independently limited detector class the significance is unavailable. No measurements were made.

## Reproduction and limits

Run **python3 LocalExchange/turnbefore.py** in the [replay environment](README.md#replay), seed 77016. The [randomized calculation](turnbefore-checks.csv) actually applies unitaries constructed by completing a normalized Gaussian column. At 262,144 draws both maximum rate errors are below .0005. Simultaneous evaluation of four settings on one random mixer is quadrature, not four physical trials. [Two-point Gauss integration](turnbefore-quad.csv) agrees with the fixed-number prediction within $10^{-9}$. The [controls](turnbefore-data.csv) and 50,000 synthetic batches per case are separate checks.

The symmetry explains precisely when direction information can be removed. It does not derive photon occupation or the meter response. The next question is whether a physically weaker requirement than total variation can make a finite optical comparison possible.
