# Which distance does a wave minimize?

[Research plan](../RESEARCH_PLAN.md) · [Evidence and code](README.md) · [One detector signal](one-signal.md)

Imagine three occupied seats, each facing an empty one. We want exactly one move across the aisle, with the three alternatives able to interfere. Where should we start if we want to finish as quickly as possible?

The best head start by **overlap** is to turn each pair of seats partway. We would already pass a test for the desired wave on four ninths of trials. But the fastest start is to make one full move. This passes only one third of the time at first. The advantage comes from what can happen next. An exchange can move that one promotion directly to either of the other two pairs. The closer preparation needs an additional change involving all three particles. No single pairwise interaction can do that.

![The nearest independent preparation needs more time than the direct exchange](detour.png)

## Three distances that answer different questions

| Question | Geometric calculation | What we still have to specify |
|---|---|---|
| How different are two light histories? | [Fill a surface from its boundary](clock.md) and minimize its integrated squared slope. This weights spectral energy by inverse frequency. | A calibrated time coordinate and measured waveforms. The auxiliary surface is a mathematical representation. |
| Which available input looks most like the desired state? | [Maximize overlap](whichwave.md) or minimize the angle between rays. | The state space, the available inputs and a projection measurement. |
| Which input reaches the desired state fastest? | [Follow the allowed transfers](detour.md) while charging for half the spectral energy range times elapsed time in units of $\hbar$. | The physical interactions, allowed controls and the energy budget on the entire sector. |

The first quantity has units of action. The other two are dimensionless. None by itself is the action delivered to a detector. A shorter arc in these calculations says nothing about a shorter journey for light in spacetime.

## Where the simple rule works

For a free source, the [near-perfect wave condition](nearshape.md) sharply restricts pulse shape. With pairwise interactions, a larger class opens up. For up to three paired orbitals, take the probability $p$ of passing the target test with the **best single move**. The [least preparation cost](oneangle.md) is exactly $\arccos\sqrt p$. Even [unobserved extra orbitals](helpers.md) cannot shorten it under the same whole-system budget. This is a useful simplification of a quantum control calculation.

[Four pairs break that rule](fourlinks.md). The same links act more strongly with two promotions present. Budgeting the whole device prices that possibility even on a path that uses only one. A requested angle of 0.20 requires at least 0.21259 in the explicit example. [One traveling density wave](lastterm.md) has precisely the amplitudes needed for this counterexample. Known matrix methods supply the pulse. Whether a physical source can perform its orbital operations locally in time is open.

## What would we try first?

Compare the energy splittings of the same three balanced exchange links with one and two promotions in a four-pair simulator. The predicted ratio is $2/\sqrt3$, about 1.155. This tests the cost of that specific device. The [direct success test](fourlinks-check.md) for arbitrary controls demands much tighter calibration.

For a different question, whether independent fermions alone could have made the wave, [four settings with six occupation flags](six.md) or [three settings with two totals](totals.md) suffice for a three-pair example. Keep every launch. A fully independent source can give a perfect apparent match after discarding five ninths of the data.

## What has been assumed?

The preparation calculation uses five physical inputs. These are fermionic occupation rules, a filled reference and freely chosen initial determinant, the wave-to-orbital correspondence, a class of allowed controls and the spectral cost convention. The fluctuation and success tests further use the quantum probability rule and a calibrated analyzer. The time and width of the pulse are adjustable. No extra adjustable probability law was fitted. Ordinary quantum mechanics uses these same inputs. The geometry reduces the optimization in selected cases without reducing the number of physical postulates.

These studies are proofs, examples and simulations. They neither derive the action unit nor select one permanent record. They give no experimental departure from quantum mechanics. The [next comparison](../RESEARCH_PLAN.md) returns to boundary data and asks which of these costs an intensity measurement can identify.

[Replay 51 tables and eight figures](verify_shapes.py) following the [repository instructions](README.md#replay).
