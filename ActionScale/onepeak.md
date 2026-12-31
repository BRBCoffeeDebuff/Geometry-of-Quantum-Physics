# 33N · The clock can divide one continuous pulse

[Research index](README.md) · [Comparison agreed before computing](onepeak-protocol.md) · [Proof and resource costs](onepeak-proof.md) · [Seven unsuccessful designs](tent.md)

We were trying to make two separate peaks in a pulse. The receiver had to give one reading between them and another after both. Producing a sharp dip took too much peak power.

**Remove the dip.** The clock already tells us when the first reading is due. Let the running wave coordinate reach its maximum at that instant. One triangular peak supplies a stronger test of the two readings and a gentler demand on the source.

![One peak in the action coordinate and the signed field required to make it. The predicted ranges for the weaker of two calibrated responses remain separated after accounting for errors.](onepeak.png)

## What a receiver could report

Send one coherent waveform at a time, randomly choosing one of two opposite signs. The receiver must leave a readable number at the first deadline and another at the second. The second can use the first. Measure how far the mean of each reading shifts between signs compared with the noise. Normalize each shift to the best sensitivity possible if that reading were the only one needed. A value of 1 means it matches the separate optimum.

Compare two precise models of the same experiment.

* **One causal quantum receiver.** At least one normalized response is at most **.97902**. The early and late measurements use incompatible field components. The bound allows the device to store quantum information between the two times.
* **A classical recorder with simultaneous access to the noisy signed wave.** Use the same Gaussian fluctuations and the [specified finite weights](onepeak-weights.csv). The normalized responses are .99581 and .99703. The model lets the two weighted values coexist without disturbing each other.

The same individually calibrated readings are feasible in ordinary quantum optics on **separate** launches. The conflict concerns simultaneous access on a single launch. A classical receiver with backaction, extra noise or limited access can fall below the claimed classical responses.

## How to try to disprove the models

Use one calibrated traveling channel. Choose signs with amplitudes $+.5$ and $-.5$ of the [template](onepeak-wave.csv). Calibrate the phase reference, emitted history, gain and unit noise of each readout independently. Check mean linearity, constant Gaussian noise, cross-talk, missed launches and absence of any extra copy or signal label. The template extends beyond the plotted times. Its full formula appears in the [proof](onepeak-proof.md).

Use **315,178 independent launches of each sign**, retaining both numbers on every launch. Divide the two absolute mean differences in vacuum standard deviations by $\sqrt2$ and 2 respectively. Score the smaller ratio. The statistical and systematic allowances of [33L](retain.md) are .005 and .002 jointly per normalized response. They require advance calibration of the source shape and receiver. Any residual uncertainty in the theoretical ceiling must fit within that budget or reduce the separation.

| Predicted score including the error allowance | Meaning of a contradiction |
|---|---|
| At most .98602 for the quantum model | Higher scores challenge the one-copy causal experiment, input and calibration assumptions |
| At least .98881 for the specified classical readout | Lower scores challenge the assumption that both finite readings are available without disturbance |

Use the [unrounded limits](onepeak-joint.csv) in an analysis. A score in the gap challenges both descriptions. Audit the apparatus and uncertainty first. The 99% simultaneous coverage is for this prospective pair of responses. This is a follow-up design after failures, without experimental data or a claim of demonstrated sensitivity. In particular, the two sharp filters cannot simply be placed side by side on a quantum field. A proposed physical recorder must specify how both numbers are produced. Comparing the separate filters on different launches cannot by itself test the joint prediction.

## A tiny dip can still consume a pulse's worth of energy

On a graph the old waveform looks more and more like the new one as the dip narrows. Yet the old field needs an increasingly sharp spike. Its total energy approaches **twice** that of the undipped pulse even as their action distance goes to zero. Removing the dip costs no sensitivity in the limit.

The new unit template needs 1.324 energy units and a peak field of 1.382, within the chosen limits of 8 and 6. The exact ideal early readout still requires arbitrarily high frequencies. The [finite approximations](onepeak-meter.csv) clear the specified .993 individual target with finite mean frequencies. Full hardware cost, finite bandwidth and sufficiently accurate calibration remain open.

## What this contributes to the geometry

One quarter turn of a real history tells us which two readings can conflict. One ordinary projection gives the exact loss when the earlier reading is perfect. A continuous pulse makes the calculation simpler. Standard quantum mechanics predicts this same conflict. The argument assumes the quantum field and its measurement rules, and leaves the individual choice of a detector and the universal action scale unexplained.

[Source calculation](onepeak-data.csv) · [Finite joint comparison](onepeak-joint.csv) · [Narrowing dip](onepeak-notch.csv) · [Solver](onepeak.py) · [Plot](onepeak_plot.py) · [Replay](README.md#replay)
