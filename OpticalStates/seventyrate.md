# 43Z · Reaching 70/30 in three steps

[Research index](README.md) · [Prior results and design](seventyrate-protocol.md) · [Proof](seventyrate-proof.md) · [Checks and precision](seventyrate-check.md)

The [previous result](threepoints.md) used every orientation of a triangle and an arbitrary fourth direction to recover the whole qubit probability table. Can we simplify the argument if we care only about **70/30**?

Use the mean yes rate when a pair of settings is turned together at random, keeping their separation fixed. Write $k(x)$ for twice this rate minus one, where $x$ is the cosine of their separation on the state sphere. The target is $x=0.4$. The only calibrated number is a 25% yes rate at 120°, so $k(-0.5)=-0.5$.

Take three arrows spaced 120° apart and read their heights along a fourth direction. Here are three ways to do that.

| Shape | First height | Second | Third |
|---|---:|---:|---:|
| 1 | 0.4 | −0.2 | −0.2 |
| 2 | 0.4 | 0.1 | −0.5 |
| 3 | 0.1 | 0.1 | −0.2 |

Assume the signed contrasts can be dot products of unit arrows for each of these four-setting comparisons. At the calibrated rate the three arrows close, so their three **contrasts** along the fourth direction also sum to zero. Add the first row of contrasts to four copies of the second and subtract two copies of the third. Both intermediate heights cancel.

$$
 5k(0.4)+4k(-0.5)=0 .
$$

Thus $k(0.4)=0.4$, which gives a **70% yes rate**. The balancing trick avoids a calculation with spherical harmonics. Conventional quantum mechanics gets the same rate directly from the input share.

![The three relative shapes and the rapid widening of the allowed interval when calibration slips](seventyrate.png)

## Two reasons for caution

First, the target appears in two of the geometric consistency assumptions. If those assumptions are a physical law, one can test the resulting prediction on fresh target trials. If one tries to establish them by measuring all their entries, the target has already been measured. An artificial response can leave all the other entries intact while changing that one from 70% to 80%.

Second, a tiny uncertainty at the calibration angle can produce a large interval for the target. A conservative design for percent-level precision needs about **194 billion calibration launches** under the particular confidence and systematic-error allowances used here. This is a sufficient design, far from a lower bound on what any method needs. It is poor as an experimental shortcut.

The conclusion concerns a rotational average of a binary rate. It supplies no count mechanism and does not predict which port fires in a single run. The [next comparison](commonrate.md) measures how much better the precision becomes if one common geometry must fit *all* measured settings.
