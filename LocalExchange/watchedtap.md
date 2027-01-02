# 66W · Count what the shutter takes

[Index](README.md) · [Prior work and test design](watchedtap-protocol.md) · [Program](watchedtap.py) · [Data](watchedtap-data.csv) · [Fields](watchedtap-fields.csv) · [Control](watchedtap-control.csv) · [Trials](watchedtap-trials.csv) · [Replay](README.md#replay)

Let both parts of a fixed wave travel all the way to the last mixer. Let two lamps use a pair of random thresholds agreed before the launch. This simple rule reproduces **every two-lamp count table of an ideal single photon** in the experiment below, with the shutter open, closed or partly transmitting. It preserves the interference fringe.

Now send the light removed by the shutter to a third lamp and record that lamp too. With the same kind of fixed local responses, even three settings can be impossible. We can arrange that each lamp sees its **same complex input** on both occasions when it matters. Matching the power alone would leave a phase loophole.

![Tap fraction compatible with repeated half pulses and predictions for three different inputs](watchedtap.png)

## Why two counters are insufficient

Measure action in units of the launched pulse. For a classical wave in one fixed mode let $a$ be the fraction sent through the untapped arm and $z\in[0,1-a]$ the fraction extracted by the tap. Use fixed path lengths and phase plates $u,v$ downstream of the tap. Choose the real balanced mixer convention

$$
 A=\frac{\sqrt a e^{iu}+\sqrt{1-a-z}e^{iv}}{\sqrt2},\quad
 B=\frac{\sqrt a e^{iu}-\sqrt{1-a-z}e^{iv}}{\sqrt2},\quad C=\sqrt z .
$$

Set $x=|A|^2,y=|B|^2$. Then $x+y+z=1$. In standard optics the same passive transformation takes one incident photon to a superposition with these three amplitudes. Ideal detection puts all the weight on a single mark with probabilities $x,y,z$. Ignoring C leaves probability $z$ of silence.

The [known two-lamp construction](../Absorption/locality-proof.md) draws one uniform $U$ per launch, independent of the setting. A lights for $x>U$ and B for $y>1-U$. The intervals are disjoint and have lengths $x,y$. This works for *any* passive preparation of the two powers with sum at most one. In particular, the loss stays in the no-mark category. It would be incorrect to demand the full-pulse rate after closing the shutter. Unlike the unbounded source scan in [66V](dimarm.md), the accessible total is capped.

## When the loss is itself observed

Take $\theta=\arccos\sqrt a$. At $z=0,u=0,v=\pi/2$ we have $A=e^{i\theta}/\sqrt2,B=e^{-i\theta}/\sqrt2$. For a late field to reach magnitude $1/\sqrt2$ after tapping, the triangle inequality requires $\sqrt a+\sqrt{1-a-z}\ge1$. The largest tap is therefore

$$
 z_* = 2\sqrt a-2a=\tfrac12-2(\sqrt a-\tfrac12)^2.
$$

It is attained with either sign of the interference. The three choices at $a=1/4$ are

| Designated pair | $z$ | $u$ | $v$ | A | B | C |
|---|---:|---:|---:|---|---|---|
| A,B | 0 | 0 | $\pi/2$ | $e^{i\pi/3}/\sqrt2$ | $e^{-i\pi/3}/\sqrt2$ | 0 |
| A,C | 1/2 | $\pi/3$ | $\pi/3$ | $e^{i\pi/3}/\sqrt2$ | 0 | $1/\sqrt2$ |
| B,C | 1/2 | $-\pi/3$ | $2\pi/3$ | 0 | $e^{-i\pi/3}/\sqrt2$ | $1/\sqrt2$ |

The tap diverts two thirds of the second arm in the last two rows. The phase plates operate only on the surviving wave. Their adjustment cannot change the modeled tap pulse.

Suppose a lamp uses just its local waveform and any prior random variables independent of these choices. Freeze the variables, including private noise. The three repeated pulses then have three definite binary answers. At most two of the three pairs disagree. Thus, for a uniformly chosen row, the probability of exactly one mark **among the designated pair** is at most $2/3$, regardless of the other lamp. This is the [standard triangle test](watchedtap-protocol.md) realized by an interferometer. A single photon with ideal counters scores one. The optics of this realization is the extra calculation. It uses different experimental preparations, so the argument is not a Bell theorem.

At $a=1/2$ the same settings in terms of $\theta$ give $z_*=\sqrt2-1$. Each tapped row now sends .085786… to the undesignated late port. The ideal mean score is $(2+2z_*)/3$. The three equal half-power pairs would have been unreachable at that input split.

## Checks and laboratory limits

A full three-mode orthogonal and phase-matrix product agrees with the field formulas. The repeated complex values agree within $2\,10^{-15}$. Ordered threshold intervals reproduce the ideal two-counter table within $10^{-10}$ on 1,000 seeded settings. Enumerating every answer triple gives maximum two disagreements. These are deterministic checks once the settings have been chosen.

As in [30N](../Absorption/locality-proof.md), let $G(s)=.03+.96s+.01s^2$ for a number mixture in the same input mode. At efficiency $\eta=.85$ and independent false light probability $d=.0001$ per recovered counter per gate, the chance of silence in a subset receiving total fraction $f$ is $(1-d)^{|S|}G(1-\eta f)$. Add the individual silences and subtract twice their joint silence for the pair score. An independent enumeration of photon destinations, losses and dark bits matches all subset silences to $10^{-10}$.

| Preparation at $a=1/4$ | Mean score | Simulated score |
|---|---:|---:|
| Number mixture above | .82212 | .8212 |
| Coherent pulse, mean one | .45275 | .4534 |
| Same number mixture, each photon independently loses arm coherence | .68663 | .6827 |

The last control replaces the surviving pair by equal powers before independent photon routing. Dephasing an entire multiphoton pulse with a common random phase can give different correlations. This control can still exceed $2/3$ because the given number source already carries discreteness.

Use a common source trigger, calibrated arrival windows and complete counter recovery. Record all eight patterns and the separate timestamp and miss distributions at each lamp. Unconfirmed marks count as absent, with ambiguity cost charged to the error budget. With 10,000 independent trials and adverse score bias at most .02, the .735 threshold has false rejection at most $\exp[-20000(.735-2/3-.02)^2]$ and miss risk at most $\exp[-20000(.82211-.735-.02)^2]$. Check source number contamination, leakage, dark correlations and gate timing independently.

**Failure of the premise.** Add a tiny setting code to the phase or arrival time of each active field. Give the lamps a sufficiently precise reference. A lamp can now decode its partner and use a common coin to reproduce the complete single-photon law. Even identical marginal phase histograms can hide such a code if a shared random offset is known to the lamps. Matching a nominal mode cannot by itself bound the score bias. A bound on the chance of a changed answer, or a separately supported response regularity condition, is needed. No observation of a real device is claimed.

The complementary thresholds supply a decision rule, with no derivation of the threshold source or the action stored in matter. Number conservation in standard single-photon optics is simpler once the excitation is granted.
