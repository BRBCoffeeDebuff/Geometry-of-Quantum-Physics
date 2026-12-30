# Checking the phase mask

[Reader](slotphase.md) · [Proof](slotphase-proof.md) · [Protocol](slotphase-protocol.md)

Run [slotphase.py](slotphase.py) and [slotphase_plot.py](slotphase_plot.py) with Python 3.12.14 as in [Replay](README.md#replay). Four tables and the figure reproduced byte for byte.

* [Numerics](slotphase-data.csv) enumerate the phase patterns and diagonalize the full tensor average as well as its symmetric compression. For $(M,k)=(4,3)$ four independent values give .125 for a single label. Two and three per slot fail at .07043 and .09972, and four shared values yield .0625. The unrestricted minimum is .0625 for all three independent designs here, .05600 with shared phases. These are exact quadratures to roundoff, not samples.
* [Blocks](slotphase-blocks.csv) use the zero-phase compression and a separate sum over permutations. The full design reproduces the block matrix within $10^{-8}$ for 2 and 4 slots at order 2, 3 and 4 at order 3 and 4 at order 4. Direct rectangular propagation of the alternating time tensor checks the determinant value with ten arbitrary patterns per case, seed $4814+10k+M$. The calculation uses the unrestricted time space plus the explicit bosonic embedding from the proof. It does not simulate the preparation of a hidden label state.
* [Changing order](slotphase-bounds.csv) evaluates the analytic guarantees and [48M](manyalarm.md).

## A proposed instrument

Use the same two extreme hypotheses and calibration as [48M](manyalarm-check.md) with four independent phases per delayed slot. Prespecify unrestricted labels. Count launches with at least three at one exit among **147** independent starts. For every pulse below three, chance of a false alarm is at most .001. For every pulse at or above three, chance of a recorded alarm is at least $.9^3/16-.001=.0445625$ under at least .90 independent detection efficiency and .001 residual absolute error. [Two or more alarms](slotphase-test.csv) reject the first extreme, fewer reject the second. Both worst binomial risks are below .01. Compare 383 starts for the common phase. The 71-start row requires a separately certified single label and is a design comparison only.

Calibrate phase timing and leakage with adjacent pulses, detector recovery with multiple arrivals including the same bin, and background with empty trials. Bound errors over the allowed input band independently. If the modulator changes envelope or internal state appreciably, recompute the transfer. A device reading only the first arrival cannot run this test. Neither extreme covers all mixed inputs. No experiment was run.
