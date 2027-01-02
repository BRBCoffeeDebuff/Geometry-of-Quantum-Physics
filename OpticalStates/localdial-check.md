# Exact finite checks and limits of angular interpolation

[Reader](localdial.md) · [Protocol](localdial-protocol.md) · [Zero and proof](localdial-proof.md)

Run [localdial.py](localdial.py) and [localdial_plot.py](localdial_plot.py) per [Replay](README.md#replay). Python 3.12.14 and seed 4906. Five tables and one figure reproduced byte for byte.

## A finite model that works

Three independent analyzers choose among 0, 60 and 120 degrees. Reversing the sign at 120 degrees measures −60 degrees. Select a [row](localdial-rules.csv) with its given probability, randomly permute its three columns and send one column to each receiver. Each character supplies the sign for one direction in order. The input is fixed before this draw. A linear program selected the candidate weights. The exact check uses rational numbers for all probabilities, including the dot products of the three directions. [All 216 ordered probabilities](localdial-data.csv) agree exactly, and complex matrix propagation agrees within $10^{-8}$. The table includes the zero after reversing one sign. Marginalizing supplies the single and pair records. Locally independent erasure of each sign reproduces the corresponding full lossy table, with no dependence of local outcomes or erasure times on remote settings under the stipulated fixed clock.

No number of trials on that grid distinguishes these two models. The [49E test](twodials-check.md) still excludes the narrower two-component response law on its own settings. In particular, two arbitrary local result tables at common $X$ and common $Y$ can always be preassigned if no relation between the two local responses is required.

## A finite model that fails

For independent angles between adjacent grid axes use a local random choice of endpoint with probabilities proportional to the sines of the distances to the opposite endpoints. This reproduces projection on the **chord**, attenuating the required unit direction. At three 30° dials a sign probability differs by .0954101, well above the numerical tolerance. The [off-grid table](localdial-extra.csv) includes twenty independent triples, exact propagation and .90 erasure on all three. This rejects the interpolation, not all possible local models.

[Finite searches](localdial-grid.csv) maximize a common multiplier on all nonconstant moments using symmetrized local signs with at most one sign change along the half-circle list. For two to four axes we also allowed every deterministic table. The LP column for a triple of plans averages all permutations. Every physical grid tested there admits a factor of at least one up to numerical error, and every corresponding outer polygon fails even the nonnegative probability test. A multiplier above one can be reduced to one by mixing uniform random signs. Only the rational three-axis construction is used as an exact finite certificate. Preliminary scratch searches reached six axes with all tables and fourteen with the restricted family. The archived regression keeps the smaller grids and the exact obstruction.

## Why a dark event needs independent calibration

[Difference quotients](localdial-zero.csv) at step .0001 radians give mixed derivative .015625, converging to $1/64$. With no background the absolute slope divided by the dark-event probability is approximately 8,000 per radian there. A one-in-a-million fraction of random triples reduces this ratio to about 12.5. The smallest ideal probability in this example is about $1.95\times10^{-10}$ before losses. Ten expected occurrences alone require roughly $5.12\times10^{10}$ launches, with no allowance for estimating derivatives or testing alternatives.

A finite nonzero measurement precision cannot establish the divergence against an unrestricted finite alphabet. A laboratory comparison must specify a resource limit or regularity bound and control angular resolution, side channels, source drift, dark events, dead time, timing, double registrations and heralding. Empty launches cannot be discarded. No experimental claim follows from the zero or the finite searches.
