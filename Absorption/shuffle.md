# 30O · Can we stop a lamp learning which other lamp is lit?

[Research record](README.md) · [Prior work and planned test](shuffle-protocol.md) · [Argument and controls](shuffle-proof.md)

The [four-lamp test](locality.md) sends light to a randomly selected pair. A continuous-wave model has trouble explaining exactly one report if each lamp knows only its own half of the wave. A tiny time shift that tells a lamp the identity of its partner spoils the test. Even matching the average pulse shapes does not close that loophole.

**An ideal private optical operation can suppress the clues.** Give each station its own independent optical mixer. Apply a fresh random transformation to every mode that could carry a clue, including phase. A wave with fixed energy then leaves in a uniformly random direction in the space of mode amplitudes. A directional clue disappears. A brightness difference survives.

## How to cover a small brightness difference

Slightly dim each pulse by an independent random amount. In the picture each row is what station A might see with a different partner. The horizontal scale is logarithmic, so attenuation shifts intervals by a fixed amount. The green region is shared. The small orange ends can still give something away.

![Three overlapping distributions of incoming log energy. The theoretical local ceiling and the ordinary count score separate over a range of attenuation strengths.](shuffle.png)

Here the three possible incident energies differ by at most about .4% at a station, even for a fixed value of all prior shared randomness. The attenuator transmits between 92.31% and 100%, averaging **96.10%**. The shared part occupies 95% of each distribution. The lamps may apply any rule they like to what reaches them.

Choose one of six pairs of four lamps uniformly. Score +1 for one report at an illuminated lamp and no other reports, zero for silence, −1 for every other pattern. A local decision from these mixed fields can score at most **.5475** on average. A direct search over responses to the differently colored intervals attains that bound. The conventional count model in [30N](locality.md) scores **.6956** after attenuation. Too much dimming eventually eliminates the gap.

## What a perfect optical randomizer costs

The detector must have no access to the private settings or the light removed by the controller. All incoming information has to fit in the modes that are mixed. The operation is different at every station. A reference pulse transformed by the same mixer can preserve a relative angle. A path around the mixer can carry a message.

The sharpest failure needs only a single phase. Suppose the controller chooses among 16 equally spaced turns. Give the inputs for two partners a tiny relative phase offset smaller than one step. The two resulting sets of possible phases can be disjoint. A sufficiently precise lamp could tell them apart perfectly. Their first 15 circular moments agree. [Finite and leaked control checks](shuffle-break.csv).

**This rules out a hardware claim from the ideal calculation alone.** The proposed test would challenge the specified model at 2,560 points in 4,096 independent launches, conditional on the assumptions and an additional .02 adverse mean error. [Size below .00115 and power above .9949](shuffle-cost.csv). There is no evidence here that an experimental setup meets those assumptions. The next question is whether a calibrated limitation on the receiver can replace perfect continuous randomization.

## What survives

The geometry separates information about direction from information about energy. That helps identify which clues a surface can conceal. Both conventional photon counting and a model that sends a definite particle to a chosen arm predict the higher score for these particular probes. The calculation supplies no new rule for choosing the arm, and a result near that score would not establish a unique path through time.
