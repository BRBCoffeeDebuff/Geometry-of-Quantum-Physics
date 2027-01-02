# 49E · Decision details before computing trial requirements

[Initial comparison](twodials-protocol.md) · [Source 9726577](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9726577766405ad5927cb4e54d47907a16275eab)

In each configuration let $M$ be the average sign, $P$ the average pair product and $T$ the triple product. At fixed input 0 the predicted moments of [49C](phaseprice-proof.md) are $M_X=5/8,P_X=P_Y=1/2,T_X=9/16$ and $\langle XYY\rangle=3/16$. The scores below test *one* preselected comparison for each hardware class.

1. Common axes $XXX,YYY$. Use $f_X=T_X+(2a+a^2)M_X-2aP_X$, $f_Y=P_Y$, $B=1+a^2$ with $a=1/3$ selected by maximizing the analytic gap within this valid family. The simpler $a=0$ and an earlier scan of candidate axis pairs are design controls only.
2. Separate axes $XXX,XYY$. Use $f_j=(1+s_1)s_2s_3$ for both settings, subtract $(1+s_1)/2$ in each, $B=0$. This is a weighted version of a two-axis test on outputs 2 and 3.

For each configuration take its eight ideal sign scores. Put $d_j=(\max f_j-\min f_j)/2$, $c_j=(\max f_j+\min f_j)/2$, $D=\sum d_j$. Choose configuration $j$ with probability $d_j/D$. Record $(f_j-c_j)/d_j$ for three valid registrations and $(B-\sum c_j)/D$ otherwise. This fixes a common score range of two. Test excess above $(B-\sum c_j)/D$ and keep all launches. Unbiased validity independent of setting and signs given instructions suffices under the hidden hypothesis. Reference model forecasts use uniform independent .90 efficiency. Residual systematic allowance .005 in normalized units on each side, midpoint threshold, one-sided .005 risk per design. Report when the allowance would absorb the difference. Counts are trial design calculations rather than data.

Exploration before this freeze used a discretized linear separation problem over triples of 40 angles and tested pairs of collective analyzer directions, including rotations of perpendicular settings and mirror angles. The perpendicular configuration at the source direction was promising. A mirrored ±45° design was inconclusive. Check the latter by constructing an exact imitation. A finite grid gives no proof of a continuous separation.
