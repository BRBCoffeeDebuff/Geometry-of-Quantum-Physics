# 35W · An impossible squared length in a finite experiment

[Reader's guide](gram.md) · [Theorem](gram-proof.md) · [Comparison frozen before calculation](gram-protocol.md) · [Code](gram.py)

## A table that passes every triangle

Use the ten occupations of three units in three modes before the [35U mixer](reverse-check.md), the ten output occupations prepared through its inverse and the four [35V divided inputs](scramble-check.md) of powers $p=((3+\sqrt3)/6,(3-\sqrt3)/6,0)$ with quarter turns in the second arm. For every preparation include its matched analyzer. The [complete table](gram-pairs.csv) gives two possible laws.

In the ordinary case compute the sharp transitions by optical amplitude propagation. Write the other entries using the one-input formulas and check by independent propagation. In the rival change only the sharp input-to-output block and its transpose by $2tt^{\mathsf T}/81$, where $t$ is the ten-entry sign vector in [35U](reverse-proof.md#two-explicit-failures-even-with-full-reciprocity). Its six nonzero entries are $+1$ on $210,021,102$ and $-1$ on $120,201,012$. This modification respects normalization, reciprocity, all one-input checks here and the older removal comparisons.

Every off-diagonal probability in these 24 labels is below $1/2$. One can check this without a numerical eigenvalue calculation.

* Within either basis it is zero. Across the bases the exact [three-port probabilities](reverse-joint3.csv) including the specified changes are below $1/2$.
* A divided input against a basis gives a three-draw multinomial. The $210$ permutations have probability at most $4/9$ and $111$ at most $2/9$. For $300$ permutations in the original basis the maximum is $((3+\sqrt3)/6)^3<1/2$. In the mixed basis the largest possible one-step power is bounded by $(\sqrt{5p_1}+\sqrt{2p_2})^2/9$ by the triangle inequality for amplitudes, whose cube is also below $1/2$.
* Two different quarter-turn inputs have squared one-step overlap at most $p_1^2+p_2^2=2/3$, giving at most $8/27$ for three.

Thus every nonzero proposed distance lies between $1/\sqrt2$ and 1. All ordinary triangle inequalities hold, including repeated labels. The computed smallest triangle margin for distinct labels is .44619.

## A stronger test fails

Extend the sign vector $t$ by zeros outside the output labels. Let $z_0$ denote sharp input mixture weights minus divided input weights as in the [centroid proof](gram-proof.md#the-calculation-with-one-populated-input). The two defining comparisons give $z_0^{\mathsf T}Pz_0=0$ and $t^{\mathsf T}Pt=6$ for both tables. In the ordinary table $z_0^{\mathsf T}Pt=0$. The rival has $z_0^{\mathsf T}Pt=\Delta=2\sqrt3/81$. Hence with $c=z_0-(\Delta/6)t$, the rival satisfies
$$
 \mathbf1^{\mathsf T}c=0,\qquad c^{\mathsf T}Pc=-\Delta^2/6=-2/6561<0 .
$$
This establishes impossibility in every real Euclidean dimension, independently of rounding. It does not exclude other abstract metrics. For the ordinary table this same coefficient vector gives $+2/6561$.

Only the finite list was used. No extension of the alternative to a theory of all interferometers is assumed. Equal powers or too few phases can lose this witness. [Computed margins](gram-data.csv) include three phases with offset .37, the unshifted set, two phases, equal powers and a 32-phase check. At three equally spaced angles $z_0^{\mathsf T}Pz_0=1/108$ in both models. The phase average leaves a third harmonic. The finite Gram calculation then found no negative eigenvalue beyond numerical noise, which is not a proof of an extension.

## One proposed measurement and its cost

Normalize the positive and negative parts of $c$ by their equal mass $B=1+\Delta/2$. This gives [two distributions](gram-weights.csv). Independently draw two fair signs. Use the first to select a distribution for the preparation and the second to select a distribution for the matched analyzer. Draw labels independently within each and score the product of the signs times the binary pass flag. All triggers count, including lost, dark and unreadable runs. The expected score is $c^{\mathsf T}Pc/(4B^2)$, nonnegative for a squared Euclidean geometry, and $-g$ for the rival where $g=.00007305037\ldots$.

Reject the distance condition below $-g/2$. For independent launches with total adverse score bias at most $g/10$, Hoeffding applied to the interval $[-1,1]$ bounds either directional risk by $\exp[-n(.4g)^2/2]$. The [design](gram-test.csv) takes **10,787,252,604 launches** for .01 risk. This is a conservative sufficient cost of this particular test. The error allowance is only $7.31\times10^{-6}$ to rounding. Independently calibrate every source, mode overlap, analyzer, phase, setting weight, timing window, gain, loss, background, recovery and false pass. Include the total effect of assigning a fixed flag to unreadable launches. If this budget cannot be met, the test has no such guarantee.

Directly checking [the named three-port alternative](reverse-check.md) takes 1,774 launches with a different bias allowance. [The phase comparison](scramble-check.md) takes 121,920. Both answer narrower questions. There is little experimental case for the broad distance test in this form. Other numerical variants have no decision thresholds.

## Replay

Use gram.py and gram_plot.py with scramble.py and reverse.py available as in [the replay instructions](README.md#replay). A second construction propagates normalized creation amplitudes between actual mixers through eight phases. All analytic checks have absolute tolerance $10^{-9}$. The [quadratic form scan](gram-line.csv) uses the positive variable $s$ for the weights $z_0-s t$ on the relevant interval. The test table records the negative coefficient of $t$. There are no experimental samples or fitted parameters.
