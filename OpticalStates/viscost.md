# 48W · One bit of timing protects a fragile inference

[Earlier setting rule](visibility.md) · [Protocol](viscost-protocol.md) · [Proof](viscost-proof.md) · [Checks](viscost-check.md)

Suppose we can mark which way light travelled, but only faintly. The fringes barely change. We want to know how often exactly one photon entered the instrument. How much can a small error in the measured probabilities mislead us?

**Recording whether each arrival was odd or even changes the power of the error.** For a source with at most four photons, shrink the available range of squared marker overlap tenfold near perfect interference. The worst amplification eventually scales up a hundredfold for total counts, but only tenfold for separate odd and even counts. At a cap of eight the two powers are four and two.

![Shaded ranges between hard examples and inversion bounds for four and eight photons](viscost.png)

Dashed lines come from preparations that make this problem hard. Solid lines are bounds supplied by explicit recovery methods. They describe sensitivity of precise probability tables. They are not trial counts.

Consider a four-photon cap with squared overlap between .875 and 1. Even with arbitrarily many marker settings, changes in total probabilities can be amplified **at least 3,592 times** when translated to a change in the incident single probability. With two time groups a specific linear inversion has a factor of about **185.4 or less** at two settings. Both assume ideal counting and calibrated overlaps.

The reason is simple. An exchange of two arrivals can imitate a change in the total. Hiding the same kind of change from a clock that separates odd and even arrivals takes four photons. Fewer such cancellations can fit under the same photon budget.

These are worst cases for small errors. Some pairs of preparations remain easy to separate. A detector that can also watch the other beam should consider that simpler option. And a source without a reliable number ceiling needs another analysis.
