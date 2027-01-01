# 81D · Reconstruct a menu from pairs

[Index](README.md) · [Prior work and test design](paircuts-protocol.md) · [Program](paircuts.py) · [Data](paircuts-data.csv) · [Cells](paircuts-cells.csv) · [Grid](paircuts-grid.csv) · [Trials](paircuts-trials.csv) · [Replay](README.md#replay)

**For four known cuts, the six pair overlaps and the individual areas tell us the area of every region.** First identify which sign patterns can actually occur. Without that step, a list of pair overlaps can leave room for some impossible joint patterns. In the most demanding four-direction example so far, the resulting excess in the estimated reserve was only about a millionth of a pulse. It was larger in other examples.

This shortcut uses an established theorem on arrangements of planes. It computes the cost of a specified geometry. It does not settle the global four-setting optimum. The overlaps here describe what a hypothetical arrow would answer in several possible settings. A qubit experiment with a single final setting does not measure these simultaneous answers.

![All sixteen word probabilities from the overlap method checked against direct integration. Omitting the geometry can inflate the bound.](paircuts.png)

## Why the regions matter

Use the [same four-setting reserve problem](smallmenu.md). Put the pure direction $s$ along $z$. The unit arrow $x$ lies in the open upper hemisphere almost surely. Project from the origin to the plane $z=1$. This time each sign boundary is a straight line, because the sign of $a_i\cdot x$ is unchanged by positive rescaling. This projection changes the density relative to the uniform disk. We use it only to decide which sign words are possible.

Let $X_i$ be the indicator of a positive sign. On any three lines the plane has at most seven open regions. Start with one and add lines successively. The $j$th line is divided into at most $j$ pieces by the earlier ones. Degeneracies can only reduce the number. Thus one of the eight possible triples must be missing. Its indicator is a product of three factors $X_i$ or $1-X_i$ vanishing on the support. Expanding it expresses the cubic monomial as a polynomial of degree at most two on that support.

Now reduce any monomial containing three or more different factors by this rule, multiplying by the remaining factors. The degree strictly decreases. Every region indicator is a polynomial in the signs, so **its expectation is determined by the constant, singles and pair expectations**. This works for any finite number of lines. It is the elementary planar case of the [Varchenko–Gel'fand basis result, Dorpalen-Barry, Theorem 1](paircuts-protocol.md). The assumption of no mass on ties matters. For four cuts there are at most eleven unknown region masses and eleven equations, possibly redundant.

## Six overlaps without sampling

The incoming density on the sphere is $(s\cdot x)_+/\pi$ with respect to surface area. For two axes $a,b$ intersect the three positive hemispheres with normals $n_i=s,a,b$. On the great circle perpendicular to $n_i$ the other two inequalities cut out an arc of length

$$
 L_i=\pi-\angle(n_i\times n_j,n_i\times n_k)
$$

for distinct nonparallel normals. The [vector area identity](diskclock-protocol.md) used here follows directly from Stokes' theorem. Dot $\tfrac12\oint x\times dx$ with any constant vector and apply Stokes to half its cross product with $x$. On the positively oriented boundary arc $x\times dx=n_i\,dl$. Therefore

$$
 E[X_aX_b]=\frac{1}{2\pi}\sum_i(s\cdot n_i)L_i .
$$

Coincident normals remove a constraint, opposite ones give zero area and tangent cases follow by continuity. Singles are $(1+s\cdot a)/2$. These formulas involve only probabilities in the hidden model.

Build a column $(1,X_i,X_iX_j)^\top$ for each feasible word and solve for the region probabilities. The reduction argument proves full column rank. For each wiring, average the sum of required pad maxima using these probabilities. To relax the support restriction, allow all words with nonnegative probabilities and the same moments. Maximize a scalar constrained to lie below every wiring's mean. This linear program gives an upper bound because the actual joint law is feasible.

## Checks, an error and what remains open

Run `python3 -B LocalExchange/paircuts.py` in the [replay environment](README.md#replay), seed 81004. For the held-out geometry the reconstructed best-wiring mean is .9838874065 and the relaxed ceiling .9838885805. In random case 18 the allowance is .00540364. The [five-setting check](smallmenu.md) returns 1.0122252497 by the new method. Parallel, repeated, balanced and polar degeneracies are included. A separate angular integral at 32,768 points agrees on every tested cell and moment within .0001. Independent sphere samples using 360,000 draws per designated example pass .004 absolute tolerance. Refinement and samples test arithmetic only.

An early feasibility routine on the unbounded plane treated an indeterminate solver status as an empty region. In random case 37 it missed word 0001 with probability about .012975. The inconsistent moment system exposed it. We now maximize common strict slack in all the hemisphere constraints, including $s\cdot x>0$, on the bounded cube $[-1,1]^3$. Scale invariance justifies this test. The program requires solver success. The numerical $10^{-8}$ cutoff is for these listed examples only. It is not a reliable way to discard arbitrarily narrow regions in a universal proof.

**Decision.** Keep the two-area reduction and the geometric support check. Neither the sample of directions nor the linear relaxation alone establishes a global ceiling. Next seek a bound covering the continuous range of azimuths and tilts. If that fails, state the uncovered cases explicitly.
