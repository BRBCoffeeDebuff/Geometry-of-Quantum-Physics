# 92F · Turn both paths and monitor the entire pulse

[Index](README.md) · [Prior work and test design](wholeturn-protocol.md) · [Program](wholeturn.py) · [Data](wholeturn-data.csv) · [Attainment](wholeturn-construct.csv) · [States](wholeturn-states.csv) · [Power](wholeturn-power.csv) · [Replay](README.md#replay)

**Move the monitor to the whole incident pulse, including the light kept for comparison.** On the other launches, turn both paths through the same secret random angle and ask the receiver to identify a fresh half-cycle reversal on just one path. The common turn cannot alter the relative phase of one photon shared between the paths. Why should it matter how many angles the switch can choose?

Because the source might sometimes supply no photon and sometimes a bright pulse, in coherent superposition. With sixteen equally spaced angles, sixteen photons always accumulate a whole number of turns. Their phase relative to vacuum survives. They can imitate some of the information we hoped would require one photon.

For the simulated success .981788 and total monitor click rate .348484 at efficiency .35, the smallest compatible probability of exactly one photon in the **whole monitored pulse** changes with the common turn.

| Secret uniform choice | Lower bound from nominal rates |
|---|---:|
| Two through seven equally spaced angles | 0 |
| Eight | .09210 |
| Sixteen | .22627 |
| Thirty-two | .23005 |
| Uniform on the entire circle | .91420 |

![As the finite number of random phases grows the lower bound levels off far below the continuous result.](wholeturn.png)

These are worst-case statements about different experiments with identical example rates. They are not measurements. The example source actually has single probability .994. The reader may have a separate phase standard and arbitrary private memory. By whole pulse we mean exactly the modes jointly rotated and monitored. No conclusion applies to an unmonitored source or to the reader's own supplies.

## Why the continuous case is simple

Write $P$ for the probability of a correct fair sign, $D=\max(0,2P-1)$ for the required advantage, $C$ for the monitor click probability and $s$ for the weight of total number one. Use [92E's monitor assumption](oddcount.md) on the complete input, with $c_j=1-(1-\eta)^j$. Independent random routing and fresh private controls follow preparation. No information about the choices can leak to the receiver except through the stated transformations. The only bit operation is the relative sign. A monitor trial need not provide a sign guess.

Uniform averaging removes coherence across different total numbers. Vacuum carries no bit. The weight in all nonempty sectors must be at least $D$, even giving the reader perfect answers there. Therefore
$$
 C\ge\eta s+c_2(D-s)_+,\qquad
 s\ge\max\left(0,\frac{c_2 D-C}{c_2-\eta}\right),\quad 0<\eta<1.
$$
For any positive total number, superpose a state with all photons in the reference and one with exactly one in the shifted path and the rest in the reference, with equal weights. The two possible sign states are orthogonal. Mixing these at total numbers one and two with vacuum shows sharpness at the lower click boundary. This inference uses the fact that *the very same private turn* acts on both paths. Turning them independently destroys the useful single-photon interference.

## Finite menus and their exact cost

Take $K\ge2$ equally spaced choices. The known [Fourier projection](wholeturn-protocol.md) preserves precisely the matrix elements between total numbers congruent modulo $K$. A pivot in the argument is the block containing the vacuum. The other blocks have no vacuum. For zero singles define
$$
 a=c_K/2,\qquad f(d)=a(1-\sqrt{1-d^2}),\quad 0\le d\le1.
$$
Let $F$ be the lower convex boundary of this curve together with the point $(1,c_2)$. It is the least click probability needed for advantage at least $d$ with no singles. Explicitly, if $c_2\ge a$ then $F=f$. Otherwise put $t=1-c_2/a$ and $d_0=(1-t^2)/(1+t^2)$. Follow $f$ to $d_0$ and its tangent from there to $(1,c_2)$. This follows from $f(d_0)+(1-d_0)f'(d_0)=c_2$.

**Proof.** In the normalized vacuum block let $z$ be the nonvacuum probability. The sign can only act on that part. Even allowing a purification, the absolute overlap between the two encodings is at least $\max(0,1-2z)$. Thus $z\ge(1-\sqrt{1-d^2})/2$ is necessary for advantage $d$, and each occupied component costs at least $c_K$. A superposition of vacuum and a $K$-photon state with *one* photon in the shifted path attains this curve. Every other nonzero block without singles costs at least $c_2$ per unit probability and has advantage at most one. Convex mixing gives the stated bound. Whenever the two-photon point improves the curve, $K>2$ and this point is in a different block. The mixtures are attainable.

At specified single weight $s$ the exact least click rate becomes
$$
 C_{\min}(D,s)=\eta s+(1-s)F\left(\frac{(D-s)_+}{1-s}\right),
$$
taking just $\eta$ at $s=1$. Indeed the block containing the singles may also contain brighter components. Credit every part of that block with perfect information, charge $\eta$ to its single weight and at least $c_2$ to the rest. This relaxes to the displayed bound even if the components were coherent. Attain it by placing the singles in their own ideal pair, with the other components constructed above. For the continuous circle take $F(d)=c_2d$. The expression is convex in $s$ as a perspective. Find the **first** compatible $s$ with $C_{\min}\le C$, checking the minimum separately since the function can rise again. A higher observed click rate can be attained up to the available occupied weight by increasing efficiency, and additional required clicks can be supplied by replacing vacuum-based strategies with perfectly informative bright nonsingles and degrading the answers. In the numerical example the positive lower endpoints already give equality, and at zero one can mix the cheap solution with a higher-cost no-single strategy.

## Why taking a limit can fail

For any fixed bounded number range, choosing more angles than the maximum number reproduces continuous averaging. If the source is unrestricted, its worst case can change with the menu. At .35 efficiency $c_K$ approaches one while $c_2=.5775>1/2$. The limiting finite-menu cost is $(1-\sqrt{1-d^2})/2$, different from $.5775d$. The mathematical distinction is between a fixed source and a guarantee uniform over all sources. A classical noiseless field reader could still read the relative sign at arbitrary nonzero brightness. The quantum limit uses the state overlap and detector law.

Run **python3 -B LocalExchange/wholeturn.py** in the [pinned environment](README.md#replay), seed 92006. [336 explicit constructions](wholeturn-construct.csv) check angle averaging, trace distance and a separate scalar search. [420 random mixtures](wholeturn-states.csv) use increasing number cutoffs only as tests. Identities agree within $10^{-8}$. In [tables](wholeturn-data.csv), $K=0$ denotes the continuous circle. The primary [16-angle test](wholeturn-protocol.md) uses two million independent launches per arm, [92D's source and sign gates](phasesign.md), and the monitor on both paths with .35 lower efficiency. Use exact one-sided .9975 binomial limits, decreasing success by .001 and increasing clicks by .001. Reject zero single weight only if $C_U<C_{\min}((2P_L-1)_+,0)$. Score failed monitor logs as clicks, lost answers as wrong and physical silences and doubles by fair guesses. The [12000 simulations per setting](wholeturn-power.csv) all detected the example with .2% missing, and only 3.29% did with .3% missing.

The calibration must cover all accessible pulse modes, recovery and the actual randomizing operation, including high occupations. A nominal phase-setting tolerance is insufficient by itself. The procedure presumes quantum number and a calibrated gate. It does not derive an elementary action, optical frequency or irreversible click.
