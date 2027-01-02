# 68U · Read the wave twice or copy its label

[Index](README.md) · [Prior work and test design](readtwice-protocol.md) · [Program](readtwice.py) · [Data](readtwice-data.csv) · [Isometries](readtwice-random.csv) · [Grid](readtwice-grid.csv) · [Trials](readtwice-trials.csv) · [Replay](README.md#replay)

**Can we test the assumption that a filter leaves the accepted part of the wave alone?** Let a splitter label its output paths 0 and 1. Keep the paths coherent. In one arm of an interferometer pass the wave through the same device again and store a second path label. In the other arm copy the first label to a second one and leave the wave alone. Bring matching paths back together, subtract the two arms and sum the power in all difference outputs.

A dark result under uniform illumination has a strong meaning. Within this model the splitter really does act as a pair of complementary perpendicular projections. A small result bounds how far away it can be. The test copies an orthogonal path label. It does not copy an unknown wave.

![All labels repeat perfectly when one route adds a phase. A coherent comparison sees the extra turn and bounds the distance to a pair of projections](readtwice.png)

With half the input power on either route, a 30° phase shift on route 0 leaves **every** repeated label unchanged. Yet the difference output gets 3.349% of the original power. This example attains the upper bound below. A second readout of the label alone would miss the entire change.

## The precise guarantee

Assume a fixed linear splitter on $n$ modes with one amplitude matrix $K_i$ per label and $\sum_i K_i^\dagger K_i=I$. The signal retains the same mode space, ready for another use. All relevant outputs remain coherent and accessible. Timing, phase, routing, copying and the two balanced beam splitters are calibrated independently. Illuminate the full input with equal incoherent weights. Write $\tau=\operatorname{tr}/n$ and $\|M\|_2^2=\tau(M^\dagger M)$, also for maps into a larger output space.

Let $p$ be the summed difference power relative to input. Let $d^2$ be the **minimum** of
$$
 \|K_0-P\|_2^2+\|K_1-(I-P)\|_2^2
$$
over orthogonal projections P of all ranks. Then
$$
 \boxed{4p/9\ \le\ d^2\ \le\ 4p .}
$$
In particular $p=0$ exactly characterizes these projections. If $E=K_0^\dagger K_0$ has trace $r$ an integer, the same bounds hold for the best projection of rank r. For a specified different rank r the upper bound becomes $4p+4|\tau(E)-r/n|$. A splitter with all power in one route illustrates why one needs the rank check.

These are errors of complex amplitudes with a fixed external phase convention. They do not measure distance between abstract channels that discard the path phase. The [exact copying characterization, interferometric distance and rounding methods](readtwice-protocol.md) have precedents. Here the measured error compares two uses directly with one use and a copy.

### Why one number suffices

For input $\psi$ compare the amplitude $K_j K_i\psi$ on branch $(i,j)$ with $\delta_{ij}K_i\psi$. Conventional quantum mechanics uses the squared norms of the differences divided by four, summed over the two labels. Classical wave optics gives exactly those powers. Put $E_i=K_i^\dagger K_i$. Before averaging, the positive error operator is
$$
 \begin{aligned}
 X&=\sum_{i,j}(K_j K_i-\delta_{ij}K_i)^\dagger(K_j K_i-\delta_{ij}K_i)\\
 &=2I-\sum_i(E_i K_i+K_i^\dagger E_i)\\
 &=\sum_i \big[(K_i-E_i)^\dagger(K_i-E_i)+E_i-E_i^2\big].
 \end{aligned}
$$
Thus $\tau(X)=4p$. The last line separates the change of wave from the lack of sharpness of the two effects. Both costs are nonnegative. This identity itself holds for any finite number of outputs.

For **two** outputs draw a threshold uniformly on $[0,1]$ and take P to be the spectral projection of E above it. Then $\mathbb E P=E$ and $\mathbb E(I-P)=E_1$. Expand the squared distances to $(P,I-P)$. Their mean is exactly $4p$. Some fixed choice is at least as good. This is an existence proof with no hidden draw in the apparatus. For trace r use the same argument with a random rank-r projection. The eigenvalue vector lies in the cube with sum r. A vertex cannot have two fractional entries since one can increase one and decrease the other. One fractional entry is impossible with integer sum. A convex decomposition into vertices therefore gives the required random subset of eigenvectors.

For a different rank, first move eigenvalues monotonically within the cube until they sum to r. The mean of the two squared distances changes by at most $4|\tau(E)-r/n|$ since each $K_i$ has norm at most one. For computation the optimum selects the top r eigenvectors of the Hermitian part of $K_0-K_1$, or just its positive eigenvectors if r is free. This follows by expanding the objective and maximizing the term linear in P.

For the other inequality write V for the splitter isometry and W for its nearest projected version. Replacing two successive V uses by W costs at most $2d$ in root mean square amplitude. Replace the first use first. The remaining actual splitter preserves the error norm. At the second replacement the ideal first splitter presents the same uniform ensemble when its label is ignored, since $\sum_i P_i I P_i=I$. Replacing the splitter followed by copying costs d, and the two ideal constructions agree. Hence $2\sqrt p\le3d$. No optimality claim for the lower constant.

The same replacement argument works for a prescribed list of m splitters, retaining the previous labels and using uniform full input. The root mean square error is at most $\sum_j d_j\le2\sum_j\sqrt{p_j}$. The total variation of the resulting label distributions is no greater than this amplitude error by factoring the difference of squared norms and using Cauchy–Schwarz. This is a prediction for fresh uses of the same devices, with no feedback or renormalization on a successful branch.

**A limit on the inference.** With an arbitrary prepared density the mean identity still works with that density in place of the normalized trace. It need only protect the illuminated input. For example, feeding route 1 alone hides any phase on route 0. To obtain one fixed projection valid for many sources take the spectral cut at $1/2$. Then $(P-E)^2\le E-E^2$ and similarly on route 1. Using $(A+B)^\dagger(A+B)\le2(A^\dagger A+B^\dagger B)$ gives an operator bound of $2X$ for the summed squared errors. A small average of X does not establish a small worst case over all modes.

## Checks and an experiment

Take $K_0=e^{i\theta}P$, $K_1=I-P$ for rank $n/2$. Direct propagation gives $p=\frac12\sin^2(\theta/2)$. For $0\le\theta<\pi/2$ the optimum is P, so $d^2=4p$. This proves sharpness. An internal 90° rotation of a two-dimensional first output gives $p=.25$ with perfect recorded repetition. A weak splitter with both matrices $I/\sqrt2$ has a 50% mismatch rate. Complete loss, $K_0=K_1=0$, makes the comparison dark for the wrong reason and violates completeness. Check absolute input and output power, including every missing launch.

Use 2,000 independent uniformly prepared single excitations. Compare the calibrated projection null to the 30° alternative. Count all difference detections and reject the null at 34 or more. With absolute probability bias at most .001, use the midpoint .0167468 and the binomial relative entropy bound at .001 and .03249365 (rounded). Both risks are below .000072. This is one planned comparison. Under the same calibration a null constrains that phase alternative. Agreement never supplies a detector mechanism.

An extra common phase $2\arcsin\sqrt{.03349365}$ in the rereading arm reproduces the primary rate. Calibrate a bypass, exchange arms, check the copying operation on superpositions and verify stability on repeated uses. A passive implementation can label the first and second routes with independent path indices. An actual intermediate click destroys the required comparison. A continuous power meter needs a separate noise model.

The [program](readtwice.py) directly propagates both copies of the wave and compares against the error identity, the spectral optimum, a grid of rank-one projections and all 32 records from five uses. It checks 1,800 complex isometries on inputs of 2, 4, 8 and 12 modes, basis changes and pure inputs. The grid excess decreases from .000955 to .000000110. Seed 68021, algebra tolerance $10^{-9}$ and 30,000 simulated trial batches per case within five standard errors. The experiment tests a wave transformation **before** a record. It cannot explain the origin, amount or permanence of a detector payment.
