# 72X · One pulse at several frequencies

[Index](README.md) · [Prior work and test design](manycolors-protocol.md) · [Program](manycolors.py) · [Data](manycolors-data.csv) · [Trials](manycolors-trials.csv) · [Orbit](manycolors-orbit.csv) · [Conversion](manycolors-conversion.csv) · [Replay](README.md#replay)

**One pulse can check several colors at once if the clock turns each color at a different speed.** Imagine two tuning forks. Push both at once, then wait. Their hands turn through different angles. A collection of such rotated pushes can distinguish the forks. If both turn at the same speed, every wait preserves the same combination. A different combination can be completely invisible.

There is a trap in comparing the average energy of the push with the average advance of the clock. Charge .6 extra for one fork and give a .6 discount on the other. With equal strengths these cancel exactly. In the first example both mean readings are 1.2071 in the chosen units. The fluctuations change. A score that includes them rises from .0255 to .3805.

![Left, the simulated bounded clock scores separate two cost assignments with identical mean work. Right, one cycle of observations loses sensitivity near equal frequencies.](manycolors.png)

The bars are ordinary quantum predictions. Dots show independent simulated estimates with two standard errors on either side. The right graph measures how hard it is to separate two directions using a fixed span of clock times. The exact theorem has no minimum spacing. An instrument does.

## First failed shortcut — exchange the colors

Suppose the energy is additive with coefficients $\epsilon_j$ per excitation. A complete closed number exchange changes occupations by an integer vector $l$. If it preserves clock and energy, then $l\cdot\omega=l\cdot\epsilon=0$. Stacking the rows as L forces one common action $\epsilon_j/\omega_j$ exactly when $\operatorname{rank}L=m-1$. With lower rank one can add a small independent null vector to a positive solution and keep all costs positive.

For frequencies $(1,2,3)$ the exchange $1+2\leftrightarrow3$ admits costs $(1,3,4)$ too. Adding $1+1\leftrightarrow2$ removes this freedom. Rank $m-1$ would give a rational null direction by elimination on integer rows, impossible if a frequency ratio is irrational. These are standard [resonance invariants](manycolors-protocol.md). A pump makes the energy budget larger. Ignoring it invalidates the reasoning.

## A comparison using one pulse and its adjoint

Take finitely many conventional bosonic modes with
$$
 K=\sum_j\omega_j N_j+K_0,\qquad \omega_j>0,\qquad U=D(z),
 \quad D(z)=\exp\sum_j(z_j b_j^\dagger-\bar z_j b_j).
$$
The clock K has angular frequency units. $K_0$ acts on a hidden tensor factor and the pulse acts trivially there. An independently measured physical energy H has faithful trace-class Gibbs state $\rho=e^{-\beta H}/Z$ stationary for K. Hence H and K strongly commute. Use [72W's measurements and existence assumptions](onepush.md). In particular use fresh preparations for mean forward work W, forward changes y of the **total** clock, and changes $y_R$ in the inverse experiment. Equilibrium is for H. The clock can be a separately programmed rotation.

For candidate action $a>0$ in energy times time units let $f(y)=\beta a y$. Then
$$
 G_f=\beta\langle W\rangle_F-\mathbb E_F f(y)+\mathbb E_R[\exp(f(-y_R))-1].
$$
The full test requires the exponential moment. Each nonzero matrix element in a joint eigenbasis contributes its forward probability times $\phi(\beta W-f(y))$, where $\phi(d)=d+e^{-d}-1$ vanishes only at zero. This follows by swapping the endpoints in the reverse probability and using the Gibbs ratio. Resolving y alone preserves these summed probabilities, including at degeneracies.

**Conditional result.** Group modes by frequency $\nu$ and write $z_\nu$ for the vector of amplitudes in that group. Select the normalized direction of each nonzero $z_\nu$ as one bright mode. Write $K_B=\sum_{\rm bright}\nu N_{\nu,B}$ and $K=K_B+K_D$, where D includes every orthogonal direction and hidden factor. With the tensor identities understood,
$$
 G_f=0\quad\Longleftrightarrow\quad H=a K_B+H_D,
 \qquad H_D\text{ acts only on D and strongly commutes with }K_D.
$$
All terms must still satisfy the preparation assumptions. No additivity of the original H is postulated. In particular, distinct positive frequencies with all $z_j\ne0$ suffice, even at exact integer resonances.

### Proof

The zero condition forces every spectral projection P of $H-aK$ to commute with U. Indeed a nonzero matrix element can only join equal eigenvalues of that difference. Faithfulness matters. P also commutes with the clock. It therefore commutes with all $D(z(t))$ where $z_\nu(t)=e^{i\nu t}z_\nu$.

Products of commuting-with-P displacements and their adjoints give sums and differences of the vectors up to scalar phases. This allows integer coefficients. Real coefficients require an argument. For fixed real r take n copies of the difference between the pushes at $t+r/n$ and t. P commutes with the displacement of
$$
 n\{z(t+r/n)-z(t)\}\longrightarrow r z'(t).
$$
Strong continuity now supplies every real multiple of each velocity. Their real span is exactly $\bigoplus_{\nu:z_\nu\ne0}\mathbb C z_\nu$. A real linear functional annihilating every velocity gives a vanishing finite sum of sines and cosines at distinct positive frequencies. Independence follows, for example, by differentiating the exponential form at zero and using the Vandermonde determinant at the distinct signed frequencies. Each coefficient vanishes. This also works on any open time interval.

Consequently P commutes with all displacements on the bright factors. The usual finite-mode irreducibility, applied one factor at a time as in [72W](onepush.md), makes it the identity there tensored with a projection on D. Spectral calculus gives $H-aK=I_B\otimes B_D$ with $B_D$ strongly commuting with $K_D$. Put $H_D=a K_D+B_D$. Conversely the pulse acts only on B and preserves $H_D$ and $K_D$, so all its transitions have the stated cost. This proves both directions.

**Boundary checks.** An unilluminated second mode can have any positive cost. At equal frequencies and equal phase and strength the pulse sees $(b_1+b_2)/\sqrt2$ alone. Giving $(b_1-b_2)/\sqrt2$ an extra .6 costs nothing in any comparison of changes. The table uses this rotated basis. Zero frequency would invalidate the velocity step. Replacing the exact comparison by an error bar cannot bound the worst discrepancy on an arbitrarily weakly driven mode.

## Finite check and failure criteria

Fix $\beta=a=1$ in test units. For the numerical controls alone set $H=\sum r_j N_j$ and $s_j=\omega_j$. With $\lambda_j=|z_j|^2=.5$, the [standard oscillator calculation](onefrequency.md) gives independent differences of Poisson counts $k_j$ with means of the two counts $\lambda_j(\bar n_j+1),\lambda_j\bar n_j$, $\bar n_j=1/(e^{r_j}-1)$. Both directions have that law here. Thus $y=s\cdot k,\ W=r\cdot k$. The exact full score is
$$
 \lambda\cdot(r-s)+\exp\!\left(\sum_j\lambda_j
 \{(\bar n_j+1)(e^{-s_j}-1)+\bar n_j(e^{s_j}-1)\}\right)-1.
$$
The proposed finite readout clips f to $[-4,4]$ on all trials. Its value need not vanish for the correct law. The [72W tail bound](onepush.md) still applies with the event $|f_{\rm full}|>4$. The two concrete models even differ in clock variance. For that narrower task a direct variance comparison could be simpler. Classical complex waves displaced by z also give mean intensity changes $\lambda_j$ for random zero-mean inputs. Their continuous intensities have no automatic projective clock law.

| Frequencies | Mean work in either model | Full scores, common / unequal | Clipped scores, common / unequal | Reject common above | Trials per arm for both risks below .001 |
|---|---:|---:|---:|---:|---:|
| $1,\sqrt2$ | 1.20711 | 0 / .46211 | .02547 / .38052 | .20300 | 719,148 |
| $1,2$ held out | 1.50000 | 0 / .34056 | .07332 / .29918 | .18625 | 1,980,985 |

The alternative uses $r=s+(.6,-.6)$. Use unrounded midpoints from the [trial table](manycolors-trials.csv). The independent calculation exponentiates each truncated antisymmetric pulse matrix and sums squared entries with thermal input weights. This checks the power and inverse sign conventions without generating the dynamics from the count law. At cutoff 64 the clipped discrepancies are below $10^{-12}$, within the $10^{-6}$ criterion. Smaller cutoffs and a separate sampling pilot are retained. The [orbit table](manycolors-orbit.csv) tests ranks of real and imaginary displacement differences at 257 times. With splitting $10^{-6}$ the singular value ratio is only $2.86\times10^{-7}$. At zero the real rank drops from four to two.

Use three independent arms with n trials each. Here the work variance assumes ideal two-time energy differences. Other calorimetry needs its own variance estimate. With combined absolute bias at most .005 and separation L, Chebyshev gives risk at most $V/[n(L/2-.005)^2]$, V the sum of the three variances. The registered 500,000 passes only for the primary common model. The other bounds are .00144, .00261 and .00396. The larger sizes in the table are per comparison. The second pair is a validation case. Double the listed sizes for a .001 family bound if either of two rejections is used. Simulations at seed 72024 pass the five-standard-error plus .0001 check. Negative sample estimates are possible.

Independently calibrate the controlled mode basis, amplitudes, clock resolution, temperature, pulse and inverse, loss and energy accounting including the actuator. Missing outcomes must enter the bias budget. The midpoint rejects only the specified model with those calibrations. Reproduce with `python3 -B LocalExchange/manycolors.py` in the [recorded environment](README.md#replay).

## Decision

The phase orbit removes a need for separate drives or rational frequency ratios in the exact consistency test. It supplies neither the numerical value of a nor a universal reason why the test must pass. Standard quantum mechanics with physical time already uses $H=\hbar K$ up to an energy reference. The additional comparison is meaningful when the clock is independent. The number of temperature and energy calibrations has not decreased. Tests of a weak pulse and a noise measurement may avoid the reverse exponential average at a different cost.
