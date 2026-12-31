# 47Y · Hearing the sign and missing the time

[Proof](losttime-proof.md) · [Checks](losttime-check.md) · [Prior work](losttime-protocol.md)

The pulse is early or late. It points up or down. In the [one-output delay experiment](earlylate.md) we can now ask a reader to name **both** facts on the same trial.

In one numerical example the reader gives the wrong sign just **.0028%** of the time and the wrong arrival time **20.87%** of the time. It uses a protected partner for each measured mode and a costly joint measurement. Even an ideal reader with unlimited resources cannot bring the time error below **18.64%** for these two neighboring arrival times and this signal strength.

![Sign error falls toward zero as time error approaches a floor. With many possible arrivals, the success limit depends on pulse amplitude.](losttime.png)

## Two stairs make a short bump

Imagine imitating the output with light sent into the spare input port. As before, a pulse pointing up requires an upward staircase to mimic it. A downward pulse requires a downward staircase. Subtract them, and the heights still disagree however far out we look. An imitation gets increasingly expensive with longer observation.

Compare two upward pulses instead. The second staircase starts later but reaches the same final height. Subtract them, and only a short bump remains. **A finite imitation can always hide some timing information.** The question of when the bump moved is closely related to the standard quantum problem of finding the point where a source switches states.

With many possible arrivals, the worked amplitude gives a limiting probability of about **62.07%** for naming the exact time. This result allows the reader more preparation energy and a longer observation interval for each finite set of possible times before making that set larger. At a fixed total budget even the guarantee about the sign fails.

The geometric shortcut is subtraction of two staircase profiles. Ordinary optics then calculates the overlaps of the imitating waves. The model has no hidden detection clock and does not explain why an individual record is obtained. It describes a specified communication experiment.
