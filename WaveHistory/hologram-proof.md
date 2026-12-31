# 27U · Observable boundary data and unobserved signal action

[Reader first](hologram.md) · [Prior work](hologram-protocol.md) · [Numerical and experimental comparison](hologram-test.md)

## Model and scale

Fix carrier angular frequency $\omega$, a common energy unit $E_*$, and $M=n^2$ spatial cells. In conventional quantum optics $E_*=\hbar\omega$. In classical optics this can simply be the energy used to calibrate the mean count response at unit efficiency. The signal has mean incident energy $FE_*$. A passive upstream tap withdraws mean energy $AE_*$ with $0\le A\le F$ and lets $(F-A)E_*$ continue. A separate reference contributes $BE_*$. All these quantities span four frames. The mean signal action debit is $AE_*/\omega$, for a narrowband signal with this carrier convention. It is not an assertion of a definite number on an individual launch.

Take independent coherent input modes with a stabilized relative phase, flat illumination and a unit spatial phase factor $e^{i\phi_j}$ in each cell. Let $\theta_k=k\pi/2$ for $k=0,1,2,3$. For the polarization vectors of one cell in one frame take
$$
s_j=\sqrt{A/(4M)}\,e^{i\phi_j}(1,0),\quad
r_k=\sqrt{B/(4M)}\,e^{i\theta_k}(v,\sqrt{1-v^2}).
$$
Here $0\le v\le1$ is a fixed real polarization overlap. A common phase in the overlap can be folded into $\phi$. This deterministic unresolved component matters. Random phase fluctuations can change the joint law even if the average intensity is unchanged.

A lossless mixer produces $\sqrt t\,s+\sqrt{1-t}\,r$ and $\sqrt{1-t}\,s-\sqrt t\,r$. Each camera sums intensities over polarization. With matched efficiency $\eta>0$ and independent uniform dark background $d$ over all cells, frames and ports, the counts are independent Poisson variables with means
$$
\begin{aligned}
\mu_{+,kj}&=\frac{\eta}{4M}\big[tA+(1-t)B+2\sqrt{t(1-t)}G\cos(\phi_j-\theta_k)\big]+\frac{d}{8M},\\
\mu_{-,kj}&=\frac{\eta}{4M}\big[(1-t)A+tB-2\sqrt{t(1-t)}G\cos(\phi_j-\theta_k)\big]+\frac{d}{8M},
\end{aligned}
$$
where $G=v\sqrt{AB}$. This $G$ is a fringe amplitude local to this note. It is unrelated to the score gap in the routing problem.

The quantum derivation transforms coherent amplitudes by the passive matrix, includes vacuum at unused inputs and sums independent polarization counts. The classical derivation takes squared electric fields and assumes a Poisson photodetection process. These are familiar [phase-stepping and two-port formulas](hologram-protocol.md#closest-results). The symmetry is immediate from those results. The mixer conserves the summed optical means $A+B$. Optical power lost after mixing is charged to unused modes or the camera. A dark count is a detector event, not incoming optical energy.

## What is identifiable

Let $S=A+B$. The sum of all means is $\eta S+d$. Form the complex hologram at a cell from the signed counts $D_{kj}=N_{+,kj}-N_{-,kj}$.
$$
\mathbb E\sum_k e^{i\theta_k}D_{kj}
=\frac{2\eta\sqrt{t(1-t)}}M G e^{i\phi_j}.
$$
The constant cancels. The factor of two follows from $\sum_k e^{i\theta_k}\cos(\phi_j-\theta_k)=2e^{i\phi_j}$. For $t=1/2$ these two summaries of the **law** determine all the means, and therefore the complete count law. The phases are identified relative to the reference when $G>0$. If $G=0$ the phase is invisible. The same conclusion applies to event times for independent Poisson processes with the same within-frame normalized temporal envelope, including the time dependence of any background in both configurations.

For given $S,G$, existence of $v$ is equivalent to $G^2\le A(S-A)$ and $A\in[0,\min(S,F)]$. Thus the **exact set of compatible mean signal debits in calibrated units** is
$$
\left[\frac{S-\sqrt{S^2-4G^2}}2,\ \frac{S+\sqrt{S^2-4G^2}}2\right]\cap[0,F].
$$
An empty interval or $2G>S$ is inconsistent. For an interior value use $v=G/\sqrt{A(S-A)}$ to construct the desired input. A zero product requires $G=0$ and permits any $v$. For fixed perfect overlap only the two endpoints of the original quadratic survive, subject to the tap bound. At $2G=S>0$ there is only one possibility. At $S=0$ both powers are zero. If $v$ is fixed positive but below one replace $G$ by $G/v$ in the equality. A calibrated $B$ gives $A=S-B$ directly.

Geometrically the two-by-two coherence matrix has diagonal $A,B$ and complex off-diagonal $G e^{i\phi_j}$ up to conjugation. Its normalized Stokes coordinates are $(2G\cos\phi_j,2G\sin\phi_j,A-B)/S$. Positivity puts these inside the unit ball. A balanced phase scan measures the first two. At $S=40,G=12$, the equatorial radius is 0.6 so the unknown third component ranges from $-0.8$ to $0.8$. This is the disk section in the figure. The per-cell complex interference and total fluence constrain the input shares despite leaving the direction along the power axis undetermined.

### An imbalance removes the missing component

Summing the signed counts over all frames and cells gives
$$
\mathbb E\sum_{kj}D_{kj}=\eta(2t-1)(A-B).
$$
Hence any known $t\ne1/2$ with matched port responses determines the difference in the ideal ensemble. At $t=0,1$ the phase information vanishes. Near balance the inversion amplifies errors by $1/|2t-1|$. The equality of complete balanced records also breaks if one measures the outgoing signal, supplies reference power independently or resolves otherwise hidden polarization changes. Polarization resolution alone does not distinguish the two perfectly matched endpoints.

### A flat reference can sometimes calibrate itself

For spatially varying object intensities $a_i$ and constant reference intensity $b$ expressed per region, the calibrated local sum and squared cross amplitude obey
$$
x_i=a_i+b,\qquad y_i=v^2a_i b=v^2 b(x_i-b).
$$
Two different $x_i$ with the same nonzero $v,b$ therefore give $b$ as the horizontal intercept of the line through $(x_i,y_i)$. The slope must be positive and at most $b$, and all $x_i\ge b$. Test additional regions for collinearity. The phase-only example has constant $x_i$ and cannot exploit this. Arbitrarily small intensity differences also make the slope sensitive to errors and overlap variation. The [control](hologram-flat.csv) assumes known exact moments. Squaring a noisy estimate of the amplitude without a variance correction would add bias.

## The retained-record statement

If two arrangements give the same complete camera law conditional on the same message, any common stochastic operation on that record gives the same subsequent law. Indeed for any later event $E$ the probability is $\int K(E\mid z)P(dz)$ with the same conditional kernel $K$. This includes retention, readback, reset work and a recorder with memory by induction, starting from the same initial memory law. Any hidden input to the recorder such as a signal monitor, an unmeasured phase, amplifier response to polarization or a tap setting supplied as metadata changes this hypothesis.

The equality is about statistical inference from a specified boundary. The two arrangements have different physical controls. There is no equality claim for the complete apparatus or the outgoing beam. On an individual quantum launch the original two coherent modes have no definite preassigned photon numbers in this description. Reading out arm photon numbers before mixing generally changes the experiment. An ambiguous **mean** already rules out extracting the mean signal bill from the camera record alone. It does not disprove the standard action increment for a photon or establish continuous microscopic withdrawals.
