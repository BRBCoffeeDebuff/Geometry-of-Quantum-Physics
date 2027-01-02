# What does a detector mark tell us?

[Research plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Research record](README.md#research-record) · [Previous guide](the-price-of-a-clock.md)

**Which arm fired? How much energy stayed there? Which frequency should we divide by to get an action?** It is easy to treat these as three ways of asking the same question. The answers can come apart.

## 1. A mark can keep a secret

Give two receivers sixteen units of energy. Each shows the same arm, lights up at the same time and holds its mark just as well. The first keeps eight units in its local store on every successful write. The second keeps four or twelve, equally often. The remaining energy goes into another part of the receiver. Even the average local energy agrees.

![Two receivers produce identical visible traces but divide the energy in different ways](sameflag.png)

This is an [exact construction](sameflag.md). A rotation inside the hidden part of the apparatus preserves the total energy and changes how the two stores share it. Repeating visible readings or interfering the returned wave with a reference cannot reveal the difference. A control that acts on the local stored energy can. A description on a boundary would face the same question. Which operations on that boundary tell us where the energy remained?

## 2. A short flash has more than one frequency

Imagine an instrument so precise you could tell which of two lamps produced a short flash just by reading its energy. The more the possible flashes resemble each other, the less often that perfect identification can work. Measuring their closeness means comparing their **whole wave histories**. It does not mean finding a shorter route in physical space.

For two [specified pulses](fractionalspread.md) the overlap is .84147. The perfect identification rate, if equal for both, is at most 15.85%. If they leave marks 90% and 80% of the time, the energy divided by the nominal angular frequency must vary by at least 3.91% of its mean, measured by the standard deviation. This is a sharp conditional consequence of the usual rule for quantum measurements. It does not contradict the relation between energy and the particular frequency found within a pulse.

## 3. A test for the frequency inside the flash

Use a source with two known tones. Change the delay so that the relative phase scans a full turn. Send an ordinary pulse and two versions with calibrated frequency filters. Count every launch and measure the energy that actually stays in the designated store. [Three scores](spectralmatch.md) test a proposed common action. A false match can pass at one launch time because the errors cancel.

![Varying the time reveals a wrong energy. Nearly coincident tones can defeat a short scan](spectralmatch.png)

For the simplest engineered comparison, give the two tones angular frequencies .25 and 2.25 in chosen units. The full beat period is $\pi$. In simulation the incorrect intermediate payment gave an average score of .05668 against a rejection threshold of .01037. A correct response gave zero in the exact calculation. The threshold assumes the calibration and sampling budget in [75Z](spectralmatch-protocol.md). This tests a particular receiver. A counter that only lights up cannot supply the energy data.

## If the energy is hard to read

| Access available | What can be tested | Main trap |
|---|---|---|
| A known total and the inverse write | [Four hot and cold return rates](warmreturn.md) test constancy | Correlated preparations can imitate variation |
| A steady loop | [A complete return](forwardecho.md) can replace the inverse for this comparison | The visible flag alone cannot certify return |
| Variable total, one calibrated blank and an inverse | [Three temperatures](blanktherm.md) can locate a single amount | Rare partner states can hide half the writes |
| Fresh independent copies of the local store | [Forward comparisons](localcopy.md) can check several colors together | Internal degeneracy and rare marks weaken sensitivity |

## End-to-end assessment

**Proof.** The geometry gives a useful precision limit and a counterexample to reading a local amount from an arm label. It separates two different meanings of frequency.

**Simplicity.** A single distance between histories is enough for the two-pulse bound. Conventional quantum measurement theory already gives it. The auxiliary thermal methods cost more than direct energy measurement when that is available.

**Physical prediction.** These are proofs and synthetic data. The proposed tests challenge specific preparations and receivers. No new action constant, physical time dimension, holographic storage law, rule selecting an individual result or departure from quantum mechanics follows.

The next task is to compare an energy match with the ability to tell when a pulse arrived. Seek a bound using just the actual pulses in the experiment, since a nearly invisible frequency pair can make reconstruction of an entire instrument unreliable.
