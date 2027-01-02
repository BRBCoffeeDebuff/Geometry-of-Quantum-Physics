# How far must the memory move?

[One pulse](../ONE_PULSE.md) · [Previous guide](what-a-list-can-hide.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**The time available for a wave to change can matter even when we see only two detector readings.** Here we study a private wave that a proposed detector reuses. Fix its total strength, remove the common phase and represent the remaining two coordinates by a sphere. Latitude measures the balance between modes. Longitude measures their relative phase. Give the detector a rule that reads A in the northern hemisphere and B in the south.

Start uniformly, record the first answer, let the wave move, then record the second. Both inputs have balanced settings. Independent preparations give four equally likely pairs. Can the same private wave reproduce that result without time to change?

## The quarter that has to stay

Imagine each state can move at most 60° during the reset. Stop the motion when half the allowed angle has been used. Every point more than 30° north of the equator at that moment had to start in the north. It also has to finish there. The protected region occupies a quarter of the sphere.

If the motion preserves uniform area, all those points count toward AA. Give the wave less than 60° and the protected area grows beyond one quarter. **Two independent answers then become impossible in this model.**

![The three curves show minimum AA frequencies under three different restrictions. The right panel shows why checking only the endpoints misses crowding.](middlecap.png)

## What counts as a possible motion?

| Motion allowed for the private memory | Least angular budget for independent balanced answers |
|---|---|
| [Only the starting and finishing populations have to be uniform](angularbudget.md) | 30°. A swap works but crowds the middle of the trip. |
| [All intermediate populations stay uniform and paths may pass through each other](middlecap.md) | 60°, attainable. |
| [One smooth reversible area-preserving field](smoothturn.md) | Strictly above 60°. There are motions as close to 60° as desired. |
| Ordinary linear two-mode mixing | 90°. The sphere turns rigidly and two perpendicular hemisphere cuts give four equal regions. |

The smooth case is a warning for any account based on minimization. **The lower limit exists even when there is no smooth shortest motion.** Getting closer can require increasingly fine control over phase.

## What a clock could decide

An independently measured upper angular speed multiplied by the whole time available gives an angular budget. For example at .75 radians, about 43°, the continuous uniform model predicts at least 31.68% AA. Two independent excitations in the usual quantum model give 25%. Fresh classical random numbers give 25% too. [The proposed count comparison](middlecap.md) keeps missed events and describes the calibration needed to challenge the closed memory. No experiment has established these assumptions for a photon detector.

This is a distance in a space of wave states. It cannot be converted into a flight distance for light without a physical law linking those spaces. A boundary description of the wave leaves the same question of how quickly its controls can change the state. The construction still assumes the threshold and does not derive a fixed action, a source or a lasting record.

## Where simplicity stands

The middle cap gives a short explanation of why a particular detector might retain correlations. For calculating the quantum probabilities alone, the product rule is shorter. A more discriminating experiment would bound how differently nearby phases can move, in addition to measuring speed.
