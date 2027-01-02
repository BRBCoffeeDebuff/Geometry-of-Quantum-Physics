# 84B · Can coordinated shutters look like coherent loss?

[Index](README.md) · [Prior work and test design](shutterpair-protocol.md) · [Program](shutterpair.py) · [Data](shutterpair-data.csv) · [Trials](shutterpair-trials.csv) · [Transmission sweep](shutterpair-sweep.csv) · [Brightness control](shutterpair-follow.csv) · [Replay](README.md#replay)

**Blocking both paths together can look just like dimming them both.** Send one photon into an equal split, let it travel both ways in superposition, and pass a fraction $p$ of the power in each path. With equal losses the surviving state keeps its phase. Two shutters that open together with probability $p$ and otherwise block both paths give exactly the same state at the outputs accessible to us.

Send two photons in the same input mode. Sometimes both arrive but take different exits. Count those coincidences, then use other launches to check interference. Even shutters that coordinate their openings can now fail the comparison. An ordinary laser works too.

![The difference between two phase settings by itself depends on the shutter schedule. Including the rate of direct coincidences bounds all whole-pulse shutters.](shutterpair.png)

The distinction between absorption and chopping has [experimental precedents](shutterpair-protocol.md) in neutron interferometry. Here the comparison uses on/off optical counters and makes no assumption of independent shutters.

## Four probabilities

Split a single pulse equally into two arms, with the other input empty. Place the device under test in the arms. Randomly interleave four settings on fresh pulses.

| Setting | Indicator |
|---|---|
| Read the two paths directly with both fully open | $O=1$ for two clicks in the gate |
| Read them directly with the test device active | $C=1$ for two clicks |
| Recombine at a balanced splitter, phase 0 | $B=1$ if a particular output clicks |
| Same recombiner, phase $\pi$ | $F=1$ if that same output clicks |

No conditioning on a successful launch or a particular number of counts. Denote the four probabilities by $o,c,b,f$ respectively. Pick the positive fringe direction before testing.

**Whole-pulse shutter bound.** Each path is fully transmitting or blocked for the whole pulse. Their joint state can be correlated but must be independent of source fluctuations and the downstream setting. When both are open, direct coincidences must have the same probability as in the open reference. With at most one open, changing the relative phase cannot change the single-counter probability. This requires phase-insensitive readout without an additional reference, leakage or setting-dependent background.

Let $r$ be the chance both open. Nonnegativity gives $c\ge ro$. The largest possible click probability change when both open is one, hence $|b-f|\le r$. Therefore
$$
 \boxed{\quad o\,|b-f|\le c .\quad}
$$
This uses no linear response or calibrated individual opening probability. Fixed inefficiencies, multiphoton emission and false counts are permitted if the stated comparisons hold. The bound is sharp, for example with ideal detection, nonempty fixed-number inputs, perfect visibility and synchronized whole-pulse shutters.

## Smallest input for equal losses

With one incident photon, on the transmitted modes the equal pure-loss channel gives $p|\psi\rangle\langle\psi|+(1-p)|0\rangle\langle0|$ for every one-excitation input. The correlated shutter gives the identical mixture. This equivalence concerns the transmitted modes alone and an input of fixed number one. Access to a loss environment or a phase reference with vacuum coherence changes the question. Independent shutters instead suppress the off-diagonal coherence by $p^2$ for equal opening probabilities $p$.

With two incident photons in one input mode and ideal matched optics, direct open coincidences have probability $1/2$. Under equal coherent attenuation $c=p^2/2$, $b=1-(1-p)^2$ and $f=0$. The excess is
$$
 o(b-f)-c=p(1-p).
$$
It is positive at every interior transmission. Thus two is the smallest **fixed input photon number** required to exclude all these shutters for equal transmission in this comparison. The result does not require a nonclassical source.

## Conventional calculation and proposed test

For a single occupied input mode with photon-number generating function $G(t)=\mathbb E t^N$, let $T_1,T_2$ denote power transmissions, $\eta$ common efficiency, $d$ independent dark probability per gate and $v$ real overlap. With one counter per path and no recovery between photons inside a gate, threshold detection gives
$$
 c=1-(1-d)\{G(1-\eta T_1/2)+G(1-\eta T_2/2)\}
 +(1-d)^2G(1-\eta(T_1+T_2)/2).
$$
The last term is the neither-click probability. Each one-click probability is the other counter's no-click probability minus that term. Use both $T_i=1$ for $o$. At the recombiner the detected fractions are
$$
 t_\pm=\eta(T_1+T_2\pm2v\sqrt{T_1T_2})/4
$$
and $b,f$ are $1-(1-d)G(1-t_\pm)$ respectively. Average after calculating the probabilities for any fluctuating device. For a fixed number $G(t)=t^N$. For coherent mean four $G(t)=\exp[4(t-1)]$, identical to semiclassical Poisson detection of the waves.

Use $T_1=T_2=.25,\eta=.75,d=.001,v=.98$ and the coherent source. Direct outcomes in the order neither, left only, right only, both have probabilities .47142, .21518, .21518, .09822. The reference gives $o=.60387$, the phase settings $b=.52455,f=.00846$, for an excess of .21343.

In each of 5,000 independent groups use one fresh launch for each setting in random order. Under independence of the draws in the group, $Y=(B-F)O-C$ has expectation $o(b-f)-c$ and range $[-2,1]$. Reject the shutter description at one-sided size 1% if
$$
 \bar Y>.01+3\sqrt{\log(100)/(2\cdot5000)}\simeq .07438 .
$$
This allows .01 upward bias in the score. At the nominal coherent parameters, even allowing the same downward bias, Hoeffding gives miss probability below $10^{-8}$. The bias budget entails independent checks of the open-path equivalence, shutter isolation over the pulse, phase modulation with one arm blocked, source stability and pulse-to-pulse dependence. Specify the gate to contain the full pulse, reject no triggers, measure dark events on delayed empty gates and separate launches by the independently verified source and counter recovery time. Correlations between members of a group can spoil the product estimate. Hardware times depend on the source and receivers and have not been measured.

## Two exact failures

* **Brightness selects opening.** Use equally likely one- and four-photon pulses, open both only on singles, and use ideal optics. Now $o=7/16$, $c=0$, $b-f=1/2$. The excess $7/32$ would give a false exclusion if independence were assumed. See the [control](shutterpair-follow.csv).
* **Both shutters can move during a pulse.** Open the same fraction $p$ of a uniform temporal mode in each arm, at precisely the same times. With time-integrated, spectrally insensitive counters and matched paths, the transmitted temporal shape changes in the same way in both arms. Every one of the four probabilities agrees with equal attenuation. The simulation routes independent photon times through this common gate. Its positive score correctly excludes a shutter fixed for an entire pulse but cannot exclude faster switches. A comparison with a delayed copy or a time-resolved reference has to address this ambiguity separately.

Run **python3 -B LocalExchange/shutterpair.py**, [environment](README.md#replay), seed 8402. Number-state summation through 59 agrees with the closed probabilities within $10^{-10}$. An independent simulation draws photon numbers, uses complex-mode overlap decomposed into matched and orthogonal powers, routes individual detections and adds dark counts. Six-standard-error checks pass. The primary score was .2194 versus −.0054 and −.0164 for independent and synchronous whole-pulse shutters. The fast common gate gave .2104. The held-out two-photon sample gave .0736, just **below** the cutoff despite the positive ideal effect, while a separate fast-gate sample of that number passed it. These are diagnostic simulations. Only the coherent case was the primary design.

**Assessment.** A single-photon record can leave coherent loss and perfectly coordinated switches indistinguishable. Additional photons and interference give a simple consistency test. This does not refute the fine-cell routing of [84A](finerquiet.md). Many temporal cells can be switched inside one pulse. The next question is what measures their coherence without assuming a lower bound on switching time.
