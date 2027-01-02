# 88U · A sharp finite probability test

[Index](README.md) · [Prior work and test design](spliterrors-protocol.md) · [Program](spliterrors.py) · [Data](spliterrors-data.csv) · [Settings](spliterrors-weights.csv) · [Extremizers](spliterrors-trials.csv) · [Broken controls](spliterrors-broken.csv) · [Replay](README.md#replay)

**A 70/30 analyzer can be checked with two mixtures of settings.** Choose a path split from the first list and count yes answers without looking at the remote tag. Repeat with the second list. Multiply the difference in these two fractions by **1.6**. Under the assumptions below that gives the signed error in the joint probability of tag one and yes at the 70/30 target.

For example, a rate difference of .005 implies a joint error of .008. If the tag itself occurs exactly one third of the time, the conditional answer rate is .724 instead of .700. Estimating a joint probability and dividing by an uncertain small tag rate would require a separate error calculation.

The [weight table](spliterrors-weights.csv) needs 22 of the 66 possible splits in steps of one tenth. Divide its three input columns by ten. A positive or negative signed count gives the number of tickets to place in the corresponding draw, using its absolute value. Each draw has 48 tickets. For example $(.7,0,.3)$ gets 21 tickets in the positive draw.

![Independent optimizations and the largest possible deviation when totals have a given spread](spliterrors.png)

## Exact statement

Keep one frame of [88T](threerays.md). Write $f_i(x)$ for the **joint** probability of tag $i$ and yes at squared projection $x$, with $i=0,1,2$. Assume a response depending only on that projection for the given tag. For a split $x+y+z=1$ let $S(x,y,z)=f_0(x)+f_1(y)+f_2(z)$ be the untagged total. First take $f_i(0)=0$ and $\sum_i f_i(1)=1$. The three tag weights need not be given.

For $t=k/n$ in lowest terms, $0<k<n$, let $R$ be the range of the totals on the denominator-$n$ triangle. Then
$$
 |f_0(t)-t/3|\ \le\ C_t R,\qquad C_t=1+(k-1)/n .
$$
The same holds with any tag singled out. The coefficient is **sharp for this total-range premise**, even if all three responses must be continuous and increasing and the range is taken over the whole simplex. Additional restrictions such as a joint fit to both entire frames may improve it. At $t=1$ the normalization and three vertices give the sharp coefficient $2/3$. At zero the error is zero.

For the optical application, if both no-signalling comparisons of each [phase pair](threerays.md) have errors at most $\epsilon$ in probability and the angle rule is exact, each total is within $2\epsilon$ of the common equal-split total. Hence $R\le4\epsilon$. That last conversion need not be sharp.

## A finite identity

Use integer arguments for grid entries in this proof, so $A(j)=f_0(j/n)$, $B(j)=f_1(j/n)$, $C(j)=f_2(j/n)$ and $S(i,j,l)=A(i)+B(j)+C(l)$. For $j=0,\ldots,n-1$ consider
$$
 A(k)+B(j)-B((j+k)\bmod n).
$$
On summing, the two lists of $B$ values cancel. With the zero endpoints the summands equal the following combinations of complete, observable rows.

| Index | Rows to add | Rows to subtract |
|---|---|---|
| $j<n-k$ | $S(k,j,n-k-j)$ | $S(0,j+k,n-k-j)$ |
| $j=n-k$ | $S(k,n-k,0)$ | none |
| $j>n-k$ | $S(k,0,n-k)+S(n-j,j,0)$ | $S(n-j,j+k-n,n-k)$ |

Subtract $k/3$ times the sum of the three vertex rows, which is one. Each side now has total row weight $n+k-1$. Divide by $n$. Thus $A(k)-k/(3n)=C_t(\bar S_+-\bar S_-)$ for two actual probability mixtures. This proves the bound without assuming any pattern between grid points. Using a finer grid containing the same fraction cannot improve the guarantee below the sharp example that follows.

## Why the coefficient cannot be lowered

Let $a_j$ be the position of $j$ in the cyclic list $0,k,2k,\ldots$ reduced modulo $n$, starting at position zero. Coprimality visits every residue. Put $a_n=0$. On interior indices set
$$
 v_1(j)=v_2(j)=(j-a_j)/n,\qquad v_0(j)=1+v_1(j).
$$
Set all deviations to zero at 0 and $n$. For any three indices summing to $n$ the sum of their positions is a multiple of $n$. With three interior entries this multiple is one or two, so the row deviation is one or zero. With two interior entries the positions add to $n$ and the deviation is one exactly when the first entry is interior. At vertices it is zero. The range is one. At the target $a_k=1$, so $v_0(k)=C_t$.

Set $f_i(j/n)=j/(3n)+h v_i(j)$ and interpolate linearly between grid points. For sufficiently small nonzero $h$ these are increasing probabilities between 0 and $1/3$, with exact endpoints. The row sum is affine on each small triangle cut out by the three coordinate grids. Its extrema are reached at grid points. Thus the full range is $|h|$ and the bound is attained. At the unit endpoint, linear functions whose slopes differ from $1/3$ by $2h/3,-h/3,-h/3$ attain the endpoint bound.

## What has to be calibrated?

With arbitrary endpoint responses the exact quantity recovered by the signed lists is
$$
 f_0(t)-f_0(0)-\frac t3\sum_i[f_i(1)-f_i(0)] .
$$
This follows by subtracting each empty-input value, which shifts all totals by one common constant. Let $L=\sum_i[f_i(0)+w_i-f_i(1)]$, with $w_i$ the actual tag masses summing to one and $f_i(1)\le w_i$. The correction to obtain $f_0(t)-t/3$ is $f_0(0)-tL/3$. The controls include a constant-sum apparatus with biases at both endpoints. It escapes the uncorrected test.

If an observed untagged total differs from its ideal sum model by at most $\beta$ in every setting, the inferred joint deviation can change by $2C_t\beta$. This is a conditional statement about the model. Matching angles on paper does not bound the physical discrepancy. The [missing comparison and intervening-angle controls](spliterrors-broken.csv) hide errors .009 at .70 and .006 at .75 respectively. Finite tests do not certify arbitrary unknown functions at untested angles.

## Checks and a possible instrument

Run **python3 -B LocalExchange/spliterrors.py**. Independent linear programs on 131 targets through denominator 23 agree with the formula to $10^{-9}$. They allow distinct functions and arbitrary full-input masses subject to their sum. The code checks the signed row identity and the attaining examples with integer arithmetic for every reduced interior fraction through denominator 37. It also interpolates the smaller denominator into larger grids. [Signed response tables](spliterrors-trials.csv) include both signs. The calculations contain no sampled experimental data.

For one new test, hold Alice's frame fixed. Prepare Bob's analyzer using the positive square roots of each randomly chosen split. Randomly interleave the two lists, without sending their identities to the readout. Use 150,000 independent heralded trials per list. Classify every trial by a fixed binary event and log failures, remote omissions, arrival times and coincidences. With a common independent efficiency .72 for Bob and no background, a latent list difference .01 gives .0072 recorded. The usual ideal prediction is a constant $1/3$ before loss. Reject equal recorded rates when the absolute difference exceeds .00496 plus a certified differential allowance, two-sided Hoeffding level .05. For the joint-error interpretation correct the efficiency, bound offsets, calibrate empty and full settings separately, and include source imbalance and unwanted phases in the uncertainty. A setting-dependent loss can mimic the signal. No inference about an action quantum follows.

This simplifies one selected functional comparison. The more important open issue is the assumption that a tagged answer sees only one projection. An apparatus can violate that symmetry without signalling. Which actual operations would constrain it?
