# 69E · What the energy source keeps

[Index](README.md) · [Prior work and test design](supplyphase-protocol.md) · [Program](supplyphase.py) · [Data](supplyphase-data.csv) · [Checks](supplyphase-checks.csv) · [Trials](supplyphase-trials.csv) · [Replay](README.md#replay)

**Paying for the same marker in two ways changes what a reader can learn.** Imagine one supply handing over a prepared wave. In a second machine, each possible height reached by the marker lowers the supply by that many steps. The second supply keeps a clue about the height. If we put it out of reach, the marker has less interference between heights. Here that interference carries the route information.

Take the same eight pulses and the least energetic register from [69D](meterenergy.md). Neither the entire outgoing pulse state nor any measurement of the marker's energy distinguishes these two writers. But a reader given the marker **and an independently calibrated clock** can try to guess all four middle routes together.

| Preparation | Best whole-word success | Quantum information in the marker |
|---|---:|---:|
| Supply transferred to the marker | 8.5356% | .05320 bits |
| Shift over four usable levels, optimized for guessing | 6.8233% | .01054 bits |
| Shift from one known energy | 6.2500% | 0 bits |

The 9.236% ceiling of [69B](routeguess.md) allowed a different writer. Here we take the writer that maximizes quantum information and minimizes energy at that maximum. With only one marker, no clock and energy-preserving readout, **all three rows give 6.25%**.

![Whole-word guesses and corresponding information as more levels become available](supplyphase.png)

## Two exactly conserving writes

Keep the signal paths degenerate. A fresh marker starts at energy zero, with levels $jD$, $0\le j<d=2^m$. Let $p_j$ and the distinct binary masks $k_j$ be the [ordered assignment](meterenergy-levels.csv), $a_j=\sqrt{p_j}$ and $s_{xj}=(-1)^{x\cdot k_j}$ for uniform interior word x. Assume arbitrary energy-preserving controls on the indicated subspaces and a nondegenerate supply ladder with the same spacing D. Define a pure tag with amplitudes $s_{xj}a_j$.

* **Consumption.** Prepare the supply with amplitudes $a_j$ on levels j. Swap it with the marker, then write the signs controlled by x. The swap commutes with total energy, as do the signs. The supply finishes at zero. This spends the full coherent resource, of mean energy $.01577025D$ in the low-energy example. Preparing the initial wave is a physical assumption.
* **Equal shifts.** For each initially occupied level l, map
$$
 |x,l,0\rangle\ \longmapsto\ \sum_j s_{xj}a_j|x,l-j,j\rangle .
$$
Take amplitudes c on L consecutive levels starting at $l_0\ge d-1$, zero elsewhere. Every column has the correct total energy, is normalized and is orthogonal to the others. Extend to a unitary within each energy. This is the [known ladder construction](supplyphase-protocol.md). In one use at L=4 our optimum starts with mean $16.5D$ including 15 levels below the usable window. Most of this remains. For two guaranteed uses use $l_0=30$. The shift construction imposes the same amplitudes at every occupied l. This restriction is essential.

The final joint tag overlap for x and y in either case is $\sum_j p_j s_{xj}s_{yj}$. Thus the reduced pulse channels agree on all inputs. The marker histogram is p and the mean loss of the supply is $D\sum_j j p_j$. Exact return of that supply with no other payer is impossible for positive loss. A reusable reference for some observations is a weaker property.

## Exact optimization for the shift writer

The marker for word x has entries
$$
 (\rho_x)_{ij}=s_{xi}s_{xj}a_i a_j\sum_l c_{l+i}\overline{c_{l+j}} .
$$
All its diagonal entries are independent of x. Every energy-invariant effect for a single nondegenerate marker is diagonal, hence uninformative. A phase-sensitive readout requires a clock aligned with the supply. The average state is diagonal by character orthogonality and all conditional spectra coincide. The Holevo information in bits is $H(p)-S(\rho_0)$.

Average any guessing measurement over the word translations and corresponding sign unitaries, relabeling the guesses. It has the same mean success. Its effect for guess zero has diagonal $1/d$ by completeness and distinct characters, so each entry has modulus at most $1/d$ by positivity. This bounds success by $\sum_{ij}|(\rho_0)_{ij}|/d$. Replacing c by its absolute values can only increase this bound. The bound is attained for those nonnegative amplitudes by the orthonormal readout with components $s_{xj}/\sqrt d$. Mixed supplies cannot do better by linearity for fixed readout.

The optimization is now the top eigenvalue of one real matrix indexed by the L levels,
$$
 K_{rs}=\frac1d\sum_{j=0}^{d-1-|r-s|}a_j a_{j+|r-s|},\qquad
 P_{\rm shift}=\lambda_{\max}(K).
$$
Expand the above sum and collect terms with a common shift difference. This gives $c^\top K c$ for nonnegative c of norm one. A maximizing eigenvector may be taken nonnegative entrywise. With two marker levels the tridiagonal answer is $1/2+\sqrt{p_0p_1}\cos(\pi/(L+1))$, the [familiar sine profile](supplyphase-protocol.md). Many frequencies generally need a different profile.

The fully consumed success $(\sum_j a_j)^2/d$ follows from the same measurement argument with pure tags. It is strictly higher at every finite L with two or more occupied marker levels. The overlap of a unit vector of finite support with a nonzero shift is strictly below one by Cauchy and the impossibility of finite periodic support. A flat supply gives overlaps $(1-|i-j|/L)_+$ and converges to the pure result. The information curve in the figure uses the **guessing** optimum, so its dip for the reversed ordering does not establish a dip in maximum information. A shorter support remains feasible as L grows.

## Reuse, controls and comparison

Ignoring one write mixes translated supply states with weights p. Shifting an entire finite vector inside the reserved window preserves each shift overlap, so the next marginal marker is the same. The two markers are correlated. In the L=4 case two guesses made with the same Fourier readout both succeed with probability .00475850 versus .00465575 with independent supplies. The initial mean for this check is the two-use value in the [data](supplyphase-data.csv). There is no claim of indefinite reuse. A source starting diagonal stays uninformative to one marker. Reversing the assignment raises the mean paid to $.05614875D$ and lowers L=4 success to 6.3257%.

The code evolves the joint source and marker, checks visible overlaps and energy, and verifies the measurement bound using diagonal dual matrices. It tests random complex amplitudes, a direct swap, a second write, and the two-level formula through L=256. Tolerance $10^{-9}$. The [simulated trials](supplyphase-trials.csv) use seed 69005 and 24,000 batches per case within five standard errors.

For a two-model comparison record a Fourier guess before opening the middle routes on each of 250,000 independent blocks. Favor consumption at 19,199 correct or more. Under either specified law and total absolute success bias at most .001, the larger wrong choice probability is below $2\times10^{-43}$ by binomial tails. This very small number rests on **systematic calibration**. Check the supply window by spectroscopy, marker and route responses with known states, clock alignment by a separate fringe measurement and independence by randomizing runs. Count missing trials and include any possible ambiguity in the bias. Uncontrolled phase can remove the advantage entirely. Other instruments could imitate either rate. This discriminates two engineered writers, all within standard quantum physics. The scale D and the clock were supplied.
