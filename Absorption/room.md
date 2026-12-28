# 30J · Two lamps can hide many states

[Research record](README.md) · [Prior work and frozen test](room-protocol.md) · [Proof](room-proof.md)

A receiver has two lamps, early and late. Behind each lamp the apparatus can finish in different physical states. For example, two different pairs of colors can end up at exactly the same total energy and light the same lamp. Can the machine simply forget which pair it handled?

**In the closed model, it needs room for those alternatives somewhere.** If two orthogonal waves were both sent intact to exactly the same final state, reversing the interaction would have to turn that one state into two different inputs. A real receiver can instead discard some signal, or leave information in the surroundings. The calculation asks how far discarding signal can go before the timing advantage disappears.

## What changes with unknown glass?

With the glass calibrated, two input waves at one total energy span at most two directions. One direction behind each lamp suffices for the best score. Varying the glass in secret turns those same two waves into whole families of possible waves. The best two directions can then miss much of their difference.

Give +1 to a correct report, −1 to a wrong one and zero to everything else. Consider the [rounded pulse](roll.md) and a clock with 16 equally weighted energies at the midpoints of 16 equal intervals between 0 and .75. The unknown quadratic phase coefficient is the sum of two independent uniforms between −D/2 and D/2. These are predicted mean scores, optimized separately for each known range.

| D | One state per lamp | Two per lamp | All available |
|---:|---:|---:|---:|
| 0 | .861 | .861 | .861 |
| 16 | .538 | .584 | .588 |
| 64 | .245 | .312 | .345 |
| 256 | .091 | .141 | .212 |

![One state per lamp suffices at known phase. The best score then decreases faster under hidden phase than when the meter can keep more alternatives.](room.png)

On the right the orange line applies to **any** input clock in the energy range, including a continuous one. The green line gives a conservative guarantee for [one specific design](comb.md) with increasing numbers of input energies and internal states. Both keep the same initial energy budget. The sign of the gap where the lines cross matters. The crossing itself is not an optimal threshold.

For a fixed useful advantage below .11025 the number of independent states needed behind the lamps grows in proportion to D, even when we may redesign the clock. At D = 8,192 a mean score of .10 requires at least five accepted directions in total somewhere across the energy range. The known construction uses up to 32,768. The growth law leaves a large gap in the actual count. [Numerical checks](room-data.csv) · [Bounds](room-scale.csv).

## An instrument comparison

Prepare the two times with equal probability. Use the same independent phase control as above at D = 8,192. Measure outgoing light and both meter gains. A valid label requires vacuum and one meter receiving exactly 5 units of $2\pi\hbar/\tau$, the other unchanged. Here $\tau$ is the separation of the two possible arrivals. Include all blanks, doubles and invalid payments. A closed device with one available final direction per label at each total scores at most .06647. A proposed 32,768-level clock with ample memory guarantees at least .10997.

A sum of **5,800 or more over 65,536 independent launches** challenges the single-direction model. With .003 adverse mean bias the [conditional size is below .000007 and power above .999986](room-cost.csv). Characterize the initial energy range, spectral phase, clock isolation, timing, vacuum check, loss, meter energy response and reset independently. This is a demanding hypothetical comparison. A precise display is insufficient evidence for a unique final state. Unread radiation, unresolved energy splittings, a bath or an external phase reference can invalidate the premise. Withdraw the comparison if the bias or the inventory of participating systems cannot be justified.

## What it tells us about the surface

The count concerns distinct ways to finish at **one fixed total energy**. The range of possible totals, the number of lamps, the duration of a measurement and the bits displayed are separate quantities. This is an optical boundary question. It gives no gravitational area law.

Ordinary quantum theory gives the same limit by projecting a difference of two averaged states onto allowed outputs. The geometry explains why the display can understate what the receiving surface must accommodate. It still takes the pulse, the interaction, the sharp payment and the probability of a particular outcome as inputs.
