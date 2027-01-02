# Checks on the cubic and the off-circle control

[Reader](darkroots.md) · [Protocol](darkroots-protocol.md) · [Proof](darkroots-proof.md)

Python 3.12.14, NumPy 2.3.5, seed 4915. Run [darkroots.py](darkroots.py) and [darkroots_plot.py](darkroots_plot.py) per [Replay](README.md#replay). Four tables and a figure reproduced byte for byte.

* The [sphere comparison](darkroots-data.csv) forms a density matrix by the Kraus channel and traces three projectors, independently of the amplitude polynomial. All eight outcomes agree within $10^{-10}$ at 320 random triples and eight pole controls across four source phases. The [zero table](darkroots-zeros.csv) tests each of 48 labeled possibilities at all four phases with absolute error below $10^{-12}$. Tiny signed floating-point residuals at zero are retained.
* [Removing the outer branches](darkroots-control.csv) admits an additional zero. Direct traces for [17 tangent displacements](darkroots-tangent.csv) agree with the negative formula within $10^{-14}$, while the unit projectors remain positive. The smallest formal eigenvalue is reported.
* A source, three two-path analyzers and ideal signs are assumed as in [49E](twodials-check.md). A polar tilt requires variable mixing ratios as well as phases. Independent miss probabilities multiply valid triple probabilities by the product of efficiencies. False signs and backgrounds can fill a zero. For a uniform replacement fraction $\epsilon$, the minimum becomes $\epsilon/8$ before loss. The [49H precision example](neardark-check.md) gives the scale. No physical procedure implements the negative effect as an ordinary probability. These mathematical checks propose no new detector trial and identify no difference from the quantum channel.
