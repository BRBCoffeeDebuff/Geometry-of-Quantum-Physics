# A null mean can conceal a causal violation

[Reader](earlierrecord.md) · [Checks](earlierrecord-check.md) · [Literature and protocol](earlierrecord-protocol.md)

## What is fixed

Prepare three orthogonal modes, early $E$, initially empty late port $P$ and late reserve $R$. The state vector is $(\sqrt x,0,e^{i\phi}\sqrt{1-x})$. A binary random switch after the early recorder closes may route a fraction $r$ of the reserve to $P$ via a lossless rotation. Put $p=r(1-x)$. The modes can be distinct paths with an optical delay. Exact compact positive-frequency temporal support is unnecessary and would be unphysical. The operational early boundary is a completed registration isolated from the switch.

Use the [gain probe](gainlaw-proof.md) on $P$ with label probabilities $a_y$ on an empty port and $b_y$ on a full one. Both are positive normalized vectors with $\lambda_y=b_y/a_y$. The two labels in the example have $a=(1/5,4/5)$, $b=(4/5,1/5)$. Label probability and normalized early share after applying the gain are
$$
 w_y=a_y+(b_y-a_y)p,\qquad u_y=x a_y/w_y.
$$
All fractions are dimensionless. For a continuous wave the early action is expressed in units of a fixed incident action, independently metered before routing. Renormalizing experimental data by a later total would itself make the statistic depend on the switch.

## Literal physical rescaling fails

Any record $Z$ fixed before a free independent choice has the same law for each setting of the choice. This includes the time tag, invalid reports and absence of a signal. A model claiming $Z=u_y$ as the actual deposited fraction satisfies
$$
 E Z=x,\qquad E(Z-x)^2=x^2p^2\sum_y (b_y-a_y)^2/w_y.
$$
The second identity follows by subtraction. For $x,p>0$ and informative reports the right side is positive, versus zero for bypass. This rules out this interpretation under independence and causal sealing. The identity vanishes when the early port is empty, the probe sees nothing or the reports carry no information. With $x=1/2$, $r=1$, the second moment about the mean is 0.09. Independent additive noise with the same finite variance in the two arms cannot remove the contrast. Clipping, future-dependent selection and renormalization need separate controls.

An ordinary calibrated wave recorder measures $x$ before the operation, up to its instrument noise. A later gain can change how much energy the remaining wave carries. It cannot implement the postulated change to the registered reading. Ditto for a comparison between spatially separate records under a no-signaling assumption, provided the actual operations and preparations meet it. No inference about retrocausality from a covariance with the late **outcome** follows.

## A forward joint calculation

Use a single excitation and an early measurement with response laws $K_1$ if early and $K_0$ if absent. These can include no report and multiple timestamp categories. For discrete categories $z$ take the early diagonal operation with amplitudes $(\sqrt{K_1(z)},\sqrt{K_0(z)},\sqrt{K_0(z)})$. Apply the later rotation on the last two coordinates, then the diagonal operation $(\sqrt{a_y},\sqrt{b_y},\sqrt{a_y})$. The squared norm for the pair is
$$
 P(z,y\mid r)=x a_y K_1(z)+[p b_y+(1-x-p)a_y]K_0(z).
$$
Normalization of both probe families gives the unconditional early law $xK_1+(1-x)K_0$ for **all** $r$. In fact later trace-preserving operations of any kind, with all their reports summed, leave earlier probabilities unchanged. Dividing this particular expression by $w_y$ gives $u_y K_1+(1-u_y)K_0$ by [ordinary conditioning](earlierrecord-protocol.md). With ideal binary recording, the variance $x(1-x)$ splits as $E[u_y(1-u_y)]+\operatorname{Var}(u_y)$. At full routing in the example these parts are 0.16 and 0.09. A claim of deterministic readout at the conditional mean omits the first term.

A classical latent occupied-mode model gives the same table by choosing the mode with weights $(x,p,1-x-p)$ and sampling the two calibrated responses. Equivalently choose early versus late first, then route a late signal after the switch. This calculation concerns only diagonal occupation observations. It fails as a general account of phase-sensitive recombination. A coherent classical input split into independent coherent modes is another preparation and need not give the single-excitation correlations.
