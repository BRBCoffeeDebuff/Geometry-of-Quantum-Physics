# 87G · One small patch cannot reach both poles

[Index](README.md) · [Prior work and test design](firstcap-protocol.md) · [Program](firstcap.py) · [Data](firstcap-data.csv) · [Samples](firstcap-trials.csv) · [Control](firstcap-control.csv) · [Limits](firstcap-optima.csv) · [Test size](firstcap-risk.csv) · [Replay](README.md#replay)

**One small patch of a sphere cannot be near both poles.** This gives a test with just two programs. Ask for a rare first click. Then, after the apparatus has moved, choose whether to look for a second rare click at the top or bottom. If the wave keeps only two normalized complex components with common phase ignored, and its motion is repeatable and gentle enough, one of these pairs must be absent. You need not know which one.

![The first patch after a quarter turn misses both small polar caps. For any fixed rotation at least one of the two joint rates vanishes.](firstcap.png)

## Two instructions for the bench

Start each pair independently. Set the first splitter to $1/8$ and record A or B. Complete the update. Only then choose the next setting, randomly interleaving the two programs. Count every trigger, regardless of the first answer.

| Second probability for A | Count | Independent inputs | Common bounded motion |
|---|---|---:|---|
| $1/8$ | AA | $1/64$ | At least one of these two rates is zero in the ideal test |
| $7/8$ | AB | $1/64$ | The other can be positive |

The unknown zero can be on either row. Independent single excitations sent to lossless binary mixers with ideal projective port measurements give the product rates. Two fresh classical ranks give the same rates. A programmable classical wave device with the specified update gives the geometric prediction by ordinary wave optics.

**What is measured.** In a two-mode emulator read the two powers nondestructively, form the share of one mode, compare it with the setting and retain the sign. A common phase is invisible. In a physical device independently certify this response, absence of extra stored modes and absence of late influence on the update. Keep timestamps and ambiguous or lost records. This comparison does not turn a fractional [Note 12 deposit](../PhaseRouting/README.md) into a photon count. The photon comparator assumes a separate ideal port measurement.

## A distribution-free exclusion

Write the rank as $(1-z)/2$ on the unit sphere of normalized waves, reversing the vertical convention of [86X](keeptheresidual.md) if needed. A at gain $p$ lies in a cap of angular radius
$$
 a=\arccos(1-2p)=2\arcsin\sqrt p.
$$
Allow the update on the first A branch to depend continuously or otherwise on the entire **first gain**. At this fixed gain assume the same map $F$ with spherical distance stretch at most $K\ge1$ on the cap. Every realized output on a good run is within angle $\eta$ of $F$ evaluated at its input. A lossless linear two-mode mixer induces a rotation, hence $K=1$. No area preservation, uniform seed law, bounded total turn or assumptions on the B update are needed for the exclusion.

The two later events lie in opposite caps of radii at most $b=\arccos(1-2q)$ for symmetric tail size $q$, including any tolerance used to enlarge them. If **both** were possible, two outputs must be separated by at least $\pi-2b$. The inputs were at most $2a$ apart. Their outputs are at most $2Ka+2\eta$ apart. Thus
$$
 Ka+b+\eta<\pi/2
 \quad\Longrightarrow\quad
 \min\{\Pr(AA\mid\text{low program}),\Pr(AB\mid\text{high program})\}=0
$$
in the absence of bad runs. The probabilities include the first reading. No rare first answers have been selected out of the denominators.

With $\eta=0$ this threshold is sharp for exclusion from diameter alone. If $Ka+b>\pi/2$ choose a factor $1\le k\le K$ with $\pi/2-b<ka<\pi$ for $0<a<\pi/2$. In polar coordinates of the first cap expand colatitude by $k$, preserve azimuth, then rotate the center to the equator. Radial stretch is $k$ and transverse stretch $\sin(kr)/\sin r\le k$. The cap is geodesically convex. Its image meets both targets in sets of positive area. With nonzero angular tolerance one may also move points toward the respective poles by up to that tolerance. This does not guarantee the product **values** or a global area-preserving continuation. Equality is left out of the robust exclusion.

Without error margins, the largest product rate approached within the exclusion is obtained on $Ka+b=\pi/2$ by maximizing $\sin^2(a/2)\sin^2(b/2)$. Strict concavity of its logarithm on the interior gives the unique optimum $\tan(b/2)=K\tan(a/2)$. For $K=1$, the limiting tail settings are both $(2-\sqrt2)/4$, with product .0214466. The chosen eighths sacrifice some size for slack.

## Calibrated rejection rule

Assume both individual cut errors at most .001 on the normalized probability scale, $K\le1.05$ and $\eta\le2^\circ$. Use $p=q=.126$ for the exclusion. The remaining angular margin is **2.756°**. Certify these limits separately. For linear optics measure the complex transfer matrix and its repeatability with known probes. If claiming a nonlinear stretch bound, supply a physical derivative bound over the whole cap. Finitely many sample points alone do not certify it.

Permit probability at most .001 per arm of a gross error, including any uncontrolled excursion, missed trigger or erroneous classification. This must cover all errors outside the stated bounds. With 1,000 independent starts per arm **reject the common bounded motion only if both counts reach five**. One arm is dominated by a binomial with rate .001. Even though the identity is unknown, the rejection requires that arm to pass. The size is at most .003637 with no scan penalty. Under the independent alternative each rate is at least $.124^2-.001=.014376$. The union bound on the two lower binomial tails gives power at least .9974. This treats the calibration limits as guaranteed. If inferred with uncertainty, allocate a separate failure probability or recalculate the limits. The test does not rule out general hidden-wave models.

## Checks and a counterexample

The [program](firstcap.py) samples uniform directions by normalizing independent Gaussians. Separately for polar angle $r$ and turn $h$ the new height is $\cos h\cos(Kr)+\sin h\sin(Kr)\cos\phi$. Integrate the fraction of azimuth meeting the cut with density $\sin r/2$ up to $a$. For the opposite tail replace $h$ by $\pi-h$. At zero turn the north overlap is the smaller cap in the input coordinates. At a right angle both tails vanish for the eighths. The numerical integration change on refinement was at most $2.11\cdot10^{-10}$. With seed 8707 the maximum discrepancy fell from .00513 or less at 25,000 directions to .00111 or less at 400,000. Simultaneous 99% bounds include all 1,244 reported rate checks. Reused points at different angles are dependent.

The larger-stretch and held-out examples matter. At $K=1.4$ and a right angle both events occur with probability .0039175. At $p=q=.2$ even a rotation gives .01689 in each. Neither equals the corresponding product prediction.

**A failure that passes both programs exactly.** Choose the identity, a right-angle turn or a half-turn with probabilities $1/8,3/4,1/8$ independently per pair. Use a uniform initial direction. The identity supplies only the northern joint event, the half-turn only the southern one, and the right-angle turn supplies neither. Each desired rate is $(1/8)^2$. Rotations preserve the uniform marginals, so every entry of both binary tables agrees with fresh inputs. The control produced 6,199 and 6,319 events in 400,000 starts against 6,250 expected. Each map has stretch one. The lost premise is proximity to **one common map**.

**Assessment.** This is a useful finite test of a local retained-wave mechanism. The elementary angular proof improves on [the very small general dimension bound](densecommands.md) by using the specific cap readout and a repeatable update. It says nothing about an extra spacetime direction, an absolute unit of action or a failure of standard quantum mechanics. Next find out how many possible movements can be excluded without having to identify them.
