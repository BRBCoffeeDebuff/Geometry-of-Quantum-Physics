# 60X · Two dimmers expose a limit of the classical imitation

[Index](README.md) · [Prior work and test design](filters-protocol.md) · [Program](filters.py) · [Data](filters-data.csv) · [Mixtures](filters-mixture.csv) · [Checks](filters-tests.csv) · [Replay](README.md#replay)

**Half power fails.** Replace the single steep response of [60W](response.md) by a mixture of thresholds. Classical waves can then reproduce the weak quantum source at full and half transmission, even if **both** laboratories independently switch filters. Keep the same instruments but use 17% transmission in one lab and 50% in the other. A comparison of just three coincidence probabilities can rule out this whole class of waves. Neither comparison discards trials.

![Filter choices showing large changes in the gap and reduced power for brighter sources](filters.png)

This is a conditional distinction between a classical field read by a monotone intensity counter and a specified quantum optical preparation. Both the interpretation of the recorded click and the preparation model matter. It is not a Bell test against unrestricted local variables. We found the settings by a search. The proposed data to test them would have to be fresh.

## What to count

Choose the same axis from the three in [60V](two-counters.md) with equal chance, and randomly choose one of its two outputs in A. In B watch the corresponding output in the conjugate basis, or its opposite. Denote the unconditional probabilities of two clicks by $p(t,u)$ for corresponding and $q(t,u)$ for opposite outputs at intensity transmissions $t,u$. No factor of two here. Randomize all choices independently of the source. Record singles and nulls too.

The simple inequality found in the search is

$$
p(0.17,0.5)-q(1,0.5)-\tfrac12 q(1,1)\le0.
$$

Under the assumptions below the inequality holds even for abrupt thresholds. At the specified squeezed source it predicts a conflict of $0.00439841-0.00176054-0.00170787=0.00093000$. With mean 0.02 the excess is 0.000804. With mean 0.37 it is negative and the comparison is inconclusive. A bright beam need not help. These numbers use the [60P determinant](paired.md) at efficiencies $a t,b u$. For any given setting the quantum four cells are determined by either coincidence $J$ and singles $m,n$ as $(1-m-n+J,n-J,m-J,J)$, with $m=1-(1-x)/(1+\mu at)$ and the corresponding expression for B. Local singles do not depend on the far detector setting.

## Why a finite check covers infinitely many response laws

Retain the geometry of [60W](response.md) and drop the restriction on gain. A local field has a three-component Stokes vector $r$ of length at most one. In common units the selected powers are $t(1\pm r_i)/2$. Total intensity can be absorbed into the response. A local response is any weakly increasing firing probability depending on the chosen port solely through that power. It can vary with shared preparation data that are independent of future choices. Conditional on the preparation and local response randomness the outcomes are local.

1. Comparing each response to a uniform random number, fixed across hypothetical settings within one draw, makes the firing settings an upper set in the order of powers. Any such set on finitely many inputs can be written as power above a threshold $z$. Equal powers give identical decisions in this representation. This coupling preserves the observed conditional probabilities with independent local draws. Constant responses and vacuum give the all or none patterns as needed.
2. Work with sorted $|r_i|$ and restore signs and order later. At fixed $0<z<1$, local changes occur at $|r_i|=|2z/t-1|$ when $z<t$. Include 0 and 1 as endpoints. The ordering can change only at $z=t$, $z=t/2$ or $z=tu/(t+u)$ for a pair of local transmissions. The program partitions there. Open cells suffice because one can put the threshold strictly between distinct power levels and then perturb the vector into the open unit ball. No positive-measure assumption about fields is used.
3. Pick three of the resulting intervals with repetition. Their lower endpoints are affine functions $l_j(z)$ on that threshold interval. A vector in the open ball exists exactly when the minimum of $\sum_j l_j(z)^2$ over its closure is strictly below one. A successful endpoint can be moved just inside. The program tests these rational quadratics exactly and constructs representatives. The case of a vanishing lower endpoint is allowed.
4. For each pair of local patterns average over all common signed permutations of the three coordinates. Any target with the benchmark symmetry is unchanged by this averaging. Inequalities in the averaged probabilities hold even without symmetry of the input. The six choices of the first label have equal weight. Keep A canonical and include every relative signed permutation at B. This reduces the problem to convex combinations of finite integer tables divided by six. The argument uses relabeling of allowed fields, without assuming that all reflections are physical optical gates.

For the unequal filters there are 1,698 distinct averaged tables. The program checks the simple inequality multiplied by twelve in integer arithmetic on every one. For the quarter-power comparison there are 1,488. Write the vector $v$ in the order

- A singles at reduced and full transmission, then B singles in the same order
- corresponding coincidences at reduced/reduced, reduced/full, full/reduced and full/full
- crossed coincidences in that order.

At a quarter on both sides the scalar product with $(0,0,3,-4,4,0,1,4,-6,4,0,-8)$ is nonpositive on every table. On the primary prediction its exact value is $869300559807887/348190055033534000>0$. This complicated score is retained as a control. The three-term test is easier to implement.

## Exact failure at half power

The [mixture table](filters-mixture.csv) gives 13 representative pairs for each brightness with exact rational weights and decimal coordinates inside their cells. Each row is averaged over the same 48 signed permutations on both sides. Coordinates at B already use the conjugate convention. Choose the listed vectors and thresholds before seeing the settings. There is no need to tune the detector to each trial. One can equivalently fix a positive threshold at one and make the local intensities the reciprocals of the positive listed thresholds. Partially polarized light is allowed.

A numerical linear program finds a support. The script solves anew on that support by rational elimination and verifies positivity, normalization and every exact optical rate **before** dark events. Both models then add independent dark events of probability 0.0001. A distinct replay uses the listed representative geometry and all 48 permutations to check each of four cells in every one of the 48 settings. The maximum error is below $10^{-14}$ for each of the three preparations. Different brightnesses have separate fits. Removing the common transmitted-power ordering would enlarge the model again.

## Reproduction and decision

[Checks](filters-tests.csv) include independent random pure and mixed polarization vectors at 200, 5,000 and 25,000 samples, seed 6136. Replacing the quarter transmission by half invalidates the quarter inequality as intended. [Search data](filters-data.csv) record all 28 examined designs, including those with no detected gap. The exploratory optimization maximizes the excess over the classical ceiling with each coefficient in $[-1,1]$. The left panel uses those scores, the right uses fixed coefficients divided by the sum of absolute weights. A numerical zero alone certifies nothing. No priority claim follows from the literature search.

As a preliminary precision estimate use three independent groups of 50 million pumps each for the three-term test. Bound all upward systematic error by 0.00010 and reject the classical null above 0.00055. Conditional on that budget the Hoeffding bound is $\exp[-2(50\,000\,000)(0.00045)^2/2.25]<0.00013$. The 28 designs used calculations only. Testing all 28 on data requires family correction with a separate range calculation for each. The estimate assumes the exact geometric premises. An unknown steep response can amplify arbitrarily small power errors. The next step is to prove a calibration margin and reduce the trial cost before recommending an instrument.

**Simplicity check.** This replaces an unknown function by an exhaustive order comparison, but the enumeration is more complicated than the conventional optical prediction. A direct explanation of the three-term score is preferable. It remains a test of detector assumptions, with no inference about which single pulse contained a photon.
