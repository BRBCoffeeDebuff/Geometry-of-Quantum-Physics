# 29T · An exact label, a least likely mode and a waiting law

[Reader's account](when.md) · [Prior work and design](when-protocol.md) · [Solver](when.py) · [Continuous construction](when_stage.py)

## 1. Exactly what can already be known?

Fix n orthogonal labels $j=0,\ldots,n-1$, uniformly distributed on named trials. The channel from launch to t, when no record is read, sends $\rho_{ij}$ to $K_{ij}(t)\rho_{ij}$. Here K is positive semidefinite with diagonal one. A conclusive report of j must have zero probability on all other labels. The apparatus can instead say undecided. A permanent report by time t must still be available in principle in a register separate from the returned wave. This is a compatibility condition on the channel, independent of anyone reading that register.

A dilation takes $|j\rangle$ to $|j\rangle|v_j\rangle$ since the named output remains pure. The marker overlaps give K up to transpose. The matrices below are real. Any conclusive measurement on the rest can be implemented by a further isometry. If $p_j$ is its probability of success on j, the error-free success vectors have disjoint labels and squared norms $p_j$. The remaining vectors have Gram matrix $K-\operatorname{diag}(p_j)$. Conversely positivity of that matrix suffices by factorization and isometric matching. The matching exists even at reduced rank, because equal Gram matrices preserve both linear relations and norms. No observer is promised actual access to the entire dilation.

For a circulant K, averaging a feasible diagonal over cyclic shifts gives a constant $\bar p$ at unchanged average success. Hence

$$
P_*(t)=\max \bar p=\lambda_{\min}(K(t)).
$$

The constant choice attains the same worst-label probability. This is the [known symmetric unambiguous discrimination result](when-protocol.md). It is also immediate from positive block structure of the instrument. The residual can be kept coherent, and any smaller success is possible by ignoring some conclusive answers. With the same unread map, [random phases](distance-proof.md) require no time report at all.

## 2. The dial

For $u_j=(1,e^{2\pi i j/n})/\sqrt2$ the squared overlap is $\cos^2(\pi(i-j)/n)$. Use the first-power rate of [29S](distance-proof.md), with $\lambda>0$ in inverse seconds and $s=\lambda t$ dimensionless. Then

$$
K_{ij}(t)=e^{-s r_{i-j}},\qquad r_j=\sin^2(\pi j/n).
$$

The circulant eigenvalues are $n p_l(s)$, where

$$
p_l(s)=\frac1n\sum_{j=0}^{n-1} e^{-s r_j} e^{2\pi i l j/n}.
$$

Differentiation shows $p'_l=(p_{l-1}+p_{l+1}-2p_l)/4$ starting from unit mass at zero. This continuous-time walk has rate $1/4$ in each direction in s units, counting both directions even at $n=2$. By reflection $p_l=p_{-l}$. Set $h=\lfloor n/2\rfloor$. For $1\le l\le h$ the differences $d_l=p_{l-1}-p_l$ satisfy the same diffusion equation with boundary values $d_0=-d_1$ and $d_{h+1}=-d_h$ for even n or zero for odd n. The reduced generator has nonnegative off-diagonals, so its exponential preserves nonnegativity, by adding a scalar identity before expanding the exponential. All differences start nonnegative. Thus

$$
\boxed{P_*(t)=n\,p_h(\lambda t).}
$$

At zero time there is no conclusive report. At any finite positive time the walk has positive probability at every site. It tends toward uniformity. With odd n there are two equally dim outputs. This is a calculation in the Fourier indices of the arrivals. The walk is not a postulated path in optical space.

## 3. A protocol that can be checked repeatedly

Prescribe any increasing sequence of inspection times with no finite accumulation point. Between successive inspections supply fresh probes with Gram matrix $K(t-s)$ over a physical interval $[s,t]$. This is a choice of dilation, possible because $K(s)\circ K(t-s)=K(t)$ entrywise. The observer works with the probes and a retained quantum memory. On the unresolved branch at s let the **subnormalized** memory vectors have Gram matrix $K(s)-P_*(s)I$. Initially every memory vector is the same.

Appending the next probe multiplies this residual matrix entrywise by $K(t-s)$, giving $K(t)-P_*(s)I$. Consequently $P_*(t)\ge P_*(s)$. Extract an orthogonal success register with additional squared norm $P_*(t)-P_*(s)$ on each input. The new failure vectors have Gram $K(t)-P_*(t)I$, precisely the invariant needed for the next inspection. The isometry from §1 supplies this operation with no prior knowledge of the true time. Success branches are absorbing and keep the label. Their accumulated contribution to the unread wave is $P_*(t)I$ as a Schur multiplier. The total is therefore K at every inspection. This argument applies also to divisible circulant dephasing families with fresh probe increments. Separate memory controls may be required at each inspection.

There are at most $n-1$ independent unresolved vectors after each optimum, plus the fresh probe and flags. The construction uses coherent memory. As a contrasting procedure, discard each failed probe and retain no partial information. On intervals of length $\Delta$ repeated m times the cumulative success is $1-(1-P_*(\Delta))^m$. At small s, reaching site h requires h steps, so $P_*=O(s^h)$. At a fixed deadline, ever more frequent independent resets drive success to zero for $h>1$. For $n=2,3$ there is a single exponential wait and this particular reset penalty vanishes.

## 4. Continuous attainment with a different access rule

This part allows a controller to keep acting on the time modes themselves. It gives an ideal instrument from launch at **every** time, without a limit of ever more frequent observations. It does not imply that a given immutable bath admits such monitoring.

The variable with distribution function $n p_h(s)$ has the law of

$$
S=\sum_{j=1}^{h} E_j,\qquad E_j\ \text{independent exponentials of rates}\ r_j .
$$

A short proof uses the Laplace transform. The CDF is a sum of a constant and exponentials with distinct rates $r_1,\ldots,r_h$. Its derivative has transform with denominator $\prod_{j=1}^h(z+r_j)$. The CDF vanishes to order h at zero because the walk needs at least h steps. Thus the transform of its derivative is $O(z^{-h})$ at large positive z. The numerator is constant. At zero argument the transform is one, so it equals $\prod_j r_j/(z+r_j)$, giving the claimed law. Equivalently, the missing fraction is the separation from stationarity of the walk folded onto distance from zero. [Fill's Theorem 5.3](when-protocol.md) supplies the corresponding classical construction.

**Actual marker states for the stages.** Set $\nu_k=r_{h-k}$ for $0\le k<h$, in decreasing order. For $0\le k\le h$ define

$$
b_k(d)=\prod_{a=0}^{k-1}(1-r_d/\nu_a),\qquad
G^{(k)}_{ij}=b_k(i-j).
$$

These are positive semidefinite with diagonal one. Here is why the possible negative factors in the product are safe. On the full cycle let L be the walk generator in §2. Its polynomial $\prod_{a<k}(I+L/\nu_a)$ has eigenvalues $b_k(d)$. Its row at the origin has reflection symmetry. Fold that row onto distances $0,\ldots,h$, adding the probabilities for each reflected pair. Polynomial evolution commutes with folding because the total transition rates from each of two reflected positions into any distance class are equal. The folded chain is an irreducible birth and death chain. The cosine eigenvectors on the folded chain give exactly the distinct rates $0,r_1,\ldots,r_h$. Thus the folded row is nonnegative by [Fill's Eq. (5.1) and Lemma 5.2](https://arxiv.org/abs/0707.4042), using the decreasing order of the rates. Reflection then proves nonnegativity of the whole row on the cycle. Its sum is one. Call this row $w^{(k)}$. Its Fourier transform is $b_k$. In particular the vectors

$$
|m_i^{(k)}\rangle=\sum_{l=0}^{n-1}\sqrt{w_l^{(k)}}\, e^{2\pi i l i/n}|l\rangle
$$

have the required Gram matrix. In fewer than h polynomial steps $w_h^{(k)}=0$ by locality, so there is no error-free label of positive uniform coverage before the last stage. At $k=h$ the row is uniform and the marks are orthogonal.

Start at zero and advance from k to $k+1$ at rate $\lambda\nu_k$, independently of the input. On each advance apply a unitary controlled by time i mapping $m_i^{(k)}$ to $m_i^{(k+1)}$. This is possible since the control labels are orthogonal and each single normalized vector can be moved by a unitary. A unitary acting only on nonorthogonal old marks would in general fail. At the final stage read the orthogonal marks. For stage probabilities $a_k(s)$ the mean factor is $\sum_k a_k b_k(d)$. Its derivative is

$$
\sum_{k<h} a_k \nu_k (b_{k+1}-b_k)
=-r_d\sum_{k=0}^h a_k b_k ,
$$

since $r_d b_h(d)=0$. It starts at one, proving the exact launch channel for every duration. The completion time has the stated sum law. Final readout leaves the already orthogonal-marker channel unchanged.

The instrument uses h stochastic jumps, an n-dimensional register, a classical stage, supplied exponential clocks and ideal instantaneous controlled gates. The rates are bounded by $\lambda$, but gate bandwidth has not been bounded. An engineered exponential schedule and the ordinary projective probability rule are physical inputs. This construction specifies neither energy cost nor a derivation of a unique outcome. It may differ from a fresh-probe process after interventions, as in [26P](../Fields/deadline.md).

## 5. Time and scale

For any protocol with a persistent perfect report, its CDF is bounded above by $P_*(t)$ at every time, hence its mean delay is bounded below by $\mathbb E S/\lambda$, counting nontermination as infinite. The staged instrument attains this, and the scheduled protocol on a regular grid rounds this time law up by less than one grid interval. There is no certain finite deadline. By log differentiation twice of the sine product for $\sin(nx)$, $\sum_{j=0}^{n-1}\csc^2(x+\pi j/n)=n^2\csc^2(nx)$. Subtract the $j=0$ term and take $x\to0$ to obtain $\sum_{j=1}^{n-1}1/r_j=(n^2-1)/3$. Pairing reflected indices gives

$$
\lambda\mathbb E T_{\min}=\sum_{j=1}^{h}\frac1{r_j}
=\begin{cases}(n^2+2)/6& n\ \mathrm{even},\\ (n^2-1)/6& n\ \mathrm{odd}.\end{cases}
$$

Here $T_{\min}$ is a reporting delay under the ideal access assumptions. It is unrelated to the rotor sweep time. At a fixed adjacent decay rate $\gamma=\lambda r_1$ the mean tends to $\pi^2/(6\gamma)$. Increasing n at fixed $\gamma$ increases the required $\lambda$. A zero physical rate gives no information and no finite mean for conclusive reading.

## 6. A wave-only test robust to wrong reports and missing modes

This bound does **not** assume a cyclic channel, preserved populations or a known marker. Use a fixed instrument whose early classical report is $a\in\{0,\ldots,n-1,?\}$, retained separately from any subsequent processing of the signal. Include any unobserved modes and apparatus noise. Write g for the probability of a correct named report, e for a wrong report, both unconditional on uniform named inputs. There is no conditioning on an answer being given.

On separate probes launch $\sum_j z_j|j\rangle/\sqrt n$ with independent uniform quarter-turn phases. Compensate them in the analyzer and monitor the Fourier vector $(f_j z_j)_j/\sqrt n$ for $f_j=e^{2\pi i h j/n}$. Give a uniformly random output to a lost or invalid signal. The completed probability p obeys the following inequality. It is sharp in the regime tested.

$$
\boxed{np\ \ge\left(\sqrt{g}-\sqrt{(n-1)e}\right)_+^2.}
$$

To see it, absorb all later operations before the analyzer into a dilation. For fixed report a, let $v^{(a)}_{rj}$ be its vector in the remaining environment for output r, input j, including a lost output. For valid r the monitored amplitude is $n^{-1}\sum_{rj}\overline f_r\overline z_r z_j v^{(a)}_{rj}$. The phase average keeps the squared norm of the sum of its diagonal contributions and the separate squared norms of the off-diagonal contributions. The fourth roots distinguish ordered pairs, unlike binary signs. Uniform completion adds the squared norms from lost outputs with the same factor $1/n^2$. Consequently $n^2p$ is the total squared norm in a direct sum over reports, with one common vector space per report for diagonal contributions and private coordinates for all the others.

Drop the inconclusive report. For each remaining report a split this vector into the column $j=a$ and all other columns. The squared norms of the correct columns sum to $ng$, by the named-input calibration. Those of the remaining columns **before adding them** sum to $ne$. At each a there are $n-1$ wrong columns, so after summation their total squared norm is at most $(n-1)ne$ by Cauchy–Schwarz. The reverse triangle inequality proves the claim. No information identifying the phases may reach the recorder outside the probe.

For sharpness when $g\ge(n-1)e$, use diagonal Kraus operators for each report a, with entries $f_j\sqrt g$ at $j=a$ and $-f_j\sqrt{e/(n-1)}$ elsewhere. Add $\sqrt{1-g-e}\,I$ for the inconclusive outcome. Completeness follows column by column. The last operator never feeds the monitored mode because $\sum f_j=0$. When $g<(n-1)e$ and $n\ge3$, choose phases of equal-length wrong terms so their resultant just cancels the correct one. The possible lengths range continuously from zero to the sum by rotating from a regular polygon to alignment. **For $n=2$ in this latter regime** exchange the report names to obtain the sharp stronger bound $2p\ge(\sqrt e-\sqrt g)^2$ instead. The inequality displayed above holds for all n. The [direct checks](when-channels.csv) include arbitrary rerouting, wrong answers and a lost mode. At most $4^{n-1}$ settings per channel are enumerated by fixing one global phase. These are checks of an average, not experimental trial counts.

For the actual Schur channel, p is $p_h$ at every phase setting. At $n=8,s=4$ it is .01373073138. The hypothesized $g\ge.4,e\le.001$ gives $p\ge.03764624344$. The [one-sided binomial cut](when-cost.csv) uses the lower null after subtracting .001 and the upper design probability after adding .001. Settings must be independent across launches and the completed rates must obey this bias model. Extra side information about the settings makes repreparation possible. Misses or low contrast can make the test inconclusive. If g and e themselves are estimated in a second experiment, their uncertainty is additional. Here they define a single joint hypothesis.

## 7. Numerical audit

* [One-time checks](when-data.csv) compare Hermitian eigenvalues, exponentiation of a cycle generator and a separate absorbing chain. [Waiting-time simulation](when-sampling.csv) uses independent exponential draws, 100,000 trials at each n. At eight times the simulated mean is 11.006 with standard error .023 versus 11 exactly. Extremely small eigenvalues cannot be resolved by ordinary floating point. All agreement tolerances here are absolute.
* [Repeated probes](when-sequential.csv) use singular-value alignment between actual input vectors and the success plus failure target. Isometries on the populated subspaces can be completed with unused output dimensions. Across 70 steps the largest amplitude residual was below $3\times10^{-15}$. [Reset refinement](when-reset.csv) separates memory loss from finite inspection intervals.
* [Staged construction](when-stages.csv) exposed a failure. Multiplying stochastic spectral factors in double precision accumulated absolute error $6.48\times10^{-5}$ at 64 slots. Later factors amplify early rounding even though the exact products are stochastic. Preserve the failed column. The implementation computes the cycle recurrence with 44 and 68 decimal digits, then forms the complex marks and checks their Gram matrices against the closed product. The [channel comparison](when-stagecheck.csv) over 48 cases differs by less than $1.5\times10^{-14}$. Precision agreement is a diagnostic. Nonnegativity follows analytically from the folded chain.
* [Synthetic bins](when-trials.csv) use 20,000 batches for each descriptive control. The preregistered device comparison remains the only test with a rejection rule. No laboratory data have been collected.
