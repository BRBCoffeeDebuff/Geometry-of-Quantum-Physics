# 73N · Can another system know the route?

[Index](README.md) · [Prior work and test design](routecopy-protocol.md) · [Program](routecopy.py) · [Data](routecopy-data.csv) · [Certificates](routecopy-checks.csv) · [Random circuits](routecopy-random.csv) · [Power](routecopy-power.csv) · [Trials](routecopy-trials.csv) · [Replay](README.md#replay)

**Imagine a box that flashes left or right. Could a second box, cut off from those flashes, have kept a perfect copy of which side lit up?** A count of the flashes alone cannot decide this. Try comparing the wave at each port to the same empty preparation. If both ports preserve nearly all the phase they could carry, the two possible records in the second box must each be close to the record made by an empty launch. This leaves little room to tell them apart.

For example let the routes occur 70% and 30% of the time. Let the signed averages in the [two-launch comparison](signswap.md) be .343 and .147, which are 98% of their respective maxima. **Even the best outside observer can succeed only between 70% and 73.7622% of the time.** Always betting on the common route already achieves 70%. If we could match the two outgoing waveforms optimally and bring them together, at least 96% of the ideal field overlap would survive. The local tests alone do not tell us what waveform or phase shift to use.

![On the left the maximum guessing probability for three pairs of route weights. On the right a shared phase error lets a reader exceed the ceiling computed for independent launches.](routecopy.png)

On the right the reader commits to a guess before seeing the route. The error bars are one-sided limits obtained from simultaneous intervals. The last pair fails because **two launches can agree with each other even when neither agrees with a fresh reference**. This is also a way to rule out a particular implementation of a phase test.

## Preparation and observable

Let the physical ports have one distinguished empty vector each and arbitrary occupied spaces. Include the purifier of the initial apparatus in the external system E. Assume a common isometry
$$
 |0\rangle\longmapsto|\mathrm{empty}\rangle |e\rangle,\qquad
 |1\rangle\longmapsto\sum_i\sqrt{q_i}\,|\chi_i\rangle_{iE}
                  |\mathrm{empty}\rangle_{\bar i}.
$$
Each unit vector $\chi_i$ occupies port i exclusively. The positive route probabilities sum to one. Omit routes of zero probability. The orthogonal sectors make the two columns orthonormal. On input one the external records conditional on measuring the route are $\rho_i=\operatorname{Tr}_i|\chi_i\rangle\langle\chi_i|$. Guessing concerns this joint measurement, with no claim of a pre-existing path. No unmonitored loss is allowed. Count a loss as a physical route only if the required measurements on it are available.

Use fresh independent copies of this map in [73M](signswap.md). With signs $s,t$ uniformly and independently chosen in the two balanced empty/excited inputs, the exchange outcome at i is $W_i=\pm1$. The sign average isolates the squared norm of $(I\otimes\langle e|)\chi_i$, weighted by the route probability. Thus all of the following are fixed by port data alone,
$$
 S_i=\mathbb E[stW_i],\qquad u_i=2S_i=q_i\langle e|\rho_i|e\rangle,
 \qquad v_i=q_i-u_i,\qquad a_i=u_i/q_i .
$$
These quantities are dimensionless with $0\le u_i\le q_i$. The label e always denotes the **same** external state. Phases and the internal mode basis are unknown.

## Sharp range from the measured weights

Let $P_*$ be the best probability of a correct external guess over all measurements $M_i\ge0,\ \sum M_i=I_E$. Over all apparatuses realizing the observations its range is the closed interval
$$
 \boxed{\ \max_i u_i+\max_i v_i\ \le P_* \le\
 \max_{\substack{0\le t_i\le a_i\\\sum_i t_i\le1}}
 \sum_i \left(\sqrt{u_i t_i}+\sqrt{v_i(1-t_i)}\right)^2\ } .
$$
The left endpoint applies to an observer with **all** of E, the right endpoint to any observer restricted to E or part of it. A particular reader could do worse than the left endpoint.

**Lower endpoint.** Measure the projector onto e and its complement. For each result choose the route with the largest joint weight. This gives the stated sum, at least $\max_i q_i$. It is optimal for commuting tags $a_i|e\rangle\langle e|+(1-a_i)|f\rangle\langle f|$ with one common f orthogonal to e. Their two populations contain the entire record. Two internal occupied modes per port suffice to purify them.

**Upper endpoint.** A measurement that guesses i on input tag i with probability $r_i=\operatorname{Tr}M_i\rho_i$ guesses i on the empty tag with probability $t_i=\langle e|M_i|e\rangle$. The latter probabilities sum to one. Split the inner product of a purification of $\rho_i$ and a purification of the empty tag with maximal overlap by inserting $M_i$ and $I-M_i$. Cauchy–Schwarz on their square roots gives
$$
 \sqrt{a_i}\le \sqrt{t_i r_i}+\sqrt{(1-t_i)(1-r_i)}.
$$
Equivalently two unit vectors with coordinates $(\sqrt{x},\sqrt{1-x})$ at $x=t_i,r_i$ make an angle no larger than $\arccos\sqrt{a_i}$. For $t_i\le a_i$ this gives the displayed summand as an upper bound on $q_i r_i$. For $t_i>a_i$ use $r_i\le1$, which corresponds to replacing $t_i$ by $a_i$ in the summand. This clipping explains the inequality in the sum constraint.

**Attainment.** If $\sum a_i\le1$, take orthogonal tags $|i\rangle$ and let e have components $\sqrt{a_i}$ along them, with any remaining norm in a spare direction. Perfect guessing follows. Otherwise each summand increases up to its peak at $a_i$ so an optimizer has $\sum t_i=1$. In an orthonormal basis set
$$
 |e\rangle=\sum_i\sqrt{t_i}|i\rangle,\qquad
 |\phi_i\rangle=\sqrt{a_i}|e\rangle+
  \sqrt{1-a_i}\,\frac{|i\rangle-\sqrt{t_i}|e\rangle}{\sqrt{1-t_i}} .
$$
At $t_i=1$ take $\phi_i=e$ since $a_i=1$. These pure tags have the required projections. Reading the basis gives precisely the upper sum. In particular **a perfect external record is possible exactly when $\sum a_i\le1$**. Align e in the two constructions, pad with unused dimensions and interpolate the density matrices convexly. All constraints persist and optimal success varies continuously since a change in success is bounded by the weighted sum of trace norms of the changes. Purify each resulting tag inside its own occupied sector. This gives the whole interval if internal dimensions are unrestricted. It makes no claim of simultaneous attainment of other optima.

**One variable for any number of ports.** The summands are concave. Penalize their total allocation by $\lambda\ge0$ and maximize each independently on $[0,1]$. No maximizing allocation need exceed $a_i$. The upper endpoint equals
$$
 \min_{\lambda\ge0}\left\{\lambda+\frac12\sum_i
 \left[q_i-\lambda+\sqrt{(u_i-v_i-\lambda)^2+4u_iv_i}\right]\right\}.
$$
Indeed the maximum of each penalized summand is the larger eigenvalue of the two by two real matrix with diagonal $u_i-\lambda,v_i$ and off-diagonal $\sqrt{u_i v_i}$. Take the squared first component of its positive leading eigenvector when both entries are present. This decreases continuously from $a_i$ to zero. At linear terms choose an endpoint and fill a fractional allocation at equality. Thus either $\lambda=0$ suffices or a price can be chosen to allocate exactly one, proving equality. Uniform priors and equal a recover [Pauwels et al. Eq. (7)](routecopy-protocol.md).

## Two routes and actual interference

With $b=\max(0,\sqrt{u_1u_2}-\sqrt{v_1v_2})$ the upper endpoint becomes
$$
 P_+=\tfrac12(1+\sqrt{1-4b^2}).
$$
To see why, choose purifications of the two tags aligned along e in a common auxiliary space. Their scalar product has modulus at least $b/\sqrt{q_1q_2}$ by the triangle inequality. Giving the observer this extra purification can only improve a guess. The binary Helstrom rule follows by taking the positive eigenspace of $q_1\rho_1-q_2\rho_2$, and for pure states diagonalizing this rank-two difference gives the formula. Oppositely directed remainders attain it when $b>0$. Orthogonal tags attain it otherwise. This is the established [common ground state construction](routecopy-protocol.md) with the observed local comparisons supplying the weights.

In the coefficient matrix $B_i$ of $\chi_i$ take rows for occupied modes and columns for E. The normalized off-diagonal block between two routes of the reduced wave is $B_i B_j^\dagger$ after division by $\sqrt{q_iq_j}$. The maximum interference amplitude after lossless mode matching, allowing empty padding and optimizing the relative phase, is its trace norm $K_{ij}$. This follows by singular value decomposition. In a balanced recombiner for an isolated pair the fringe visibility is $2\sqrt{q_iq_j}K_{ij}/(q_i+q_j)$. Resolve the matrix product along e and its complement. The first term has trace norm $\sqrt{a_i a_j}$. The second has trace norm at most the product of its factors' Frobenius norms. Hence
$$
 \max(0,\sqrt{a_i a_j}-\sqrt{(1-a_i)(1-a_j)})\le K_{ij}
 \le\sqrt{a_i a_j}+\sqrt{(1-a_i)(1-a_j)}.
$$
Both are sharp for that pair by choosing aligned, opposed or partially opposed pure tag remainders. A fixed unmatched interferometer can show zero contrast. At .98 on both sides the lower limit is .96, giving binary visibility at least .8798 after optimal matching. This excludes a perfectly readable external route record **under the stated assumptions**. It does not reconstruct a state or determine the instrument's phase.

## How to break the test

Let E contain two independent sign bits in equal quantum superpositions. The empty input leaves them alone. Conditional on route i apply a phase flip to bit i. The two resulting states are orthogonal and separately orthogonal to the empty tag. Reading the bits in the plus/minus basis guesses perfectly on individual input-one trials. Fresh register pairs give $S_i=0$. If **the same register is reused for both launches** tracing it produces a mixture over the same two classical signs on each traversal. Every local exchange then compares equal unknown signs. It reports $S_i=q_i/2$, just as in a device with no record. In the separate single-launch guessing arm the perfect record persists. A classical wave given common random phase shifts also passes this pair comparison. Access to a quantum tag or an explicit alternative reader model is needed for the external test.

## Independent checks and a possible experiment

* [Code](routecopy.py) forms port states for each sign by tracing amplitudes and evaluates exchange directly. The search uses monotone allocation and separately minimizes the scalar upper bound. For both endpoints it checks a measurement and the matrix $Y=\sum_i q_i\rho_i M_i$ for Hermiticity and $Y\ge q_i\rho_i$ for every i. This bounds **any** reader by $\operatorname{Tr}Y$ since the effects sum to identity. Complex conjugating all tag matrices and effects together simply changes the coefficient convention. [Held-out and edge cases](routecopy-checks.csv) include a 60/30/10 split with possible success .66 to .857216. [Random circuits](routecopy-random.csv) compare arbitrary projective readers, exact binary discrimination and singular values of the reduced cross block. The scalar minimizer loses about $2.3\times10^{-9}$ at one tied linear term, below the $10^{-8}$ tolerance.
* On a programmable device, randomly interleave four arms with n records each. Measure the route on input one, run the two independent signed swap comparisons on separate pairs, and in the last arm commit to a tag guess on input one before reading its route. This costs $6n$ launches. Use calibrated controlled swaps with a binary ancilla, separate fresh tags and phase checks against an external source. Test empty and known occupied inputs, routing labels and reader errors on separate calibration runs. Include missing and ambiguous readings under a bounded error budget or report inconclusive. Neither a click threshold nor postselection measures the proposed means.
* For the [registered test](routecopy-protocol.md) use $r=\sqrt{\log(8/.001)/(2n)}+.002$. Hoeffding and a union bound give simultaneous coverage at least .999 with radii r on proportions and $2r$ on signed means including the stipulated systematic allowances. Bound $u_i$ below by $\max(0,2(\widehat S_i-2r))$, and $v_i$ above by $\min(1,\widehat q_i+r)$ minus that lower bound. Check consistency before using these intervals. The resulting lower b gives an upper $P_+$. Reject if the reader's observed success minus r exceeds that ceiling. Use an independently fixed reader, no tuning on the validation set.
* In [simulated records](routecopy-trials.csv) the primary 100,000-per-arm case gives .7311 versus .8561, consistent. Reusing signs gives .9913 versus .8411, inconsistent. At 5,000 this control escapes rejection. [Power calculation](routecopy-power.csv) doubles the radii to allow both estimation error and interval width against the specified shared register. Already 50,000 per arm suffices for power at least .999 assuming the calibration bounds and independence **between records**. Zero in the power column denotes no guarantee. All other variants are diagnostics. No physical measurements were made.

**Decision.** Keep the common-reference geometry as a way to put a limit on an unseen record without modeling its dimension. It compresses a conventional state discrimination problem into one real optimization. The same quantum assumptions give the same predictions. A boundary comparison cannot establish the completeness of the boundary description. The shared-register failure makes the next question concrete. Can one stable reference replace the two uses?
