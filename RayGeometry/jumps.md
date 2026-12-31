# 34Y · Split a path and put it back

[Research record](README.md) · [Prior work and comparison](jumps-protocol.md) · [Proof and checks](jumps-proof.md)

The [previous attempt](diffusion.md) had a wave wandering continuously toward a single detector. What if it can change suddenly? Try an experiment with two paths carrying equal amplitudes. Divide the first path between two parallel tracks. Run the proposed selection step. Undo the split. Interfere the restored path with the second path.

**If the two tracks keep their original proportions, the splitter puts them back perfectly.** Otherwise some light emerges from the unused port. That part loses its opportunity to interfere with the second path. Keep it in the calculation. Score the plus port as one, the minus port as zero and the unused port as half. This reads interference without favoring a particular amount in either arm.

Suppose all three promises hold.

1. Combining equivalent path labels leaves the same probability law for the totals, at the same time. Empty paths stay empty.
2. On each run the wave has the new shares and keeps the relative phases of its occupied paths. The law of its shares depends on the incoming shares.
3. Mixtures with the same input density matrix give the same mean output matrix, just as in ordinary linear quantum theory.

Then the mean interference score must stay the same when we add the two tracks. Every change of proportion can only lower the score while the other arm is occupied. So the proportions have to stay fixed whenever there is something left to interfere with. Apply the same reasoning to every choice of the two tracks.

**At the chosen time either the shares are exactly as they started or one path has everything.** There is a common probability of no change, independent of the incoming wave. The probability of ending in a particular path is the remaining probability times its initial share. This conclusion requires no diffusion equation, no predetermined end time for each run and no choice of a noise spectrum. The [argument](jumps-proof.md) even covers a binary device, provided it belongs to this family of refinable devices.

## A tempting alternative that fails

Make two independent random draws using the input shares. Give each drawn label half the wave intensity. The totals still respect all regroupings. When the draws choose opposite arms they can interfere. If one arm was divided in two, its draw went down only one of the tracks. Undoing the split now recovers only part of that wave.

| Balanced preparation | Mean plus score |
|---|---:|
| One path in each arm | 75.00% |
| First arm divided equally and reunited | 67.68% |
| Complete projection or unchanged wave, calibrated to 75% unsplit | 75.00% in both |

![Loss when a track is divided and reunited for different sampling rules. A separate grid search shows that small measurement errors allow intermediate shares.](jumps.png)

The conclusion is exacting. In a finite search with all the tested coherences accurate within .001, a distribution could still put **43.5%** of its mass on substantially changed, incomplete transfers. The computation supplies actual distributions that fit these few tests. It gives no bound for all possible apparatus.

## Remove a premise

A weak path meter can return partially changed shares, with relative phases intact and ordinary quantum probabilities. It learns about particular labels. Grouping the labels changes how much it learns. Alternatively randomize the signs of the outgoing amplitudes after the two draws. Then all interference vanishes on average, just as after complete path selection. Without a record we cannot tell these two histories apart from their averaged output. The two-draw rule uses the input probabilities and is easy to program for known waves. We have yet to establish whether its internal changes could be the states assigned by a physical observer reading a meter on a single unknown input.

## What to measure

Interleave the original and subdivided arrangements. Launch a calibrated equal-frequency path qubit or a bounded, normalized classical wave in a programmed analogue. Count every trial including side-port returns. Randomize the timing relative to instrumental drift. Check path transmissions, phase alignment, detector gains, mode overlap, the unsplit rate and unwanted information about the split using separate runs. A physically different detector may dephase the two arrangements differently even under ordinary quantum theory. A passive lossless splitter with no selection must give a score of one in both arrangements.

For the single frozen difference, unsplit minus subdivided, use [4,077 independent attempts per arrangement](jumps-test.csv) at total systematic uncertainty at most .003. Reject zero above the tabulated midpoint .03661165 or the two-draw prediction below it, at .01 one-sided risk per law. Require the entire range compatible with unresolved readings and losses scored from zero to one to cross the threshold. The risk assumes the calibration allowance holds. Other split ratios are checks. This test addresses the chosen apparatus and rate matching. No new fundamental selection process has been observed.

The ordinary description is shorter. Randomly either leave the wave alone or measure its path. Ignoring the result multiplies all coherences by the chance of leaving the wave alone. The geometry explains why those choices exhaust one particularly restrictive family. It leaves randomness, the rule for initial shares, the clock and the physical existence of a record as inputs.
