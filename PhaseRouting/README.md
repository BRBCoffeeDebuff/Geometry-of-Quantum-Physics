# Can the closest channel receive the whole transfer?

Research note 12 · 26 December 2026 · [Comparison](../COMPARISON.md) · [Code](check.py) · [Sweep data](sweeps.csv) · [Full dynamics](canonical.csv)

**One classical Hamiltonian can implement both steps in a slow limit.** We give each channel a frequency set by a geometric distance. A central mode sweeps across those frequencies. The same interaction that moves the wave into the lowest branch also exerts a torque on that channel's reservoir. With a unique closest channel and an arbitrarily slow sweep, the entire transfer goes there. No instruction compares the channels during the evolution.

There are two costs. The frequency law encodes the desired ordering, and the size of the transfer is the continuously prepared action $N$ of the intermediary. Shared phase alone fixes neither. At every finite sweep duration there is a positive fraction of inputs for which the nearest channel gets at most 75% of $N$.

![Increasing sweep duration sharpens the two-channel response around a tie. In three channels the mean fraction delivered to the nearest channel improves faster than the frequency of nearly complete transfers.](routing.png)

## 1. Originality check before the simulations

We looked for the **eventwise** rule $w=\arg\min_i X_i/p_i$ and an actual change of conjugate action in the selected channel. Here $p_i$ are normalized squared gains, and $X_i$ are the residual shares of one wave. A Born probability formula alone does not identify the selector. A detector label alone does not specify the amount transferred.

| Closest work | What it already supplies | What remains separate |
|---|---|---|
| [Oliynyk, Eq. 4.10 and Props. 4.2–3](https://arxiv.org/pdf/quant-ph/0504019#page=10), [Kadri, §§II and IV](https://arxiv.org/abs/2612.10051), [Sassoli de Bianchi](https://arxiv.org/abs/2612.07917) | The projective cells or equivalent competing times. Kadri also tries a concrete classical resonant triad. | The triad uses an absorption threshold and only approximates the rule in tuned regimes. Kadri explicitly describes difficulties with single photons and double clicks. |
| [Cramer and Mead, §12](https://www.mdpi.com/2073-8994/12/8/1373), [Khrennikov](https://arxiv.org/pdf/1212.0756#page=2) | Phase competition between absorbers, or first-passage detection of classical fields. | The accounts use atomic levels or a supplied detection threshold. Neither gives the joint ratio and torque law here. |
| [Hofmann, pp. 9 and 14](https://arxiv.org/pdf/1306.2993), [Vaknin, publisher abstract](https://doi.org/10.1016/j.aop.2026.170717) | Action phases, quantization and probability rules are already studied together. | Hofmann uses an action-to-phase conversion and complex conditional probabilities. Vaknin postulates a minimum reduced action. Neither identified the eventwise link sought here in the material we could verify. |
| [Farhi et al.](https://arxiv.org/abs/quant-ph/0001106), [Sinitsyn and Li, discussion of the Demkov–Osherov model](https://arxiv.org/pdf/1602.03136#page=3) | Following a lowest eigenmode can solve an encoded optimization problem. A swept level meeting parallel levels is a standard model. | Our finite sweep has tapered links and frequencies set by the wave's own conserved shares. We do not import an infinite-time crossing formula. |
| [Arwas and Cohen, §4](https://arxiv.org/pdf/1210.7051#page=5), [double adiabatic passage, Fig. 7](https://arxiv.org/pdf/2001.06352#page=7), [Wiebe and Babcock](https://arxiv.org/abs/1105.6268) | On a star, link current tracks population. A double passage can imprint a phase. Smooth endpoints improve the adiabatic error. | These are established ingredients of the calculation below. |

The search also covered geometric quantization, continuous measurement, classical pumps, hidden variables, threshold races and the distribution of spacings. We found no direct match for the full construction or for the particular finite-duration bound in §5. This is a targeted search and a candidate synthesis. Priority is unconfirmed. All tests below are synthetic.

## 2. A distance becomes a frequency

Take $m\ge2$ active channels. Let $g_i$ be complex gain amplitudes normalized so $p_i=|g_i|^2>0$ and $\sum p_i=1$. Let the normalized complex residual vector $z$ have shares $X_i=|z_i|^2$, $\sum X_i=1$. An adjustment $a$ cancels the residual at port $i$ if $z_i+g_i a=0$. Its squared length is $t_i=X_i/p_i$.

Consider the local pair $(g_i,z_i)$. The squared sine of the angle of this complex ray to the gain axis is

$$
d_i=1-\frac{|g_i|^2}{|g_i|^2+|z_i|^2}
=\frac{X_i}{X_i+p_i}=\frac{t_i}{1+t_i}.
$$

The relation to the angle uses the convention $\cos\theta=|\langle u,v\rangle|$ for unit representatives. The ordering of these bounded distances agrees exactly with the least-adjustment ordering of [note 03](../PhaseGeometry.pdf).

**What we put in.** Choose each branch frequency, in fixed units, to be $d_i$. One motivation is to require a phase-insensitive normalized Hermitian quadratic form on the local pair. Invariance under independent changes of the two phases kills the off-diagonal entry. Assigning zero and one to the gain and residual axes fixes the diagonal. Those are additional physical assumptions. A common phase rotation alone would allow even the off-diagonal entry. More generally any identical strictly increasing function of $t_i$ preserves the ordering. We have encoded a local score, without programming a comparison or a rule for how much to move.

With $z$ uniform on the complex unit sphere, the $X_i$ are uniform on the simplex. This follows by normalizing independent circular complex Gaussians, whose squared lengths are independent exponentials. Their ratios to $p_i$ have exponential rates $p_i$ before common normalization, so $\Pr(w=i)=p_i$. This is the known probability step. The shared quarter-turn does not require this ensemble.

## 3. One Hamiltonian for the decision and the transfer

The intermediary consists of $m$ complex rows $c_k$ of length $m+1$. Column 0 is central and columns $1,\dots,m$ are branches. Complex notation denotes pairs of real canonical coordinates, with $i\dot c_k=\partial H/\partial\bar c_k$. Set

$$
c_k(0)=\sqrt{N}\,z_k e_0,\qquad
n_k=c_k^\dagger c_k,\qquad N=\sum_k n_k,\qquad X_k=n_k/N .
$$

The same wave sets the residuals and the scale $N$. There is no second draw. Row phases are cyclic, so $n_k$ are exact constants of motion. Their distribution sets the branch frequencies throughout a run.

A source rotor has angle $x$ and action $I_0$. Detector rotors have angles $y_i$ and actions $I_i$. Use positive initial actions, $I_0>N$, and equal free frequencies $\omega$, with $\delta_i=y_i-x$. Let $D=\operatorname{diag}(1,e^{i\delta_1},\dots,e^{i\delta_m})$. The Hamiltonian is

$$
H=\omega\sum_{i=0}^m I_i+\sum_{k=1}^m c_k^\dagger h_{\rm leg}(t;X,\delta)c_k .
$$

The coupling is independent of the $I_i$, so the $\delta_i$ are constant. The control is prescribed in time. Put $s\in[0,1]$ on each leg and let $h$ be a real symmetric star matrix,

$$
h_{00}=-0.2+1.4s^2(3-2s),\qquad
h_{ii}=d_i,\qquad
h_{0i}=h_{i0}=\frac{0.40}{\sqrt m}\sin^2(\pi s).
$$

Other entries vanish. On the forward leg use $D h(s)D^\dagger$. On the reset leg use $-h(1-s)$. Each generator in the $s$ equation is multiplied by the dimensionless duration $T$. For zero coupling at the physical endpoints one may take $s=3u^2-2u^3$ with $u$ the fractional physical time of each leg and multiply the displayed matrices by $T\,ds/dt$ in physical time. All calculations integrate the equivalent $s$ equations.

**The detector receives a calculable amount.** Write $P_i=e_i e_i^\dagger$ and $Q_i=\sum_k |c_{ki}|^2$ for the wave action in column $i$. The derivative of the forward matrix with respect to $\delta_i$ is $i[P_i,h_{\rm leg}]$. Hamilton's equations give

$$
\dot I_i=-\partial_{\delta_i}H=\dot Q_i,\qquad
\dot I_0=-\sum_{i=1}^m\dot I_i .
$$

The dependence of $h$ on the row actions adds a real scalar to the generator of each row. It changes row phases and drops out of $\dot Q_i$. Section 4 keeps these terms for the reset calculation. No detector receives a thresholded or rounded amount.

Let $U(s)$ solve $iU'=T h(s)U$, $U(0)=I$, and write $U=U(1)$. All rows follow the same column evolution up to individual phases. The forward propagator in the column space is $DUD^\dagger$. On the reset leg the Hamiltonian is independent of every $\delta_i$, so no detector torque acts. Thus at **every** speed

$$
\boxed{\Delta I_i=N q_i,\qquad q_i=|U_{i0}|^2,\qquad
\Delta I_0=-N(1-q_0).}
$$

The source supplies the gain, and the intermediary retains its norm. The rotor energy changes are $\omega\Delta I_i$ at the uncoupled endpoints. Reversing the **entire** forward Hamiltonian instead would recover the original state and undo all deposits. The phase-independent reset is an active control. No irreversible record or autonomous detector has been derived.

## 4. What happens in the slow limit?

At the start, the unique lowest eigenvector is $e_0$. At the end it is $e_w$ for a unique smallest $d_w$. At every interior point, changing the signs of the leaves and subtracting the resulting matrix from a sufficiently large multiple of the identity gives a nonnegative irreducible matrix. Perron–Frobenius implies that the lowest eigenvalue of $h$ is simple. For each fixed input with a unique winner, compactness gives a positive minimum gap.

The [gapped adiabatic theorem](https://arxiv.org/abs/quant-ph/0603175) is a result about linear evolution and applies to these classical column amplitudes. It gives $Ue_0\to e_w$ up to a phase. No gap uniform in the initial shares is available. Ties have zero probability in the continuous ensemble. For fixed $N$ this gives the joint limit

$$
\boxed{\quad
(\Delta I_1,\ldots,\Delta I_m)\longrightarrow N e_w
\text{ almost surely},\qquad
\Pr(w=i)=p_i .
\quad}
$$

Here $e_w$ on the right is a detector coordinate, excluding column 0. The expectation of each transfer converges to $Np_i$ by bounded convergence. For a given preparation this is a choice among ports, with one amount. It gives no sequence of possible nonzero amounts in a single port beyond one such deposit per ideal sweep.

### Recovering the phase of the winning channel

The forward transfer is complete before the reset. After the reset the column vector, up to row phases, is $r=U^\dagger D Ue_0$. For $\delta_0=0$,

$$
e_0^\dagger r=\sum_{j=0}^m q_j e^{i\delta_j},\qquad
\|r-e^{i\delta_w}e_0\|\le 2\sqrt{1-q_w}.
$$

For independent uniform detector offsets the average fraction outside column 0 is $1-\sum_j q_j^2$. This measures column return only. It can also be zero when nothing moves.

The nonlinear dependence on $n_k$ matters for return of the **whole wave**. The additional scalar in row $k$ is the sum over rows of the quadratic form for $\partial_{n_k} h_{\rm leg}$ in their unnormalized states. In the phase-free basis define

$$
B_k=N\,\partial_{n_k}h
=\sum_j(\delta_{jk}-X_j)\,\partial_{X_j}h,\qquad
\|B_k\|\le 1/\min_i p_i ,
$$

where $\delta_{jk}$ is the Kronecker delta. At matching positions in the two sweeps the two scalar contributions have opposite signs. Their normalized vectors after removing $D$ on the forward leg are $U(s)e_0$ and $U(s)r$ on the two legs, up to phases. The absolute accumulated mismatch is bounded by $4T\sqrt{1-q_w}/\min_i p_i$.

Because $h'$ vanishes at both ends, the final amplitude outside the lowest mode is $O_X(T^{-2})$ by adiabatic boundary cancellation. Thus the row mismatch tends to zero as $O_X(T^{-1})$. The full return is $c_k^{\rm final}\to e^{i\delta_w} c_k(0)$ for every row. This is the link to [notes 10](../ActionTransfer/README.md) and [11](../PhaseLinearity/README.md). In the limit the phase winds once in the winning angle, with zero winding in every other angle. We obtained the action directly from the torque, without differentiating a limiting expression.

<details>
<summary>Endpoint estimate for this finite matrix</summary>

Write $\epsilon=1/T$. Take a smooth real normalized lowest eigenvector $g(s)$ with eigenvalue $\lambda(s)$, and let $R$ denote the inverse of $h-\lambda I$ on the orthogonal complement of $g$, extended by zero on $g$. Put $v=iRg'+a g$ with $a(0)=0$ and $a'=i(g')^T Rg'$. Then $g^T v'=0$. With $b=iRv'$, the vector

$$
\exp\left(-i\epsilon^{-1}\int_0^s\lambda(u)\,du\right)
\big(g+\epsilon v+\epsilon^2 b\big)
$$

has residual $O_X(\epsilon^3)$ in $i\epsilon\partial_s-h$. At both endpoints $g'=0$ since $h'=0$. The initial error is $O_X(\epsilon^2)$ and unitarity bounds the accumulated error by the integrated residual divided by $\epsilon$. At the final endpoint $v$ is parallel to $g$. This proves the claimed amplitude estimate without needing a gap between excited modes.

</details>

## 5. A finite-duration obstruction

At any fixed duration the actual transfers depend continuously on $X$. On a connected simplex, a continuous map into a discrete set must be constant. Even an almost-sure discrete response would be discrete everywhere by full support and continuity for a closed discrete target set. Thus a smooth fixed-duration device of this kind cannot give different exact one-port outputs on different positive-volume sets. This argument would change for a discontinuous readout, a singular flow or a nonuniform stopping time.

For this sweep we can put a lower bound on failures. Let $G$ be the gap between the smallest two scores $t_i=X_i/p_i$. Replace their two branch frequencies by their midpoint. In this auxiliary star the two ports have equal populations by symmetry, each at most $1/2$. The change of generator norm is at most $G/2$, since $t/(1+t)$ is 1-Lipschitz. Duhamel's formula bounds the difference of the final unit vectors by $TG/2$. The absolute difference in a projector probability is at most the distance of the unit vectors, by the pure-state trace-distance inequality. Therefore

$$
q_w\le \tfrac12+\tfrac12 T G .
$$

For $a\ge0$, the uniform-simplex law gives an exact gap probability

$$
\Pr(w=i,\ G>a)=p_i[1-a(1-p_i)]_+^{m-1}.
$$

To see this, subtract $a p_j$ from every share except $i$. The remaining simplex has total $1-a(1-p_i)$. Rescale it to unit total. Its usual winner-$i$ cell occupies fraction $p_i$, and the volume rescales with exponent $m-1$. A nonpositive remainder contributes zero. Summing with $a=1/(2T)$ gives

$$
\boxed{\Pr(q_w\le 3/4)\ \ge\
1-\sum_i p_i\left[1-\frac{1-p_i}{2T}\right]_+^{m-1}.}
$$

This bound is conservative. For two channels with weights 0.7 and 0.3 at $T=2048$, the lower bound is 0.0103% and the sampled fraction is 0.953%. At an exact tie the two equal links share equally whatever leaves the central mode. [Numerical tie checks](ties.csv) probe both sides of the boundary at every speed.

## 6. Test results

The reduced sweep solver evolves the central and all branch amplitudes without using the identity of the closest channel. We compute that identity afterward for scoring. The sample points are equal-volume cells represented by their midpoints or triangular centroids. Percentages below are numerical quadrature estimates, not photon counts or experimental frequencies.

| Inputs | Duration $T$ | Mean action received by each port, divided by $N$ | Mean fraction in closest port | Samples with ≥99% in closest port |
|---|---:|---|---:|---:|
| 70/30 | 32 | 0.62483, 0.36371 | 73.71% | 0.00% |
| 70/30 | 128 | 0.69513, 0.30487 | 94.79% | 65.52% |
| 70/30 | 512 | 0.69954, 0.30046 | 98.32% | 90.36% |
| 70/30 | 2,048 | 0.69995, 0.30005 | 99.44% | 96.78% |
| 60/30/10 | 32 | 0.52385, 0.32964, 0.13937 | 72.71% | 0.00% |
| 60/30/10 | 128 | 0.59462, 0.30290, 0.10247 | 92.64% | 52.36% |
| 60/30/10 | 512 | 0.59961, 0.30023, 0.10017 | 97.72% | 87.19% |
| 60/30/10 | 2,048 | 0.59998, 0.30003, 0.09999 | 99.27% | 95.73% |

The finite-speed means can sum to less than one. The difference is the fraction $q_0$ left in the central column at the turn. Using a 99% cutoff only summarizes the curves. There is no threshold in the dynamics.

### What could have disproved the interpretation?

- **Keep the phase symmetry and change the frequency law.** Replace $p_i$ by $p_i^2$ in the denominator of $d_i$. The limiting weights become $p_i^2/\sum_j p_j^2$. For 70/30 this predicts 84.48% for the first port. At $T=2048$ its simulated mean share was 84.47%. The shared phase cannot select the Born weights by itself.
- **Change the phase offsets.** Reversing all offsets leaves the deposits unchanged, as predicted by the diagonal change of basis. The phase-sensitive links couple the wave to the detector actions, while the frequencies determine which port is favored.
- **Restore the original links on the return leg.** The exact inverse cancels the deposits. Conservation alone does not tell us which control a detector supplies.
- **Double the initial wave amplitude.** The normalized routing stays fixed and all transfers quadruple. A fixed, universal nonzero quantum is incompatible with this rescaling symmetry.
- **Examine full return near a tie.** At $T=512$ and 70/30 weights, changing $X_1$ from 0.21 to 0.697 reduces the first deposit from $0.99999993N$ to $0.55592N$. For offsets 0.35 and 2.61 radians the squared overlap with the initial ray after reset falls from 0.99999977 to 0.13972.

### Reproduction and numerical limits

Run from the repository root. The reference run used Python 3.12, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

~~~sh
python3 -m pip install -r PhaseRouting/requirements.txt
python3 PhaseRouting/check.py
python3 PhaseRouting/plot.py
~~~

- [Sweep solver and checks](check.py) use a symmetric split between diagonal phases and a rotation of the center with the uniform superposition of leaves. A [fourth-order composition](https://doi.org/10.1016/0375-9601(90)90092-3) advances time at the middle of each substep. The largest population change on halving the step from 0.25 to 0.125 for 49 points per fine grid and duration was below $5.6\times10^{-6}$.
- [Sweeps](sweeps.csv) include 3,200 and 6,400 binary samples, and 4,096 and 16,384 three-channel samples. Changes of grid move the 99% rates by up to 0.31 percentage points. The alternative frequency law is labeled power 2 and is scored against the original minimum. The column leakage is the phase average from §4.
- [Full integrations](canonical.csv) independently solve all complex rows and the rotor torques with DOP853 in 36 cases. The largest discrepancy between integrated forward torque divided by $N$ and the corresponding column population was below $9\times10^{-13}$, and between the two population solvers below $3.2\times10^{-6}$. The inverse flag denotes a literal reversal. The phase sign multiplies the first two or three entries of $(0.35,2.61,-1.4)$. Full ray fidelity is the squared normalized overlap of all rows with their initial values.

## 7. Assessment

The advance over prescribing a winner and then issuing a pulse is that a single continuous evolution both favors a port and computes a conserved transfer. It uses the existing complex phase convention, a uniform initial ensemble, a chosen distance-to-frequency law, a common source and a controlled sweep. No future boundary is used. The model requires access to all channels and does not explain independent spacelike detector records.

The amount becomes all-or-nothing only in the slow limit at fixed $N$. The remaining explanatory gaps are the specific coupling law, the singular limit needed for exact separation, and a physical scale independent of the initial field amplitude. This construction is more elaborate than the standard probability calculation. Its purpose is to expose what a joint mechanism would have to accomplish.
