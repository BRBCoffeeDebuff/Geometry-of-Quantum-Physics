# An occupancy test with arbitrary local binary responses

[Reader](blindtriple.md) · [Checks](blindtriple-check.md) · [Literature and protocol](blindtriple-protocol.md)

### Assumptions and score

One incident optical mode, all unused inputs vacuum, arbitrary number distribution $p_n$, and an initially independent common apparatus. Uniformly choose an unordered triple of $m\ge4$ sites independently of all existing states. The chosen signals are the outputs of an equal passive split with independent uniform phase randomization. Nothing else accessible at a selected site reveals the setting, including route-specific phases, time, side modes or clock signals. No feedback or communication during readout. Keep every binary output. Score $N$ on the selected triple only. Write

$$
\lambda=\min\{3/4,(m-3)/(m-1)\},\qquad
S=(N-1)^2-\tfrac{\lambda}{3}(N-1).
$$

The score is nonnegative on the four records. We prove

$$
E S\ \ge\ (2\lambda/27)(1-p_1).
$$

Treat a single launch first. An initially independent purification may include private randomness, correlated detector states, dark noise and local auxiliary systems. Repetition requires fresh hidden choices and independence of the incident state and apparatus on each trial, possibly conditional on past data. Separate statistical assumptions are used in the checks.

### The geometry of the three local observations

The phase average removes occupation coherences, including those of different incident numbers. Given $n$, the three local numbers are multinomial with probabilities $(1/3,1/3,1/3)$ by expanding the $n$th power of the split creation operator. A local response for number $k$ is a binary effect on its own memory. Dilate all the effects to projectors $P_i(k)$ with common blanks. Different settings of a single site need never commute. Projectors at different sites commute. With a common unit vector $\chi$, define

$$
f_i(k)=P_i(k)\chi,\qquad
\|f_i(k)\|^2=\langle\chi,f_i(k)\rangle,\qquad
\|2f_i(k)-\chi\|=1 .
$$

For fixed occupations the squared count error has expectation $\|\sum_{i\text{ selected}} f_i(k_i)-\chi\|^2$, by expanding the square. This step keeps quantum correlations between the meters.

Use the orthonormal binomial polynomials $\phi_d$ at each site. On the $n$ independent trial slots take the sum of products of $d$ distinct centered, unit-variance indicators for that site, divided by $\sqrt{\binom nd}$. These symmetric functions depend only on the local count and span its $n+1$ values. Only identical subsets contribute to cross moments, and a pair of different sites has correlation $-1/2$ per slot. Thus

$$
E[\phi_d(K_i)\phi_e(K_j)]=\mathbf1_{d=e}(-1/2)^d\quad(i\ne j).
$$

This is the [standard symmetric-polynomial construction](blindtriple-protocol.md). Write $v_{id}=E[f_i(K_i)\phi_d(K_i)]$, $b_d=m^{-1}\sum_i v_{id}$, $V_d=m^{-1}\sum_i\|v_{id}-b_d\|^2$. Put $t=E N/3=\langle\chi,b_0\rangle$ on this sector. By Parseval $\sum_d(\|b_d\|^2+V_d)=t$. Averaging over triples gives

$$
E(N-1)^2=\|3b_0-\chi\|^2+3\frac{m-3}{m-1}V_0
+3\sum_{d=1}^n\left[(1+2r_d)\|b_d\|^2+
(1-2r_d/(m-1))V_d\right],\qquad r_d=(-1/2)^d .
$$

Indeed the mean inner product on distinct ordered sites at degree $d$ is $\|b_d\|^2-V_d/(m-1)$. All bracket coefficients, including the one on $V_0$, are at least $\lambda$ apart from the missing common linear term $\|b_1\|^2$. It disappears because the three shares add to $n$.

### A binary response cannot use the entire linear term

Set $Z=(K-n/3)/\sqrt{2n/9}$ for $K\sim\mathrm{Bin}(n,1/3)$. The unit sphere identity gives $\|v_{i1}\|\le E|Z|/2$. For $n\ge2$,

$$
E|Z|=2\sqrt{2n/9}\,\Pr\{\mathrm{Bin}(n-1,1/3)=\lfloor n/3\rfloor\}\le 8/9.
$$

The equality formula follows by summing the positive part of the centered binomial and doubling, also [Berend and Kontorovich, Eq. (1)](blindtriple-protocol.md). To check the uniform constant put $h_n=(E|Z|)^2$. For $n=3k+1$ and $3k+2$ respectively, $1-h_{n+3}/h_n$ equals

$$
\frac{45k^2+54k+17}{81(k+1)^2(2k+1)^2},\quad
\frac{45k^2+126k+89}{81(k+1)^2(2k+3)^2}.
$$

Both are positive. For $k\ge1$, $h_{3k+1}/h_{3k}=(3k+1)/(3k)$. Checking $n=2,4$ gives the stated maximum, attained at two. For vacuum use $b_1=0$. For one photon $E|Z|=2\sqrt2/3$ and the strict improvement disappears.

It follows for $n\ne1$ that $\|b_1\|^2\le16/81$. Retain the constant square, use Parseval on the rest, and use $\|b_0\|^2\ge t^2$ with coefficient $9-3\lambda>0$. This yields

$$
E S\ge (3t-1)^2+3\lambda(t-t^2-16/81)-\lambda(t-1/3)
=(9-3\lambda)(t-1/3)^2+2\lambda/27 .
$$

Average over $n$. No photon cutoff or common detector efficiency enters. The bound is sufficient, with no assertion of optimality.

### Controls and scope

With a fixed triple one enabled site yields a single report with probability $1-(2/3)^n$. A setting leak can select that site each time. With random pairs an odd number and a strict majority threshold give exactly one for every split. With a fixed-action classical pulse that presents the same local field at each selected site, the common responses have only the degree-zero term. Equivalently evaluate all fixed local probes at once and sample three output bits without replacement. The same calculation gives $E S\ge2\lambda/3$ even with shared quantum memory for product probes. The conclusion need not hold when information about the chosen route is carried beside the field.

Unknown local attenuation and thresholding after splitting fit the model. A source with another occupied internal mode may carry an extra photon invisible to the meters. A meter can count a uniquely marked photon and ignore all others. The test then certifies no total over those modes. The location of the input boundary is physical.
