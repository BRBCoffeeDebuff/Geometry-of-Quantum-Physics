# Can a timestamp tell us where light went?

[Research plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Previous guide](what-an-answer-proves.md) · [Replay](#replay)

**Yes, the detector can put that information into the time of a report.** Even a smooth exponential waiting curve can hide it. Before interpreting a timing pattern as a path taken by light, we need to establish what the detector itself could do.

## A prediction you can make by eye

Consider three arms. Let a meter listen only to red, then only to green, then only to blue, and repeat. Make every tick equally likely to give the first announcement. On half the launches the meter stays silent. Each color gets a sixth of all launches. If I give you a perfect timestamp for a report, you can name the color every time. If I give you just the cycle, you can only guess.

A separate interruption experiment recombines the three arms before any announcement and checks for the original wave. The exposure imbalance within any one cycle gets smaller as we fit more cycles into the same time. The wave can pass that check almost perfectly while the timestamp still gives away the color.

[59M](timeblur.md) explains the importance of clock resolution. With 3,072 ticks, spreading each timestamp uniformly over a quarter of the run reduces the largest joint probability discrepancy from 1/3 to 0.000145. Delaying every timestamp by a known second preserves the entire discrepancy. We keep the silent trials and all late records.

## Which surface belongs to the experiment?

The project's [time geometry](../ActionScale/boundary.md) takes a boundary history and finds its smoothest extension. The choice of boundary changes the physical question.

| What we put on the boundary | What the minimum measures | What happens to fast changes |
|---|---|---|
| The running integral of a real field that drives a meter | Wave action, with energy divided by angular frequency | [59N](rotatingdrive.md) keeps the timing clue at fixed energy while the action approaches zero. |
| A periodic amplitude whose intensity gives the event density | Mean harmonic order for a spectrum starting at zero | [59P](ringarrival.md) limits the timing clue at bounded mean. A weak high harmonic gives the sharp power. |

For the first row an extra measurement of root mean square frequency changes the conclusion. With a calibrated quadratic response and a balanced finish, [59O](frequencycap.md) proves a fourth-root bound in the mean interruption error. The second row gives a sixth root. Both powers are sharp in their respective models. A smoothest surface cannot tell us which physical quantity to write around its edge.

This is a useful instance of reconstructing an interior cost from boundary data. The surface is an auxiliary solution of an energy minimization problem. No observation here requires a second physical time direction, a shortcut for light or a gravitational holographic dual.

## Remove the external timing program

[59Q](selftimer.md) uses a counter with only two internal levels per arm. It begins in a fixed state. The levels beat against each other. A fixed interaction lets the rhythm show up in which arm fires first. Bound its starting excitation above a floor and the starting rate of reports. The discrepancy from independent labels then falls at worst as the sixth root of the random interruption error. A second clock assumption about the event waveform has dropped out.

[59R](hiddenstart.md) defeats a tempting simplification. The counter starts at zero excitation. A third, very strongly watched level destroys an energy cancellation while taking very little probability. The surviving meter becomes highly excited.

![The waiting distribution looks increasingly ordinary even as the timing clue persists.](hiddenstart.png)

In the 256-cycle calculation the probability distance from exponential waiting is **0.00195**. Keeping the labels gives a discrepancy of **0.15061** from assigning independent fair labels to those same times. These distances compare different pairs of experiments. Neither is a measured deviation from quantum theory.

[59S](silentbudget.md) replaces the instantaneous calibration with a check on **what the meter holds during the wait**. Keep the first unresolved bin as possible error. On separate launches interrupt at random and measure either the remaining excitation or the return of the original wave. With bounded time-integrated excitation, negligible probability of immediate reports and vanishing interference error, the timing clue must vanish. A finite-window inequality gives the allowance for an unresolved beginning. With an early count probability bounded by a fixed rate times elapsed time, the sixth root is again sharp.

## What is the simplest explanation?

In the two-arm example the standard calculation keeps two complex internal amplitudes on each arm. The squared length gives survival. Its negative derivative gives the first-report density. Recombining the two surviving vectors gives the interruption probability. The same amplitudes give the internal energy. An ordinary random choice of arm and its corresponding waiting law predicts the full timestamp table too, although it needs a separate rule for the interference experiment.

The surface calculation helps explain why making the drive faster can *decrease* its action. For the complete counter the conventional amplitude calculation is shorter. Adding a surface did not remove any of the four physical inputs to that example, namely the common preparation, the two internal generators, the loss operators and the rule turning squared lengths into probabilities. Energy in joules also needs a scale. The readouts are time with arm or silence, an interruption outcome and the remaining excitation. None of these equations explains why one detector receives a universal fixed amount.

## Smallest useful test

Use [one preselected oscillation frequency](selftimer-check.md). Multiply the cosine at the first timestamp by the sign of the arm. Score silence as zero. In the sixteen-cycle example the predicted mean is 0.115. Independent balanced labeling predicts zero. With 2,000 independent trials and total calibrated bias at most 0.01, magnitude above 0.071 rejects that independence model at the stated 5% level. This is a proposed apparatus check. The [general inequality](silentbudget-check.md) is too conservative to test economically in this example. None of the seven studies used laboratory data.

**Next** · Can a meter that conserves energy together with its record generate the same timing pattern without an external phase reference? Check what makes a timestamp available and what happens to the energy of a persistent mark on reset. Any answer must preserve the difference between a continuous wave cost and a fixed payment per outcome.

## Replay

~~~sh
python3 -B OpticalStates/verify_timing.py
~~~

The [isolated replay](verify_timing.py) reproduced ten tables and seven figures byte for byte with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8 and mpmath 1.3.0. No random seeds. Each reader note links the prior-work screen, source checkpoint, proof, controls and data. See the [environment instructions](README.md#replay).
