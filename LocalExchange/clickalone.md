# 87D · The click alone cannot save a seed

[Index](README.md) · [Prior work and test design](clickalone-protocol.md) · [Program](clickalone.py) · [Data](clickalone-data.csv) · [Conditional controls](clickalone-trials.csv) · [Certificates](clickalone-cells.csv) · [Direct checks](clickalone-truth.csv) · [Replay](README.md#replay)

**Let the click kick the wave as hard as you like.** If the same click gives the same rule for the kick regardless of where the splitter dial was set, this cannot save even one starting state. For two possible settings and three launches we still need 27 possible starts. Sending the setting back as well lets 24 suffice.

![A correct tally for all 27 possible words with click feedback. When a setting is also available, three empty cells masquerade as full.](clickalone.png)

## Assumptions and claim

Use $m-1$ interior settings at cumulative widths $c_1,\ldots,c_m>0$ summing to one, with rank bin $k$ giving A at cut $i$ exactly when $k\le i$. The seed is independent of the prescribed settings. Permit any deterministic evolution using the full seed, step and **previous labels**. No evolution or rank may access settings except through those labels. This excludes analog recoil that depends on the size of the gain even for the same click. Make no invertibility, stationarity, small-disturbance or smoothness assumption for finite menus.

Suppose every prescribed program of $n$ settings gives the product label probabilities of independently prepared single excitations through ideal splitters. This is also the prediction of fresh classical ranks. The minimum discrete seed support is still $m^n$ and minimum seed entropy is still $nH_2(c)$ bits as in [87A](howmanyseeds.md). If we know only a single program, the conclusion does not follow.

## The subtraction that works despite back action

For three bins, ask for the A rate at the high cut minus the A rate at the low cut. This isolates the middle bin. The wave can be different after A and B. Crucially, **both terms used A**. One can take the same difference on later observations even if A transformed the wave substantially. To isolate the top bin, use B at the high cut alone. One never needs an endpoint setting.

Here is a full proof. For a fixed seed, consider this mathematical way of walking the apparatus through time. In bin $k<m$ follow the A update, and in bin $m$ follow B. This is well defined since each named branch is attainable. It associates one and only one bin word to each seed. We use this walk to define sets of seeds. No laboratory controller needs to inspect a hidden bin.

To measure the mass of a candidate word, fix the corresponding label string. For each coordinate use these linear combinations of **joint string probabilities**, expanding by multilinearity over the independently prescribed settings.

| Desired bin | Label held fixed | Setting combination |
|---|---|---|
| 1 | A | cut 1 |
| $1<k<m$ | A | cut $k$ minus cut $k-1$ |
| $m$ | B | cut $m-1$ |

For a given seed, along the stipulated label string each rank is independent of the cuts chosen in the expansion. The indicator of getting the string is the product of the step indicators on that path. If a path becomes impossible the product is already zero, so further ranks may be assigned arbitrarily there. Distributing the subtractions gives exactly the indicator of the candidate bin word under the walk. This proof of the reconstruction works even when the target probabilities are wrong.

Under product probabilities, applying the same subtractions gives $\prod_t c_{k_t}$ for every word. The word is determined by the seed, proving both lower bounds. Storing independent bins attains them. For equal widths one can make the updates visibly label dependent by cyclically shifting each unused digit according to the preceding labels. The next unread digit stays conditionally uniform.

## Consequence for a smooth retained wave

If *all* interior gains are available, use the A branch at every step. Its joint lower-cut probabilities must equal $\prod_t p_t$. Sending all cuts to one shows the all-A branch can be followed for almost every seed with some interior cuts. Its counterfactual rank vector is uniform on the cube. If the seed space has finite smooth dimension $d$ and each fixed-branch rank vector is locally Lipschitz on its feasible open patches, the [volume argument](howmanyseeds.md#finite-dimension-and-finite-precision-are-different-assumptions) rules out $n>d$. The A branch alone suffices. Discontinuities at a decision boundary do not rescue smooth motion within a branch. This conclusion requires the feasible patches to cover almost every seed on that branch.

A two-mode wave at fixed action with unobservable overall phase has two real coordinates. Three launches are already too many under those assumptions. The [gain-controlled baker map](polememory.md#ways-to-evade-the-argument) sees the cut value inside the update. It lies outside the claim. A finite menu can still be encoded in an ideal real with arbitrarily many digits.

## Independent checks and instrument

The program sends the same population through actual fixed settings, inverts the resulting fields with a tensor product of difference matrices, and separately walks individual states. It obtains exactly the same integer counts with a click-controlled shift, with one seed deleted, with a label-dependent swap on unequal bin weights 1:2:3, and for held-out four- and six-launch cases. The damaged 26-state population misses one cell and has maximum label error .03561. Giving [the eight-state device](howmanyseeds-feedback.csv) the first setting and multiplying by a third, independent ternary digit passes all 64 binary probabilities. Its 24 states differ from the inferred word law by total variation $1/9$. That false positive is the central control.

On a programmable bench, isolate the dial electrically and optically from the memory update. Send just the measured binary pulse with standardized timing and amplitude. Keep all triggers. Certify preparation independence, threshold order and side-channel isolation separately. A tiny waveform change could leak an entire setting into an ideal deterministic receiver. Accuracy of the measured rates alone does not certify isolation.

At cuts 1/3 and 2/3 record all eight label strings for each of eight three-launch programs, 1.4 million independent starts per program. Seed 8704 simulates fresh start indices. The primary familywise 99% radius per rate is $b=.0003+\sqrt{\ln(128/.01)/(2\cdot1{,}400{,}000)}$, with independently bounded bias including calibration and missing records. A word containing $a$ middle bins uses $2^a$ rates. Subtract $2^a b$ from its estimate. Reject at most 26 allowable starts only if all 27 lower bounds are positive. The smallest simulated lower bound was .02067. Under ideal targets $1/27>16b$ gives at least 99% power. Additional controls are deterministic checks. The size of this certificate makes the [four-bin wheel](stillwheel.md) with known internal positions easier to start with.

**Decision.** A detector can return a binary record and profoundly disturb the carrier without reducing this seed cost. Standard quantum mechanics uses the product preparation directly. Geometric feedback has yet to derive a source of fresh choices. Next distinguish a few messages about the setting from unrestricted control.
