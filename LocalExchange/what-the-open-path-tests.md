# Why would a counter fire when we put a filter in?

[Research record](README.md#research-record) · [Replay](README.md#replay) · [Previous guide](what-the-shutter-misses.md) · [One pulse](../ONE_PULSE.md) · [Research plan](../RESEARCH_PLAN.md)

**A filter removes light. It can also move the pulse in time.** If the receiver looks only at the end of the pulse, the weaker, later signal can be the one it sees. This simple fact changes what we can infer from a famous test of correlations between two laboratories.

These results are mathematical and simulated. No measurement has been made.

## A small experiment with a precise ambiguity

Alice and Bob each have a choice of two polarizers or an open path, with one counter accepting both polarizations when open. They make their choices independently. On every pulse they keep both answers, including silence. Three choices each give nine combinations. Each combination has four probabilities, giving 36 entries.

Imagine an ordinary classical wave with an unknown time profile. If an open path gives the counter at least as much light **at every instant**, it is reasonable to test the hypothesis that the chance of a click cannot fall. Apply this to each possible pulse and detector state before averaging. The familiar name is *no enhancement*. Inserting a polarizer cannot help such a pulse trigger the counter.

This gives a prediction. Write $J_{12}$ for the chance that both counters fire with Alice's first polarizer and Bob's second, and $O$ for open. Then the [Clauser–Horne comparison](open-protocol.md) gives

$$
J_{11}+J_{12}+J_{21}-J_{22}-J_{1O}-J_{O1}\le0.
$$

For a particular weak source of matched photon pairs, the [standard quantum calculation](open.md) gives **+0.01275**. The answer uses the source brightness, two measured efficiencies, two dark rates and the optical settings. In each directly observed comparison, opening the path increases the average coincidence rate. The surprise appears when we combine those rates.

## The same data on fifteen cards

Before the choices, let the two labs draw a pair of instruction cards from a shared lottery. A card marked 101 means click with the first polarizer, stay silent with the second and click when open. The labs only need their own cards and their own settings. [Fifteen pairs of cards](exceptions-cards.csv), given the indicated weights for the weak source, match **all 36 probabilities exactly**. They also reproduce each laboratory's own counts regardless of the distant choice.

The catch is one unusual card pair. Alice gets 110 and Bob gets 100. Both would stay silent with the path open, even though a polarizer could give a click. This pair contributes two to the comparison. Ordinary cards satisfying the optical premise contribute at most zero. To make 0.01275 requires at least half that much weight in exceptional pairs. The rest of the table allows us to attain that limit.

**About 638 exceptional pairs per 100,000 draws are necessary and sufficient** for this particular statistical imitation. The [proof](exceptions.md) also shows when the shortcut of dividing by two fails. Nobody gets to read all three answers on one trial. This percentage is the minimum in a family of mathematical models, not an observed rate of detector failures.

This resolves a possible misinterpretation. A positive score challenges the stated optical order in a local model. The entire table in this example remains compatible with ordinary locality for these choices. Other experiments using other measurements can test Bell locality itself. The cards provide no explanation of quantum correlations in general.

[The wave construction](ordering.md) shows how far this distinction goes. For a finite list of ideal, time-aligned power measurements, compare each pair of settings over every possible input polarization. A monotone receiver can only produce cards respecting those comparisons. With enough freedom to shape the pulse in time, one fixed monotone receiver can realize **every** card respecting them.

## Where time and distance enter

![A delayed train with lower total energy can give more light in the shaded region](delayed.png)

To compare two time histories, treat them as arrows and ignore a common phase that this intensity measurement cannot see. The [angle between the arrows](delayed.md) bounds how much extra light the weaker path can deliver in all the time intervals where it wins. A pair of translated trains of flashes attains the bound. With a strict attenuation margin and a calibrated limit on counter sensitivity, the possible error falls quadratically for sufficiently small delays.

There is another way to protect the comparison. Imagine the receiver charging a capacitor from the incoming power and slowly letting the charge drain away. If the weaker signal always comes later, the open pulse can still have a head start when it arrives. At 98% transmission and at most 1 ns of extra delay, an exponential memory lasting 49.50 ns suffices in the ideal model. [The best possible mean lag](memory.md) is 49.4975 ns. The simple exponential is so close that the small gain hardly justifies a more complicated shape.

Two qualifications matter. The memory must act before the decision, and an early filtered pulse breaks the guarantee. A time constant measured in electronics that amplify an already completed detection tells us little about how the decision itself happens.

## What this teaches us about the larger goal

The [surface construction](../OpticalStates/route.md) uses a light history on a boundary to choose the smoothest interior. It measures a squared distance in units of action. We can now say exactly where that distance loses information for the timing test. Raise the optical carrier while keeping the pulse envelope fixed. The same counter sees the same power in each time window, while the surface cost of a delay can become arbitrarily small. An upper limit on frequency restores a bound. For a simple delay the spread of frequencies alone gives a shorter calculation.

The holographic question remains worth asking. What would a boundary description have to preserve to determine a particular detector record? This example says that one scalar surface cost is insufficient for a timing-sensitive counter. It leaves open more complete boundary descriptions. No shortcut through spacetime follows.

**Simplicity check.** The geometry reduces a search over receivers to a comparison of their impulse responses. That is useful. For predicting the actual coincidence table the conventional quantum description is simpler than a lottery over 15 arbitrary card pairs. We still lack a derivation of the physical response law, the individual persistent outcome and a fixed unit of action. The next [assignment](../RESEARCH_PLAN.md) asks what happens to the receiver's remaining memory when it has to reset for the next pulse.
