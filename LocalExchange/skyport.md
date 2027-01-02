# 69R · One lamp and the directions it can see

[Index](README.md) · [Prior work and test design](skyport-protocol.md) · [Program](skyport.py) · [Data](skyport-data.csv) · [Checks](skyport-checks.csv) · [Scan](skyport-scan.csv) · [Control](skyport-control.csv) · [Trials](skyport-trials.csv) · [Replay](README.md#replay)

**One lamp can have several ways to light up.** Imagine a receiver with just one yes/no display. Illuminate it with light of fixed circular handedness from every direction. If just one complex amplitude feeds the lamp, there must be a direction it misses entirely. If the lamp works everywhere, then for every incoming direction there is another one that produces an orthogonal response somewhere inside the complete set of success channels.

There is a more quantitative result for a small electric receiver whose coupling to the three electric field components is fixed. Two amplitudes are enough to avoid a blind spot. But **the worst gain cannot exceed half the best gain**. Two perpendicular linear dipoles reach exactly this limit. Equal coupling to all three components can make the lamp equally sensitive in every direction.

![One circular projection goes dark. Two fixed linear projections range from one half to one. Three equal channels have flat gain. The right panel shows the twelve comparison directions](skyport.png)

These statements concern coherent responses and summed powers. They do not count visible lamps or determine which individual trial lights one.

## The part forced by topology

At each direction n take the complex line $L_n$ of one [helicity](skyturn.md). A continuous linear success response maps this line into one fixed complex space H of outputs. Include every environmental amplitude on success, with a common pure initial state or a fixed purification. A local unit vector $u(n)$ for the input gives the success vector $v(n)$. Under rephasing of u, v picks up the same phase. Gain is $\|v(n)\|^2$.

For any fixed output b the scalar $\langle b,v(n)\rangle$ must vanish somewhere. Otherwise change the phase of u to make this scalar positive everywhere. This fixes a continuous global input frame, contradicting the first Chern number of magnitude two. In one dimension this forces a blind direction. If v never vanishes, choose b to be the response at any desired reference direction. At some other direction the complete responses are orthogonal. Equivalently their success components cannot produce an interference term if combined coherently with no other change.

This result is a direct use of the [known overlap obstruction](skyport-protocol.md). The distinction may reside entirely in an inaccessible environment. Resetting a visible record or summing the powers does not exhibit an accessible direction measurement.

## The sharp half-gain test for a fixed dipole coupling

Let $v=A u$ with a single matrix A acting on the three complex field components and $M=A^\dagger A$. All rows leading to the same coarse indication count. For positive helicity
$$
\eta(n)=u^\dagger M u,\qquad uu^\dagger=(I-nn^T+i[n]_\times)/2
$$
where $[n]_\times x=n\times x$. The opposite helicity just relabels $n\mapsto -n$. A classical receiver sums the powers of these channels. A quantum transition with this same linear coupling sums squared amplitudes to orthogonal final states. When using it as a probability, choose gains in the physical range for each illumination. This is a scan of one prepared incident mode at a time.

**Claim.** For nonzero M of rank at most two,
$$
\min_n\eta(n)\le\tfrac12\max_n\eta(n).
$$

Rank one was covered above. For rank two write a normalized null vector, up to phase and rotation of the axes, as $u_0=(a,ib,0)$ with $a\ge b\ge0$, $a^2+b^2=1$. Indeed a phase can make its real and imaginary parts orthogonal with the real part longer, by making $u_0^T u_0$ real nonnegative. The orthogonal complement has basis $v_1=(b,-ia,0)$ and $v_2=(0,0,1)$. Write X and Y for the two positive diagonal entries of M in this basis. Leave the complex off-diagonal free.

* Looking along positive z gives gain $X(a-b)^2/2$.
* The average for the two opposite y directions is $(Y+Xb^2)/2$.
* The average for the two opposite x directions is $(Y+Xa^2)/2$.

The minimum cannot exceed either of the first two. The maximum is at least the third. If $Y+Xb^2\le (Y+Xa^2)/2$, the result follows. Otherwise $Y>X(a^2-2b^2)$, so
$$
(Y+Xa^2)/2>X(a^2-b^2)\ge X(a-b)^2 .
$$
This proves the result using the first direction. For two unit linear sensors along x and y the gain is $(1+n_z^2)/2$, attaining equality. For a circular sensor along z it is $(1+n_z)^2/4$, with a blind south pole.

**Failure outside this model.** Divide the x,y projection by $\sqrt{(1+n_z^2)/2}$. It now has exactly uniform gain on the chosen helicity with two outputs. This is linear on each input line. It requires a direction-dependent coupling, potentially supplied by spatial structure. Multiply by any desired common attenuation. The [explicit control](skyport-control.csv) finds orthogonal response pairs even with this normalization. Dropping one fixed A invalidates the half-gain bound while preserving the topological conclusion.

## A check using only total response

Take the three Cartesian unit vectors and the three positive pair bisectors, each with both signs. Define $f(n)=(\eta(n)+\eta(-n))/2$ and $g(n)=(\eta(n)-\eta(-n))/2$. With cyclic $(i,j,k)$, $f_i=f(e_i)$ and $f_{ij}=f((e_i+e_j)/\sqrt2)$,
$$
M_{ii}=\sum_j f_j-2 f_i,\quad
\operatorname{Re} M_{ij}=f_i+f_j-2f_{ij},\quad
\operatorname{Im} M_{ij}=-g(e_k).
$$
These follow by inserting the circular projector. Thus equal gains over those settings give a scalar M. More generally if all twelve gains lie within d of .65 then each diagonal differs from .65 by at most $3d$, and each off-diagonal has magnitude at most $\sqrt{17}d$. The absolute row sum bounds the operator norm of $M-.65 I$. A rank-deficient M therefore requires at least one departure
$$
d\ge .65/(3+2\sqrt{17})=0.0578\ldots .
$$
This conservative stability proof uses more directions than the generic [nine-setting reconstruction](skyport-protocol.md).

The [registered experiment](skyport-trials.csv) counts all missing responses as absence. Reject fixed rank at most two when each of the twelve rates falls within .03 of .65 on 12,000 independent launches per setting. Calibrate flux, gain, background, angular alignment and helicity leakage to a combined absolute rate bias at most .005 per direction. One null direction then requires a one-sided deviation of at least $d-.035$. Hoeffding gives false rejection probability below $3.83\times10^{-6}$. At a true flat .65, a union bound on both tails for all twelve settings gives a miss probability below $7.35\times10^{-6}$. The table includes 30,000 simulated batches per case and calculated binomial tails. The closest single direction is a bound, not necessarily a realizable full scan. No fit is made to the evaluation trials.

[Angular refinement](skyport-data.csv) through 100,000 directions checks the examples. [720 random matrices](skyport-checks.csv) compare direct frame amplitudes with the projector, reconstruct the matrix, reverse helicity and test rank-two directions tied to the complex null vector. [Twelve-setting examples](skyport-scan.csv). Seed 69018, $10^{-9}$ for algebra and five sampling standard errors. An angular mesh can miss an isolated zero. The proof supplies it. A flat response could come from spatially varying coupling or incoherent mixtures. This experiment tests a restricted apparatus model.

**Decision.** Keep the distinction between a single reported outcome and a single amplitude. The topology constrains the latter. The half-gain result uses the additional fixed coupling. Next ask whether a geometric limit on how fast the normalized response changes across directions can replace that coupling assumption.
