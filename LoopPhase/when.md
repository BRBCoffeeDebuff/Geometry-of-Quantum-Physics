# 29T · How soon could a surface know the exact arrival time?

[Research plan](../RESEARCH_PLAN.md) · [Literature and protocol](when-protocol.md) · [Technical proof](when-proof.md) · [Table](when-data.csv)

Imagine eight possible arrival times on a dial. A recording surface can print a time or say **undecided**. An exact report must be right whenever the input is a single named time. How often could it have printed an answer by now?

**One dim output can bound the answer.** Send a wave evenly across the eight times, each with a secret phase. Undo the phases after the recorder. Combine the times so the first output adds all eight contributions, while the opposite output alternates plus and minus. With no disturbance that opposite output stays dark.

In the model below, after four units of waiting time the opposite output receives **1.373%** of all launches. Multiply by eight. At most **10.98%** of trials could already carry an exact label. A perfect time label removes the relative phase. On that fraction of launches all eight outputs then have equal average probability. Even a clever recovery cannot give a negative contribution on the other launches to cancel that light.

![The dim opposite output limits the exact label rate. A coherent observer can reach the optimal curve at all scheduled checks. Resetting after failures loses information.](when.png)

## What happens when we ask again?

Use the [single-surface model](distance.md) with pointer states around a circle. The rate $\lambda$ sets the unit of waiting time $1/\lambda$. This is the delay **after marking**, separate from the arrival slot itself. Interference between distant times fades faster than interference between neighbors.

Check once per time unit, for eight units. Each time we ask, there are three possibilities for the apparatus.

| Procedure | Exact reports by the last check |
|---|---:|
| Apply random phases and never print a time | 0% |
| Make a fresh optimal attempt every unit and forget the unresolved evidence | 1.27% |
| Keep the unresolved quantum state between checks | 41.50% |

All three give the **same unread wave** at each checkpoint. In the last procedure, an unsuccessful attempt leaves a quantum memory that still contains partial information about all eight possibilities. Combine it with the next probe. The [construction](when-proof.md) reaches the one-time bound at every scheduled check with one protocol. No special last check has to be announced. A strategy that throws away the failed probe is a deliberately weak comparison. The calculation leaves open what other strategies with only classical memory can accomplish.

## Four random waits give the same limit

For eight times, one ideal device can reach the whole curve continuously. Start a timer, advance the recorder when it rings, then start the next timer. The four independent waits are exponential, with respective mean durations about **1, 1.17, 2 and 6.83** in the chosen units. After each ring update a quantum mark, controlled by which time mode the wave occupies. At the fourth ring the marks are perfectly distinguishable. Read the register then.

The mean total wait is eleven units. It is finite, yet no finite deadline guarantees success. The construction uses a classical stage controller, a quantum register, access to the time modes, ideal instantaneous updates and a final quantum measurement. The clock rate, measurement rule and one actual readout are inputs. A passive surface of finite interaction strength is a separate problem.

There is a useful picture behind these times. A mathematical walker starts at the first Fourier output and moves randomly to neighboring outputs. The least likely place to find it is halfway around the dial. The fraction of trials on which an exact label could already exist is the smallest output probability times the number of outputs. A classical result about mixing gives the four timers. These steps take place in the calculation of interference. There is no evidence of light wandering around the dial or minimizing a travel time.

## What could an experiment rule out?

Allow wrong labels as well as inconclusive reports. Suppose the recorder claims that by four units it has correctly identified at least 40% of all uniform named arrivals and mislabeled at most 0.1% of all arrivals. Every remaining trial can be undecided. The same apparatus must be used on the coherent probes. The [noise-tolerant inequality](when-proof.md) requires at least 3.7646% in the opposite output even allowing misrouting.

**Primary test.** At most **18 opposite-output results in 829 independent launches** rejects that joint claim if the completed opposite-output probability is calibrated within .001. The [exact binomial tails](when-cost.csv) give size below 1% and power above 95.8% for the model's 1.373% target. There is no requirement to inspect the early printout during these launches. A positive result excludes the claimed reliability and coverage together. It cannot tell which one failed, or determine the actual recording time.

Use a trusted eight-mode single-excitation preparation or equivalent finite register. Choose all eight phases independently from four quarter turns. The analyzer after the recorder receives the private settings. Count every launch, assigning an independent uniform output on a missed or out-of-basis result. Calibrate source bandwidth and phase, leakage of the settings, interference, timing, detector efficiency, dark events, multiple excitations and reset on independent runs. A device told the phases could measure perfectly and reprepare the probe. Even 10% neutral misses raise the target rate to about 2.49% and lower simulated power to about 33%. These [broken controls](when-trials.csv) show why the budget matters. The stated power requires the calibrated completed rate. No apparatus was run.

## What became simpler?

A single measured output bounds an entire possible history of perfect reports at that deadline. The conventional calculation diagonalizes a matrix of overlaps. The dial picture makes the smallest eigenvalue and its dependence on the number of modes easy to see. At a fixed coupling rate the best mean wait grows approximately as the square of the number of modes. At fixed neighboring contrast decay rate that growth disappears. Varying the number of software bins does not by itself change the coupling.

This is a bound on what **could** be measured, plus examples attaining it. The phase-only device makes it impossible to infer that an early record exists from the wave alone. Neither the probability of a single realized result nor the amount of action deposited was derived.

## Replay

[Timing solver](when.py) · [Staged recorder](when_stage.py) · [Figure](when_plot.py) · [Mean times](when-means.csv) · [Scheduled checks](when-sequential.csv) · [Reset comparison](when-reset.csv) · [Waiting samples](when-sampling.csv) · [Stage weights](when-stages.csv) · [Channel check](when-stagecheck.csv) · [General instruments](when-channels.csv)

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B LoopPhase/when.py
OPENBLAS_NUM_THREADS=1 python3 -B LoopPhase/when_stage.py
python3 -B LoopPhase/when_plot.py
python3 -B LoopPhase/verify.py
~~~

Seeds 2912201–2912203, identity tolerance $10^{-9}$. The [index](README.md) pins versions. The [proof](when-proof.md) records a numerical failure and the independent precision check.
