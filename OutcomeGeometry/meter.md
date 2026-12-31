# 35P · Can the detector tell us the size of a quantum?

[Research plan](../RESEARCH_PLAN.md) · [Proof, failed versions and error budget](meter-proof.md) · [Tests and data](meter-data.csv)

Draw two copies of a pulse. Smooth one drawing by moving a short distance into the [sheet spanned by its time history](../ActionScale/boundary.md). Faster oscillations fade more quickly. A bank of calibrated attenuators can make the same change to a real signal. Record the absorbed energy of every launch in joules, including zeros. No conversion to photon number is needed.

Now ask two questions. How quickly does the whole histogram of readings change as we turn the control? How widely do readings fluctuate at a fixed setting? Each answer, combined with the drop in average energy, gives a number in joule seconds. Those are the units of action.

**The first estimate can never exceed the second** for the regular probability paths in the [proof](meter-proof.md). If they agree over an interval and the means track the wave, the common answer $a$ predicts the whole energy distribution. In light of one color the meter reads multiples of $a$ times angular frequency. With several colors the predictions add as if independent, provided we ask only for the total. The same total can hide different internal allocations.

![Action inferred two ways. Two colors give one when calibrated alike. A single photon gives a varying local scale.](meter.png)

## A control that defeats a universal explanation

Take one photon and let it through 35% of the time. Compare a coherent pulse with the same average energy. Smooth both further. Every mean energy along the path still agrees. The single can give one or zero. The coherent pulse sometimes gives two or more. Its two action estimates are both one in our units. For the single they are .7552 and .7606. Even though the single passes the equality test **at every individual depth**, the common value drifts between depths. This is ordinary quantum optics. The inferred action is then a property of our procedure and source. Planck's constant has stayed fixed.

## A smaller laboratory question

Calibrate the scale with one color. At three times its frequency, keep the mean at three energy units. Record the average of $e^{-X/3}$ over **all** incoming triggers, where $X$ is the energy in these units. A coherent pulse gives .5315. A device paying twice the amount half as often gives .6490. With .003 total bias allowance, [741 independent launches](meter-test.csv) separate those two fixed predictions at under 1% error each way. This is a design calculation. Poor gain calibration can imitate a different scale.

[All 98 tables and 16 plots through this study](README.md#replay) were checked by rerunning their generators. No physical measurements were used.

**What remains.** Any positive scale works in the equations. A classical source of random payments can pass too. We have a consistency check across colors, with an additional efficiency condition. The next question is whether simple observations at both sides of a physical splitter can replace that condition.
