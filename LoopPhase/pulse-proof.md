# 29H · Two bounded averages and an optimal uniform penalty

[Instrument](pulse.md) · [Related work](pulse-protocol.md) · [Implementation](pulse.py)

A brighter preparation makes each higher level relatively more common. It changes its frequency by a known multiplier. Multiplying a report by this same factor inside an average lets us measure a cross term that would otherwise require a second instrument.

## 1. Common response

Write $P_\mu(n)=e^{-\mu}\mu^n/n!$. The calibrated states have form $\rho_\mu=\sum_nP_\mu(n)\sigma_n$, where $\sigma_n$ are fixed normalized states in orthogonal clock sectors. This is the result of uniformly randomizing the phase of an ideal displaced ground state, with fixed spectator in [29A](loop-proof.md). Arbitrary effects $F(dy)$ give a common conditional response $K_n(dy)=\operatorname{Tr}(\sigma_n F(dy))$. No nondestructive measurement, diagonal effects or lack of degeneracy is required. A classical conditional response would work too. In the target ensemble with mean C, define the error by asking what a clock-level measurement followed by the apparatus would give. This joint law is appropriate for the randomized state. It does not assign pre-existing levels to individual coherent waves.

Take $H>L>0$. In the first calculation $a=L/H$ and $C=L^2/H$. Let $Y\ge0$ be the reading divided by the independently calibrated energy step. Use $a^Y=0$ for a missing or explicitly invalid report, treated as $Y=+\infty$. Since $P_H(n)a^n=e^{L-H}P_L(n)$ and $P_H(n)a^{2n}=e^{C-H}P_C(n)$,

$$
\begin{aligned}
S &= e^{H-C}\mathbb E_H[a^{2Y}]-2e^{L-C}\mathbb E_L[a^Y]+1\\
&= e^{H-C}\mathbb E_H[(a^Y-a^n)^2]
= \mathbb E_C[(1-a^{Y-n})^2].
\end{aligned}
$$

The first line has two observable bounded averages. This is a [least-squares likelihood-ratio expansion](pulse-protocol.md). For any $t>0$,

$$
\Pr_C(|Y-n|\ge t)\le S/(1-a^t)^2 .
$$

The absolute difference in the transformed variable is smallest at positive t among these errors. Mixing correct reports and a positive t shift attains equality. In particular $S=0$ implies the correct response at each n because each has positive weight. For a degenerate sector this concerns its prepared support only. A physical blank encoded as zero without a flag is tested as zero and cannot be distinguished from a genuine zero on vacuum. Keep a dedicated blank channel where possible.

## 2. Integral labels and the best coefficient for a single bounded score

Now let $H>L>C>0$ be arbitrary. Select H with probability $\pi$, L otherwise. Let $A_y,B_y$ be scores in $[0,1]$ at the two settings. Write $s$ for the resulting mean and $s_0$ for the mean on perfect integer reports. We want the largest $\gamma$ such that

$$
s-s_0\ \ge\ \gamma\Pr_C(Y\ne n)
$$

for every stable response with integer or explicitly invalid outputs. We optimize both functions and the preparation probability. This does not optimize all statistical tests, nonlinear processing of histograms or hardware.

Define

$$
U=e^{H-C}\frac{L+C}{H-L}\frac{1}{1-C/H},\qquad
V=e^{L-C}\frac{H+C}{H-L}\frac{1}{1-C/L}.
$$

**Result.** The largest coefficient is $\gamma=1/(U+V)$. Use $\pi=U\gamma$, $A_y=(C/H)^y$, $B_y=1-(C/L)^y$ and both scores one on invalid reports.

**Necessity.** Let a device err only at one level, and always in a particular direction at that level. Each such pure error must meet the desired inequality. At the edge $j,j+1$ put $u_j=\pi(A_j-A_{j+1})$, $v_j=(1-\pi)(B_{j+1}-B_j)$. Write $h_j=P_H(j),l_j=P_L(j),t_j=P_C(j)$. The two neighboring errors require

$$
-h_j u_j+l_jv_j\ge\gamma t_j,\qquad
Hh_j u_j-Ll_jv_j\ge\gamma C t_j.
$$

The latter uses the reverse error and multiplication by $j+1$. Combining with positive multipliers gives

$$
u_j\ge\gamma\frac{L+C}{H-L}\frac{t_j}{h_j},
\qquad v_j\ge\gamma\frac{H+C}{H-L}\frac{t_j}{l_j}.
$$

Summing the geometric series over all edges bounds the sums by $\pi$ and $1-\pi$. This proves the upper limit. If $L\le C$ the second sum diverges for positive $\gamma$. There is no positive uniform linear coefficient on unbounded labels in this class with that brightness choice. Equal brightness allows undetectable redraws. For a finite optimization imposing just the per-label inequalities through label k, truncate the geometric sums to j from zero through $k-1$. This is the finite program used below, without renormalizing input populations.

**Sufficiency.** The displayed scores meet both edge constraints with equality. In going from report j to $j+1$ the conditional contribution for a source level n is $-h_n u_j+l_n v_j$. This is positive for $n\le j$ because it is positive at j and $h_n/l_n$ increases strictly. It is negative for $n\ge j+1$ by the other edge condition and the same monotonicity. Moving away from n therefore costs at least the first edge penalty in either direction. The blank score dominates each finite score. Averaging proves the result. For a finite list, accumulating the equality increments from the endpoints gives bounded scores by the same argument.

At $H=2.25,L=1.50,C=1$, $U=6e^{1.25}$ and $V=13e^{.50}$. The baseline is $\pi e^{C-H}+(1-\pi)(1-e^{C-L})$. The contribution of an error $k=y-n$, divided by $\gamma$ times its target probability, is

$$
6[(4/9)^k-1]+13[1-(2/3)^k].
$$

Both $k=\pm1$ cost one. A mistake $3\to0$ costs 31.46875. Give it total target mass $.10/31.46875$ by sometimes replacing three. This produces exactly the same mean as a meter raising every answer by one with probability .10. Thus the single score cannot universally separate at most 1% wrong from at least 10% wrong. For the simpler perfect-versus-10% decision the score gap is $.1\gamma=.00235986$. At .005 absolute bias both predictions overlap. At .0002, the worst binary alarm rates are .340807165 and .342767023. The [exact binomial design](pulse-cost.csv) uses the unrounded rates. A large count challenges the ideal response or the preparation and isolation assumptions. A small count is evidence against the declared large error class at the stated sensitivity.

## 3. Fixed phase and the finite grid

For m evenly spaced phases including zero, a coherent-state coefficient on $|j\rangle$ is $e^{-\mu/2}\mu^{j/2}e^{ij\phi}/\sqrt{j!}$. Choose a normalized vector v proportional on levels $0,m,2m$ to

$$
\left((HL)^{m/2},-\sqrt{m!}(H^{m/2}+L^{m/2}),\sqrt{(2m)!}\right)
$$

and zero elsewhere. Its overlap with a calibration pulse is proportional to $(\mu^{m/2}-H^{m/2})(\mu^{m/2}-L^{m/2})$ because $e^{im\phi}=1$. The unitary $I-2vv^\dagger$ leaves all the calibrated waves intact. Measure the number after this reflection. On a dephased target the error is $\sum_j P_C(j)4|v_j|^2(1-|v_j|^2)$. At one phase it is .741158. This example defeats even full calibration histograms at those discrete settings. Each m uses a different device.

Let $b=\Pr_{\mu}(n\ge m)$. Compress the discrete-grid state to levels $0,\dots,m-1$ and renormalize. This state is the same as for full randomization after compression because every nonzero phase difference in the compressed block averages to zero. The grid state has trace distance at most $\sqrt b$ from its compression, by purifying and projecting the system component. The fully dephased state has distance b from it. Thus any bounded unit-range score changes by at most $\sqrt b+b$. At 16 phases and mean 2.25 this costs at most .00005003, part of the total .0002 budget. The bound uses ideal equally weighted phases. Separately, Poisson means differing by $\delta$ give total variation at most $1-e^{-|\delta|}$ by adding an independent Poisson variable. Budget absolute mean error, phase imbalance, uncontrolled conditional modes, choice probabilities, trigger timing, reset and rounding against the remaining allowance. Intensity must be calibrated independently of the device under test. The nominal sample cost excludes that prior calibration.

## 4. Checks and limits

[Linear programs](pulse-lp.csv) let all bounded scores and the brightness probability vary against **all** individual errors through each finite cutoff. All 50 cases agreed within $10^{-9}$ including target means at and above L. The [matrix calculation](pulse-fock.csv) exponentiates the oscillator displacement, rotates, averages and applies identity, mixing and random complex measurements. At five levels the largest error in the level probabilities is .1135. At 32 and 48 levels with 64 phases it is below $10^{-14}$. At 48 levels and four phases, mixing levels zero and four changes the score by .01013 despite the excellent level probabilities. The [reflection check](pulse-coherence.csv) tests the above counterexample. Tiny nonzero tail entries are illustrative at floating point precision. The proof supplies their actual status.

[Direct conditional sums](pulse-data.csv) compare the analog score with the squared error including blanks. Tiny negatives near zero are roundoff. [Independent random launches](pulse-trials.csv) simulate each setting and the separate coin that turns each score into a bit. The leaked-setting control redraws from the correct distribution of each preparation. Its apparent zero error bound fails because its conditional kernel changes. A stable device that simply ignores all inputs and draws a mean-one label is caught.

**Remaining physical premise.** This procedure checks a report on a prepared sector. It assumes the Poisson ensemble and the role of the labels. It cannot establish who supplied the energy or how much reached a reservoir.
