# 60C · An optimal average can force equal spacing

[Index](README.md) · [Prior work and test design](alignment-protocol.md) · [Program](alignment.py) · [Data](alignment-data.csv) · [Controls](alignment-tests.csv) · [Replay](README.md#replay)

The receiver's average can sometimes tell us that its active energy levels are evenly spaced. We must compare it with the highest average allowed by **that very wave history** and know the maximum step independently. If the two averages agree exactly, each direction present in the wave carries exactly its step number times the cap. This is an implication of optimality. We still have to explain why a receiver would be optimal.

Here is the catch. At the green line, a perfectly optimal receiver can deliver two units eight times in nine and zero the remaining time. Two unused directions can have the wrong energies.

![At time pi the means agree although the wave has two occupied indices](alignment.png)

## Equality and an error bound

Use [60B](reach.md), with no clipping through $(d-1)\Delta$. For one stop write $\psi=\sum a_j e_j$, $p_j=|a_j|^2$, $F(x)=F_{\lfloor x/\Delta\rfloor}$ and $R_x=(E_x-F(x))\psi$. Define the mean shortfall

$$
\delta=\Delta\sum j p_j-\langle Q\rangle
=\int_0^\infty \|R_x\|^2\,dx .
$$

Indeed $E_x-F(x)$ is a projection by inclusion, and integrating the tail difference gives the two means. The quantity has energy units. It is also the minimum mean absolute difference between classical samples of these two **marginal** laws. Every coupling costs at least the mean difference and matched quantiles attain it by the tail ordering. This comparison creates no joint quantum outcomes.

**Exact statement.** If $\delta=0$, the right-continuous step functions $E_x\psi$ and $F(x)\psi$ agree everywhere for $x\ge0$. Subtract their left limits (use zero below zero). The jump at $j\Delta$ gives

$$
\mathbf 1_{\{j\Delta\}}(Q)\psi=a_j e_j .
$$

Thus every $j$ with $p_j>0$ obeys $Qe_j=j\Delta e_j$. Conversely these identities on the occupied directions imply equality. The argument holds in the full space even if $Q$ sends other orbit vectors outside it. A generic time has every $p_j>0$ because the first nonzero Taylor term of each amplitude is of order $j$ with nonzero coefficient by construction. The exceptional times form a discrete set for a finite orbit. Equality on an open interval therefore aligns the entire orbit.

Even at an isolated stop, if $p_{d-1}>0$, all directions align. Given alignment of $e_k$ and all higher directions, $He_k$ has no energy below $(k-1)\Delta$ by the step limit. Subtract the terms along $e_k$ and $e_{k+1}$ in the three-term recurrence. The remainder is a nonzero multiple of $e_{k-1}$ for $k>0$. Its upper support bound from 60B is $(k-1)\Delta$, proving equality by descending induction. For a binding budget, several indices can share a last jump, so the individual conclusion need not hold.

**Stability.** For any $0<\eta\le\Delta$,

$$
\sum_j p_j\,\|\mathbf 1_{Q\le j\Delta-\eta}e_j\|^2
\ \le\ \min(1,4\delta/\eta).
$$

For $(j-1)\Delta\le x<j\Delta$, $j\ge1$, the identity $R_x-E_x R_{x+\Delta}=a_j E_x e_j$ follows by subtracting the projections. Bound the squared norm by $2(\|R_x\|^2+\|R_{x+\Delta}\|^2)$ and integrate over each such interval. Their sum gives

$$
\sum_j p_j\langle e_j,\min(\Delta,(j\Delta-Q)_+)e_j\rangle\le 4\delta ,
$$

which implies the claim. We make no optimality claim about four. Small weights allow large individual errors. A simpler operational consequence of the matched quantiles is that the fraction of actual receipts farther than $\eta$ from **all** integer levels is at most $\delta/\eta$.

## Where a stronger conclusion fails

Set $\Delta=1$ and take the zero-diagonal four-site chain with positive links $(\sqrt2,1,\sqrt2)$. In its basis assign energies 0 and 2 to $e_0,e_2$. Give $(e_1+\sqrt2e_3)/\sqrt3$ energy 1 and $(\sqrt2e_1-e_3)/\sqrt3$ energy $1/2$. The only direction coupled to $e_2$ is the energy-one direction. Every edge is legal. The squared generator on the even sites is the matrix with diagonal 2, 3 and off-diagonal $\sqrt2$. Its eigenvalues are 1 and 4. At $\pi$ the odd amplitudes vanish and $p_2=2(\cos(2\pi)-\cos\pi)^2/9=8/9$. Thus $\delta=0$ despite $e_1$ having probability $2/3$ at energy $1/2$. The actual variance is $32/81$. Extending as in 60B realizes the example with a conserving source.

## Verification and a proposed test

[Controls](alignment-tests.csv) recover the basis from powers of the physical generator, integrate the projection residual exactly on its break points and compare two propagators at 65 and 129 times. Repeated energies, 1% step compression and a held-out complex contact (seed 771) all pass within $3\,10^{-15}$. The illegal step 1.55 breaks the identity by over 0.75. No statistical interpretation of grid points.

To test near alignment, independently bound $\delta\le0.01\Delta$ from return spectroscopy, mean calorimetry and calibration on separate trials. At $\eta=0.2\Delta$ the off-ladder fraction is at most 5%. Allow another 1% classification error by calibration on known levels including timing drift. On 2,000 independent held-out launches reject the calibrated model if the definite off-ladder fraction exceeds $0.06+\sqrt{\log(100)/4000}$, about 9.40%. Missing readings cannot add definite successes. Conditional one-sided risk is at most 1%. If the gap cannot be calibrated tightly enough, the test is inconclusive.

Standard quantum mechanics gives the same probabilities by diagonalizing $Q$. The geometric argument extracts the active spacings from one scalar equality without diagonalizing the physical apparatus. Classical arrays can check the weighted intensities. They still need a separate rule for one record.
