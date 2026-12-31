# 62Q · What a dark port tells us about the other arms

[Index](README.md) · [Prior work and test design](unlit-protocol.md) · [Program](unlit.py) · [Data](unlit-data.csv) · [Short-time check](unlit-steps.csv) · [Replay](README.md#replay)

A trine analyzer has three directions. For each exit, prepare a state perpendicular to that direction. The corresponding exit ought to stay dark. If a returning wave has been changed by the other exits, the supposedly dark one can light up.

Here is the converse within a specified junction model. **If all three perpendicular tests stay dark at all times, the three arms have identical energy distributions at their contacts.** Interior machinery that the contacts cannot reach is invisible. With four directions from two bases the same inference fails, even when all the dark tests succeed.

![Changing the second cost lights the first output. A four-ray device has different responses despite perfect darkness](unlit.png)

## Exact statement

Use finite-dimensional source space $S$, zero source Hamiltonian and a finite collection of separate self-adjoint arms $B_i$. Each source-to-arm coupling has form $|e_i\rangle k_i$, with $e_i$ a unit contact vector in arm $i$ and $k_i=\sqrt{w_i}\langle u_i|$ a nonzero row. Use the adjoint on return and set the common coupling and $\hbar$ to one. Assume
$$
E_i=k_i^\dagger k_i=w_i P_i,\qquad
P_i=|u_i\rangle\langle u_i|,\quad\|u_i\|=1,\qquad \sum_i E_i=I .
$$
An arm reading counts its entire population, as in the reachable sector of [62P](junction.md). The overlap graph joins rays with nonzero inner product. Suppose it is connected and the $E_i$ are linearly independent as Hermitian matrices. Then the following are equivalent.

1. For every $i$, every prepared vector in $\ker k_i$ has zero population in arm $i$ at every $t\ge0$.
2. The energy measures $\langle e_i,1_{\cdot}(B_i)e_i\rangle$ all coincide.

In either case every input $\psi$ has arm probabilities $(1-|a(t)|^2)\langle\psi,E_i\psi\rangle$ for a single scalar return amplitude $a$. The trine meets the hypotheses. Its pairwise squared overlaps are $1/4$, so the Gram matrix of the projections is positive definite. A group of two orthogonal directions is disconnected.

## Proof

Let $A(t)$ be the return operator on $S$ and $Y_i(t)$ the outgoing block from $S$ to arm $i$. Zero population means $Y_i(t)\psi=0$ for all times in that test. Its driven equation forces $k_iA(t)\psi=0$ since the arm component and its derivative are both zero. Differentiation is valid for a source vector in the domain of this bounded coupling perturbation. Thus $P_i A=P_i A P_i$ at each time. It follows that
$$
A=\sum_i w_i P_i A P_i .
$$
This is the familiar [finite fixed point argument](unlit-protocol.md). To see it directly, expand the squares and use completeness to obtain
$$
\sum_i w_i\|[A,P_i]\|_{\rm HS}^2
=2\|A\|_{\rm HS}^2-2\operatorname{Re}\operatorname{tr}\left(A^\dagger\sum_i w_i P_i A P_i\right)=0 .
$$
Commutation with each projection forces the eigenvalue on overlapping rays to agree. The rays span $S$, so $A(t)=a(t)I$.

For $\operatorname{Im}z>0$, define $m_i(z)=\langle e_i,(z-B_i)^{-1}e_i\rangle$. Laplace transformation and Schur elimination give the source resolvent
$$
G(z)=-i\int_0^\infty e^{izt}A(t)\,dt
=\left(zI-\sum_i m_i(z)E_i\right)^{-1}.
$$
It is scalar. Therefore $\sum m_i E_i=b(z)I$. Since $I=\sum E_i$ and independence of the Hermitian matrices also gives complex independence by taking Hermitian and anti-Hermitian parts, each $m_i=b$. Uniqueness of the Stieltjes transform proves the spectral claim.

Conversely equal measures give a common cyclic representation by multiplication by energy with contact vector 1. The joint map $\psi\mapsto(k_i\psi)_i$ is isometric. Each arm evolves with the same scalar response times $k_i\psi$, by the same invariant-subspace argument as in 62P, now using the common representation. Norm conservation gives the claimed factor. This direction requires neither connectivity nor independence.

## Where the proof stops

* With independent orthogonal inputs, each direction can have a different response and never cross into the other. This removes connectivity.
* Use the four equatorial rays at angles $0,\pi/2,\pi,3\pi/2$ with weights $1/2$. Opposite rays form a basis. Give each pair its own common contact law, different between pairs. Each pair sums to $I/2$. The return resolvent is scalar, hence so is the return amplitude by transform uniqueness. Each arm is driven by $a(t)k_i\psi$, so all dark tests pass. The response strengths of the two pairs can differ substantially, as in the plot. This removes independence while retaining connectivity.
* Add any isolated modes orthogonal to the reachable part of an arm. The contact measure is unchanged. Even a successful trine test identifies only the cyclic part up to unitary equivalence. In particular it measures the combined energy experienced in the arm and cannot split a separate bit cost from a compensating potential.

## A short-time prediction and an instrument test

For bounded arms start perpendicular to the first trine ray. In the expansion of $Y_1(t)\psi$ the first three powers vanish. The first step has factor $k_1\psi=0$. The second propagates that zero in the arm. The third can also use a return through $\sum E_i=I$. The fourth has one surviving contribution
$$
\frac{t^4}{24}e_1 k_1\Big(\sum_i \langle e_i,B_i e_i\rangle E_i\Big)\psi .
$$
Let the first and third mean energies agree and displace the second by $\delta$. For a unit perpendicular input $|k_1E_2\psi|^2=(2/3)^3(1/4)(3/4)=1/18$. The leading probability is $\delta^2 t^8/10368+O(t^9)$. Early silence can be misleading. [Step refinement](unlit-steps.csv) at $\delta=1$ gives a ratio to the leading term of 0.999994 at $t=1/256$. The coefficient follows from the proof, not from resolving tiny probabilities in a laboratory.

Run **python3 -B unlit.py** here. A separate scalar-arm implementation at $t=20$ gives 0.09185878809 for costs $(0.5,1.5,0.5)$ versus below $10^{-27}$ for matched costs. This reproduces [62P](junction-tests.csv). The program also checks the matrix resolvent at three upper half-plane points and computes the spread of response factors, defined as the range of $\|Y_i(t)\|_{\rm HS}^2/w_i$ across ports. With two bases, perfect darkness and a spread above 0.98 coexist.

Use 5,000 fresh launches at each of the two costs and count port one per launch, retaining missing trials. Independently bound errors in preparation angle, contact directions, time, backscatter, losses and background to 0.005 combined. The chance that either binary frequency misses its mean by more than 0.035 is at most $4e^{-12.25}$. Reject a finite prediction at error above 0.04. This uses the earlier effect size as a design input. One measured discrepancy can refute an ideal dark condition with calibration. A finite collection of small rates cannot certify the all-time hypothesis.
