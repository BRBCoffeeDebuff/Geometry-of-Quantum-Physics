# 65P · How often do two copies disagree?

[Index](README.md) · [Prior work and test design](separatereaders-protocol.md) · [Program](separatereaders.py) · [Data](separatereaders-data.csv) · [Joint law](separatereaders-joint.csv) · [Directions](separatereaders-grid.csv) · [Trials](separatereaders-trials.csv) · [Replay](README.md#replay)

Two people each guess correctly which exit was prepared on 80% of tests. A third reader tries to tell whether a coherent combination of the two exits has a plus or minus sign. How well can the third reader do?

**Count how often the first two disagree.** If they always say the same thing, the third reader can reach 90%. If they disagree 35% of the time, the ceiling is 80%. Both limits are attainable. Copies that repeat the same mistake can make a record look more convincing than it is.

![Disagreement tightens an interference limit. Tilting the second question toward the first makes both easier to answer.](separatereaders.png)

This gives a sense in which good records single out a basis. Perfect copies of a calibrated path answer leave no way for a disjoint reader to recover an orthogonal phase sign. The calculation does **not** show why one record became actual. It uses ordinary quantum probabilities throughout.

## One apparatus and two preparations

Let the incident signal have exactly two modes. Secretly choose which of two Bloch axes $u,w$ to use, then a uniform sign $S=\pm1$. Prepare the corresponding eigenstate. For path and phase the axes are $Z$ and $X$, so the four states are the two exits and their equal superpositions with relative sign. Reorient signs so $c=u\cdot w=\cos\theta\ge0$. The angle is on the Bloch sphere.

Use one fixed channel with independently operated readouts of disjoint output fragments. The first $k$ report $Y_1,\ldots,Y_k=\pm1$, the other $D=\pm1$. All signs are fixed without knowing the preparation. The reports are jointly readable. No statistical independence, unbiasedness, permutation symmetry or repeatability is assumed. Put
$$
 M=k^{-1}\sum_j Y_j,\qquad
 a=\mathbb E_u[SM],\qquad v=\mathbb E_u[M^2],\qquad b=\mathbb E_w[SD].
$$
The two preparations averaged over signs both give $I/2$. Thus $v$ must agree in both ensembles. For $k>1$ the disagreement probability of a random pair of distinct readers is $k(1-v)/(2(k-1))$. Only average individual accuracy $(1+a)/2$ is fixed. These are channel calibrations against prepared signs. Merely looking at repeated answers on an unknown state cannot certify them.

## The sharp comparison

The squared vote can only take the values $x^2$ with $x$ in the list $1,1-2/k,\ldots$ down to zero or $1/k$. Let $X$ be a nonnegative random variable on the **two adjacent magnitudes** bracketing $v$ in squared value, with $\mathbb E X^2=v$. At a list point use it alone. A $v$ outside the range is impossible. Use $a\ge0$ after a common sign convention. Feasibility requires $a\le\mathbb E X$.

For every feasible $a,v$ the sharp result for a separate reader is
$$
 \boxed{b_{\max}=\inf_{\lambda\ge0}
 \left(\mathbb E\sqrt{1+2\lambda c X+\lambda^2 X^2}-\lambda a\right).} \tag{1}
$$

**Proof.** Pull the joint reports back to a positive measurement on the qubit. Its effect for a complete report $j$ is $p_j(I+r_j\cdot\sigma)$, with $\|r_j\|\le1$, $\sum p_j=1$ and $\sum p_j r_j=0$. Then $a=\sum p_j M_j u\cdot r_j$, $b=\sum p_j D_j w\cdot r_j$ and $v=\sum p_j M_j^2$. At each report the combined score is bounded by the length
$$
 \|D_j w+\lambda M_j u\|\le\sqrt{1+2\lambda c|M_j|+\lambda^2 M_j^2}.
$$
This is concave as a function of $M_j^2$ since square root is increasing and concave. The polygon through the **allowed** points is concave too. Jensen applied to that polygon gives the upper bound and, using the polygon for $|M_j|$, the feasibility condition. Rounding the measured $v$ to a single nearby vote is unjustified.

For equality choose $x$ with the law of $X$, then perform the binary projective test along $(w+\lambda x u)/\|w+\lambda x u\|$. With result $d$ issue $D=d$ and any string with $M=dx$, for instance a uniform permutation. The achieved $a$ is the derivative of the square-root average in (1). As $\lambda$ increases it varies continuously from $c\,\mathbb E X$ to $\mathbb E X$, counting zero magnitudes as zero throughout. Use the limit for the endpoint. For any smaller $a$, take $\lambda=0$ and randomly reverse all first answers with an appropriate common probability. This also handles parallel axes. These constructions use one instrument that can distribute classical signs into separate registers. Thus even if the physical output has extra dimensions, they cannot increase the stated ceiling. An attaining apparatus need not have actually copied the path.

For two readers at right angles $X=1$ with probability $v$ and zero otherwise. The length calculation reduces to
$$
 b\le 1-v+\sqrt{v^2-a^2},\qquad 0\le a\le v\le1 . \tag{2}
$$
It includes the zero-vote case. At $a=.60,v=.65$, the square root is .25, giving $b=.60$ at equality. Using a freely variable vote magnitude in Jensen gives $\sqrt{1-a^2/v}=.66795$ instead. That relaxation is related to the [known two-point overlap result](separatereaders-protocol.md) but misses the finite vote constraint. At $v=1$ the two count as one. More generally $a=1$ forces $v=1$ and $b\le\cos\theta$. Two *perfect* distinct calibrated axes cannot both be copied into disjoint fragments. This says nothing about choosing between uncalibrated bases after looking at a state.

## A coherent implementation

Label the four register strings $++,+-,-+,--$. From path $+$ write the real square roots of the probabilities $(.625,.175,.175,.025)$ as amplitudes and leave that path in place. From path $-$ use the reversed string distribution. Orthogonal paths make this map an isometry. On the two equal superpositions bring the paths together on a balanced mixer. When the records are ignored the phase contrast is the inner product of the two record vectors, $2\sqrt{.625\, .025}+.35=.60$. Reading the records in the string basis gives the same old phase marginal. Mixing **before** writing instead permits perfect phase identification because the mixer turns plus and minus phases into separate paths. That changes the path calibration.

| Record from the positive path | Disagreement | Phase contrast | Phase accuracy |
|---|---:|---:|---:|
| Two conditionally independent 80% answers | .32 | .64 | 82% |
| Same mistaken answer on 20% | 0 | .80 | 90% |
| Worked correlated pair | .35 | .60 | 80% |
| Two perfect copies | 0 | 0 | 50% |

The paths may have equal energy, and the four strings can be distinct states at one energy. Then this controlled transformation commutes with free energy on its occupied space. Writing a charged bit of cost $\epsilon$ per raised register instead requires the corresponding energy from a source. A sharp supply can leave orthogonal residual supply states for different total charges. Including that supply in the record vectors retains the same overlap if it is shifted identically for each common string. Restoring all registers and supplies costs separate resources. No energetic argument sets the scale $\epsilon$ or derives one irreversible event.

## Reproduction and test

Run **python3 -B separatereaders.py**, seed 65016. The program propagates the two incident amplitudes through an isometry, mixes the paths and forms the [complete joint probabilities](separatereaders-joint.csv). A separate [linear program](separatereaders-grid.csv) permits *every* signed vote, both signs of the rival and discretized qubit directions paired with their antipodes. Antipodal pairing preserves all scores. Across 45 combinations of angle, number of readers and calibration the worst absolute errors fell from .001168 or less at 48 directions to .00000412 at 768. The direct two-bit calculation agrees to $10^{-10}$. A first implementation left a free index in the score contraction and aborted before results. Explicit scalar sums fixed the error. The table distinguishes quadrature in direction from trial counts. A conventional classical mode network reproduces the normalized joint intensities. The measurement rule that yields one string is an additional physical input.

With $\lambda=2.4$ in (1), $k=2$ and perpendicular axes, reject a fixed qubit model for empirical $b+2.4a-1.6v>1.035$. The maximum is one. Use 200,000 independent triggers per axis, randomized, and score all positions. Replace a missing, multiple or invalid local answer by the fixed sign plus before scoring. Log all replacements. Independently check the two-mode restriction, geometry of the preparation, side channels revealing the basis, storage, crosstalk, contact energy, missed arrivals and reset. Allow .006 aggregate adverse bias including confounding effects outside the model.

The path score $2.4SM-1.6M^2$ ranges from $-4$ to .8. The other score has range length two. Hence the sampling risk is at most $\exp[-2(200000)(.029)^2/(4.8^2+2^2)]<4.0\times10^{-6}$ plus calibration risk. The broken device secretly changes the marking amplitudes for the phase inputs to give $b=.66$. It has true score 1.06, missed rejection below .0049 by the same calculation and also exposes its switch through a change in $v$. The [simulation](separatereaders-trials.csv) gives 1.00521 for the worked pair and 1.06040 for the switch. A rejection challenges common preparation and readout assumptions, without singling out a fundamental law.

What, if anything, distinguishes copies of an irreversible choice from records written by a reversible isometry?
