# 72J · Running the noisy meter backward

[Index](README.md) · [Prior work and test design](undo-protocol.md) · [Program](undo.py) · [Data](undo-data.csv) · [Nulls](undo-nulls.csv) · [Phase](undo-phase.csv) · [Risk bounds](undo-risks.csv) · [Trials](undo-trials.csv) · [Replay](README.md#replay)

**Six extra counts per million.** That is the size of the effect hiding behind the [previous difference of .07086](onedial.md) in one concrete comparison. Turning the calculation into a measurement makes the difficulty visible.

A laboratory would have to keep the meter reversible. Let it mark an answer, change the phase of one answer, then unwind the meter. Check whether **all** the auxiliary registers return to their starting states. An ordinary printed record destroys the interference this test uses. The proposal needs controlled preparations too. The detector never has to print the hidden gain.

![Rare returns in two output ports and a marked dependence on the visibility of the control interference](undo.png)

## One meter and its inverse

Keep [72I's two packet fields and four binary effects](onedial.md). In field units the thresholds are ±1 and the additive Gaussian noise width is one. Let $E_{i,b}$ be the compressed probability effect for the upper tail of packet i at threshold b. Then
$$
 D=E_{1,+1}-E_{1,-1}-E_{2,+1}+E_{2,-1}.
$$
Choose one of these four settings uniformly, retain the choice in a quantum register and reverse the answer for a negative coefficient. With answers coded as $+1,-1$, the resulting **single binary meter** has mean operator
$$
 M=\frac14\sum s_{i,b}(2E_{i,b}-I)=D/2.
$$
Here $s_{i,b}$ denotes the displayed coefficient. Any other realization with the same mean on the same system suffices if the auxiliary space can be reversed and checked.

Prepare all auxiliary systems in one known state 0. Assume access to a unitary U realizing the meter coherently, including the purification of its noise and random setting. Apply U, multiply the answer by its sign as a phase with the reflection R, then apply $U^\dagger$. The block returning every auxiliary system to 0 is
$$
 \langle0|U^\dagger R U|0\rangle=M.
$$
Thus the return probability on an input x is $\|Mx\|^2$, independent of the rest of this dilation. This uses [standard projected unitary techniques](undo-protocol.md). It does not follow from having a button that generates the same distribution. The same U acts on both paths. There is no call to a controlled version of an unknown meter.

**Where the choice of system enters.** If amplitudes outside the polynomial space are part of the system and only the physical probe returns to zero, one gets the full-space square. To get the compressed square the outside amplitudes must count as failures of the return, or the meter must act on the restricted system in the first place. A clean-ancilla check on an unspecified space does not settle this distinction.

## The contrast

For [the lognormal example](compressedcos.md) put $u_j=v^j/\sqrt{m_{2j}}$ on the vacuum, $j=0,1,2$. The calibrated overlap is $a=\langle u_0,u_2\rangle=e^{-8}$. In the first arm start with
$$
 \frac{|0\rangle u_0+|1\rangle u_2}{\sqrt 2}
$$
using a separate path register. Orthogonal paths normalize the state even when the two inputs overlap. On an auxiliary return, read that path in the plus/minus basis. Score Y as +1 or −1 respectively, otherwise zero. In a separate arm start with $u_1$ and let Z be one for return and zero otherwise. Every trial contributes.

The unconditional probabilities and mean difference are
$$
 P_\pm=\frac14\|M u_0\pm M u_2\|^2,\qquad p_1=\|M u_1\|^2,\qquad
 C=\mathbb E Y-a\,\mathbb E Z
   =\frac{a}{4}\Delta.
$$
Here $\Delta$ uses the real part of the [72I form difference](onedial.md), real in the model. The raw scale factor $a/4$ explains the loss of signal. The infinite lower bound from that note implies $C>8.9\times10^{-7}$. **That bound alone does not guarantee detection** at the threshold below. The power calculation is for a specified finite implementation.

On the unrestricted space M commutes with the scale and $u_0u_2=a u_1^2$ pointwise. Hence C vanishes. A classical coherent register with the same linear transforms gives the same intensity difference. This test compares two choices of retained states in standard quantum or wave theory.

## Independent finite realization

Use a three-dimensional vacuum scale span and antisymmetric excitations of the form $(|2r,0\rangle-|0,2r\rangle)/\sqrt2$ with scale monomials r through d. Packet exchange reverses M. Its compression to this finite span has zero diagonal blocks by parity under exchange. Compute its off-diagonal block from the [72I amplitudes](onedial.md), divided by $\sqrt2$ to account for the antisymmetric combination and the factor one half. The program uses Cholesky coordinates and integrates the tilted normal over ±11 standard deviations by Gauss–Legendre quadrature. It builds a finite Hermitian contraction M from those matrix elements. No target probability enters the construction.

Take $C_\pm=\sqrt{(I\pm M)/2}$ and implement the real unitary
$$
 U=\begin{pmatrix} C_+&C_-\\ C_-&-C_+\end{pmatrix},\qquad
 R=\operatorname{diag}(I,-I).
$$
The program propagates the input columns forward, marks the answer and propagates back. It verifies normalization and checks the return block separately. This programs the combined binary effect directly. It does not simulate all four settings separately in a real field apparatus.

| Output per million trials in its arm | Prediction at degree 21 and seven pairs |
|---|---:|
| Plus return | 39.1793 |
| Minus return | 32.9493 |
| All other first-arm records | 999927.8714 |
| Second-arm return | 856.1650 |
| Signed first-arm mean less a times second-arm return | **5.9427** |

The normalized result is .07085983295 with 512 quadrature nodes and a 129-dimensional system. The 14-dimensional case at 48 nodes misses the numerical target. At 128 nodes, even that small example gives .07085983297. The numerical differences as the basis and quadrature change are recorded separately. The unitarity residual stays below $10^{-9}$. Keeping all gain outputs gives zero to roundoff for three finite occupation cuts in each of two finite laws and the lognormal example.

**Failure controls.** Without the phase reversal every system returns and the raw difference vanishes by the preparation overlap. Losing all path coherence gives $-a p_1$ instead of the positive signal. Partial visibility h multiplies the first signed mean by h. The single meter's original answer frequencies can stay unchanged through all of these failures.

## How demanding would a demonstration be?

Two independent arms, N trials each. Count all missing returns as zero. Independence and fixed preparation are assumptions. A conservative design requires a separately certified bias in C at most $5\times10^{-7}$. For example, bound the absolute signed mean error by $3\times10^{-7}$, the error in $p_1$ by .0003 and the error in a by $9\times10^{-8}$. Their combined worst-case contribution is below the budget since the measured second rate is at most one. Calibrate the signed return with known phase and zero-signal inputs, lost light and false flags separately in both ports, the overlap with no flip, and the second arm on independent references. This is a demanding requirement on visibility, drift and the reversal. We have no evidence that a field instrument achieves it. Errors in the response or choice of auxiliary subspace must also fit the same budget.

At $N=2\times10^9$ reject a zero difference for $\bar Y-a\bar Z>2.9\times10^{-6}$ if the nonzero fraction of Y is at most .0005. Otherwise a failed cap is inconclusive. No rejection test is applied to the smaller run.

* If the true nonzero probability is at most .0006, the paired variable $Y-aZ$ has variance at most $.0006+a^2/4$ and range length $2+a$. For a one-sided deviation t use Bernstein's $\exp[-Nt^2/(2(V+(2+a)t/3))]$ with that variance bound V. With the bias allowance the false alarm risk is at most $e^{-9.574}$.
* If the nonzero probability exceeds .0006, passing the cap is bounded by its probability at .0006 by binomial monotonicity. Bernstein with variance at most .0006 there gives a bound below $e^{-15789}$.
* At the programmed alternative require the nonzero probability to remain at most .0004, compared with the prediction .00007213. The miss is bounded by $e^{-10.744}+e^{-23076}$ including cap failure. These risks are conditional on calibration. They do not include the chance of a mistaken calibration or correlated drift.

With seed 72010 the program draws aggregate multinomial and binomial counts. Two million per arm yielded only 69 plus and 68 minus, a raw contrast of .207 per million with standard error 6.005. At two billion per arm the simulation yielded 78,670 plus and 65,894 minus, giving 6.101 per million with standard error .190. This is a sufficient design under conservative assumptions. It is not a lower bound on the number of trials needed.

**Decision.** Reversible access supplies an explicit comparison with no sharp measurement of V. It moves the difficulty into state preparation, inversion, phase control and identifying the retained subspace. Only the finite engineered version has a specified count model. It tests the programmed return rule. There is no demonstrated mechanism for a free field to carry out this experiment, for a record to become irreversible, or for all measured action to have one universal scale.
