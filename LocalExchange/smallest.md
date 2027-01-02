# 61S · The smallest receiver can still pay two amounts

[Index](README.md) · [Prior work and test design](smallest-protocol.md) · [Program](smallest.py) · [Data](smallest-data.csv) · [Controls](smallest-tests.csv) · [Integration](smallest-steps.csv) · [Replay](README.md#replay)

**No.** Start with four possible directions for the incoming wave. Let the lamp light on one launch in eight, for every superposition. Two physical directions behind a lit lamp are necessary and sufficient in the [mixed preparation model](mixed-ready.md). Give each of two receivers exactly that many. Every time we look, both receivers agree about the chance of a mark, the average energy delivered and the overlaps of the evolving waves.

On a mark, one receiver always gets **two** units. The other gets **one or three** with equal chances. Each launch has four units available. The residual system keeps exactly the difference. The amount can fluctuate without any extra physical state behind the mark.

![Two receivers have equal mean gain at all times and different single-trial distributions at the peak](smallest.png)

There is also a conditional positive result. Raise the common success rate above one in eight while keeping the same two-state limit and the same conditional mean for every input. Now the payment **must be fixed**. This identifies a physical assumption that matters. It supplies no value for the payment.

## The boundary for two accepted states

Let $N\ge2$ be the number of input modes. Use an independent mixed ready state of rank $r$, a closed isometry on all occupied inputs, and a projection of dimension at most two for the complete accepted output. All interacting systems count. Read a sharp meter energy commuting with acceptance. The meter starts with energy zero. Assume the acceptance effect is $PI_N$, $P>0$, and the assumption about a common conditional mean $\mu$ holds for **every** superposition, including relative phases. The dimensions of the energy eigenspaces include any residual degrees of freedom.

Suppose there really are two payments $x<\mu<y$. They must each correspond to one accepted direction. Their effects $A,B$ on the input obey

$$
A+B=PI_N,\qquad xA+yB=\mu PI_N .
$$

Taking all expectations implies these operator identities by polarization. Solving gives $A=aI_N,B=bI_N$ where $a=P(y-\mu)/(y-x)$, $b=P(\mu-x)/(y-x)$. [61Q's single-direction result](mixed-ready.md#model-and-bound) applied separately to each gives

$$
N\sqrt a\le1,\qquad N\sqrt b\le1,\qquad
\boxed{P\le2/N^2,\qquad r\ge N.}
$$

The rank condition follows because one accepted row with $r$ possible ready labels gives an effect of rank at most $r$. At equality $a=b=1/N^2$, forcing $\mu=(x+y)/2$. One energy value, or a mean equal to an extreme of the allowed energies, already gives a fixed payment. A readout that fails to commute with acceptance can introduce its own fluctuations. It falls outside the claim.

For $N=4$, $P=1/8$ is the boundary, and $k=2$ is minimal since $N\sqrt P>1$. For $1/8<P\le1/4$ the fixed alternative is possible by [the two-block construction](mixed-ready.md#uniform-response), placing both outputs at energy $\mu$ with residual energies completing a common total. With $r<4$ the two-payment option is impossible even at $P=1/8$. A mixed preparation is doing real work in the counterexample.

## The conserving interaction

Take an incident excitation of sharp energy $4\Delta$, $\Delta>0$, in any of $N$ degenerate modes. These can be parallel paths. Exactly compact pulses with a sharp common frequency are not required. The ready label is uniform on $N$ orthogonal states of the same energy, chosen as zero. The initially empty meter is distinct from the residual system. In the incident space let $|i,j\rangle$ denote ready label $i$ and incident coordinate $j$. For $\omega=\exp(2\pi i/N)$ take the two [familiar Bell directions](smallest-protocol.md)

$$
|u_\alpha\rangle=\frac1{\sqrt N}\sum_{j=0}^{N-1}\omega^{-\alpha j}|j,j\rangle,\qquad \alpha=0,1 .
$$

They are orthonormal. For every incident density matrix $\rho$ each has population $\langle u_\alpha|(I/N\otimes\rho)|u_\alpha\rangle=\operatorname{Tr}\rho/N^2$. The ready mixture is independent of the incoming state. There is no selection of favorable ready labels.

In each machine there are two accepted states $|v_\alpha\rangle$, with the incident field empty. Specify the energies in units of $\Delta$.

| Device | Meter and residual in state 0 | Meter and residual in state 1 |
|---|---|---|
| Fixed | $(2,2)$ | $(2,2)$ with a distinct residual direction |
| Split | $(1,3)$ | $(3,1)$ |

The pair includes the physical mark. Use a single projector on that pair for a successful reading. For comparison the code embeds both devices in the same space, padding each with two unreachable, unaccepted spectator states. They can be deleted. Any extra degrees of freedom recording a successful result in distinct states must be counted.

Within this bare total take

$$
H_{\rm int}=\hbar\Omega\sum_{\alpha=0}^1
(|v_\alpha\rangle\langle u_\alpha|+|u_\alpha\rangle\langle v_\alpha|),\qquad\Omega>0.
$$

Set the interaction to zero elsewhere. It commutes with the sum of bare energies. In the interaction picture each matched pair rotates through $\theta=\Omega t$ and the other incident directions stay unchanged. The first maximum occurs at $t=\pi/(2\Omega)$. In units of $\Delta$ the first and second unconditional moments and the acceptance rate are

$$
P(t)=2\sin^2\theta/N^2,\quad
\langle M\rangle=2P(t),\qquad
\langle M^2\rangle_{\rm fixed}=4P(t),\quad
\langle M^2\rangle_{\rm split}=5P(t).
$$

On failure the excitation is still in the incident subspace and the meter reads zero. At zero coupling nothing happens. On success the two conditional variances are zero and $\Delta^2$. On any incident vectors the overlap between times $t_1,t_2$ is given by the matrix

$$
I+[\cos(\Omega(t_2-t_1))-1]\sum_\alpha |u_\alpha\rangle\langle u_\alpha|
$$

up to the same bare phase. Thus even all these temporal distances agree. This strengthens the [contact example](fork.md) in one respect, the imposed accepting capacity. It drops that example's cap on individual elementary energy changes. The projection onto Bell directions and the meter readout are separate physical choices. Their coupling is engineered. The model does not price preparation, switching, reading, amplification or reset. Left alone, the signal returns. This is no irreversible detector.

## Tests and limits

The [program](smallest.py) exponentiates the joint matrices and traces over the mixed preparation. It checks the entire input effect, both moments and the matrix of time overlaps against the rotation formula. [Direct fourth-order integration](smallest-steps.csv) uses 8 through 256 steps at the peak. The largest final amplitude error at 256 steps is below $1.9\times10^{-11}$, versus a target of $10^{-9}$. [Controls](smallest-tests.csv) include rotated input bases and $N=3,5,8$. With the four-mode ready mixture 20% displaced toward a single label, the largest deviation from the uniform rate is 0.075. A changed preparation can defeat flatness. Seed 615131. The curve points are calculations.

For the [proposed comparison](smallest-protocol.md) at the first maximum, count over 2,000 independent launches the joint event of a mark and a receipt outside $(1.5,2.5)\Delta$. The ideal rates are zero and $1/8$. Calibrate energy on known levels, account for mistiming, source impurity, loss, dark records, misidentification of the residual sector and incomplete recovery. Require absolute frequency bias at most 0.01. Count every unknown reading against the proposed conclusion. Favor the split model above $1/16$, fixed below, and leave equality undecided. For these two specified alternatives, the risk in either direction is at most $\exp[-4000(1/16-0.01)^2]<1.7\times10^{-5}$. This comparison alone cannot verify the two-direction limit or a uniform mean on every input.

**Assessment.** The two linear equations and a single-direction probability ceiling explain the threshold more simply than the dynamics. Ordinary quantum mechanics gives the complete example. Classical waves give matching intensity rotations, with no automatic sampling law for the receipts. No value of $\Delta$ was derived, and the usual $\hbar$ already enters the time evolution. A useful next question is whether small errors in the two operator identities can hide large payment fluctuations above the ideal threshold.
