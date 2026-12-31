# 38I · Two times on one beam

[Protocol and sources](windows-protocol.md) · [Proof](windows-proof.md) · [All joint devices](windows-joint.md) · [Test and checks](windows-check.md) · [Short route](chain.md)

Imagine two perfectly reset meters listening to a traveling wave. The first stops before the second starts. Can one take a long stream of these readings as independent trials?

**Even on vacuum, every fixed nontrivial local meter of this kind has some correlation with a distant copy of itself.** This is a conditional theorem for a one-way field with positive energy and the usual local vacuum. It includes clocks that sample only at multiples of a fixed period. The residual correlation can be exceedingly small.

## What the instruments would see

Take two weighted voltage readings in windows of length two, with centers 2.1 time units apart. Each weight is largest in the middle and falls to zero at its edges. Measure in units of the vacuum standard deviation. On a reading $x$ report a blank with probability $e^{-x^2/2}$, using a fresh random number. A blank here is an engineered bit. Vacuum itself produces a signal about 29% of the time.

Drive each mean up by one standard deviation. Now reverse the second drive, without changing the meter. Each meter alone reports a blank about **55.07%** of the time in either setting. Here are the predicted chances of two blanks together.

| Field supplied | Same signs | Opposite signs |
|---|---:|---:|
| Two independent copies | 30.33% | 30.33% |
| Two windows of one field | 29.20% | 31.50% |

The field fluctuations tend to go in opposite directions. With opposite drives, a fluctuation that cancels the first drive is more likely to cancel the second as well. The chance of **both** readings being small goes up. Reversing the leads on the second meter would flip its noise as well as its mean and leave both bits unchanged.

![The two-blank contrast falls with delay. A specially tuned weight cancels correlation at one delay but it comes back at larger delays.](windows.png)

## The geometry of the gap

Draw each weight on the edge of the same half-plane. Let its values spread into the interior in the smoothest possible way, minimizing total squared slope. The boundary traces do not overlap. The slopes of the two interiors do. Their normalized inner product is precisely the correlation of the two readings in this model. The first example gives $-0.1510$. A weight that changes sign can tune this overlap to zero at a chosen separation. Move the second window and the cancellation can disappear.

The conventional calculation integrates the known vacuum two-point function against the two weights. It is equally short. Both descriptions require the positive-frequency vacuum to identify the geometric overlap with measured noise. The interior is a mathematical representation of the time history. It supplies no extra physical direction, shortcut for light, or explanation of why a particular outcome occurs.

## Can smarter electronics fix it?

For the specified individual blank laws on every coherent input, [no joint device can make the two bits independent](windows-joint.md) at the original calibration. If both individual blank probabilities are multiplied by at most about 0.95755, a processor with both readings and a shared decision can achieve independence in this example. Two separate decisions still show correlations. This repair costs calibration and joint processing.

The earlier [count argument](joint-proof.md) assumed independent preparations. That argument survives. What fails is the proposed shortcut of obtaining those preparations by cutting one wave into time slices. A classical Gaussian field with the same covariance gives exactly the same table. Ordinary whole-mode photon counters use a different rule and a different vacuum response. No experimental data were collected here.
