# 68Z · One perfect triple fixes a hidden pair of axes

[Index](README.md) · [Prior work and test design](onecorrelation-protocol.md) · [Program](onecorrelation.py) · [Data](onecorrelation-data.csv) · [General isometries](onecorrelation-general.csv) · [Controls](onecorrelation-controls.csv) · [Grid](onecorrelation-grid.csv) · [Trials](onecorrelation-trials.csv) · [Replay](README.md#replay)

**One perfectly predictable sign product can force a two-dimensional part of the memory, whatever its size.** Measure the first and third emissions by recombining their two paths (X). Read the middle route directly (Z). Suppose the product of the three signs is always +1. Under the assumptions below, every emission must then use the same two-component device familiar from the [cluster example](firstfour.md). The rest of the memory can evolve freely in a way that is identical for both routes.

This result derives the equal split and two perpendicular reflections. It needs neither a known dimension nor a postulate that each route applies a unitary. It **does** assume that the same linear isometry acts each time, that the memory initially has full support, and that there is no other outlet. The signs are trusted quantum measurements on coherent binary systems. The quarter-turn we find is real even in an entirely real simulation. It does not explain the need for a universal complex phase.

![A perfect triple occurs at a particular angle in a family of reflections. Changing the fourth gate breaks the next triple even if the first is perfect](onecorrelation.png)

## What exactly follows?

Write a step as $V\psi=|0\rangle K_0\psi+|1\rangle K_1\psi$ with $\sum K_i^\dagger K_i=I$ on a finite memory. No previous emission interacts again. Use $Z=\operatorname{diag}(1,-1)$, X the exchange of the two axes, and $H=(X+Z)/\sqrt2$. A faithful initial density has positive weight along every nonzero vector. For such an initial state the following are equivalent.

1. The expectation of $X\otimes Z\otimes X$ on the first three emissions is one.
2. In a single fixed orthonormal memory basis there is a decomposition into a two-dimensional factor and a remaining factor, with
$$
 K_0=\frac{H\otimes W}{\sqrt2},\qquad K_1=\frac{HZ\otimes W}{\sqrt2}
$$
for one unitary W on the remaining factor.

In particular every consecutive triple in a longer train gives the same sign. For a stationary initial memory the **whole output state at every length** is fixed. Nonstationary input can change its ends. The theorem is consistent with [known symmetry and uniqueness theorems](onecorrelation-protocol.md) and uses no injectivity or mixing condition.

## From one sign to a pair of axes

The probability of a negative result is the squared norm after applying the negative projector $(I-XZX)/2$ to a purification. For initial density $\rho$ this is
$$
 \frac14\sum_{a,b,c=0}^1
 \left\|\left(K_cK_bK_a-(-1)^b K_{1-c}K_bK_{1-a}\right)\sqrt\rho\right\|_F^2 .
$$
Hence zero probability and full support imply eight exact matrix identities. At fixed a, square each identity by multiplying by its adjoint on the left and sum over b,c. Isometry cancels both later steps. We obtain $K_a^\dagger K_a=K_{1-a}^\dagger K_{1-a}=I/2$. Thus $A=\sqrt2 K_0$ and $B=\sqrt2 K_1$ are square unitaries.

Put $R=A^\dagger B$, $U_0=A$, $U_1=B$, $M_b=U_b A$. From $a=0$ and the two c values, cancel a common left factor A to find
$$
 M_b=(-1)^b R M_b R,\qquad R M_b=(-1)^b M_b R.
$$
These force $R^2=I$ and $R=R^\dagger$. Since $M_0=A^2$, R commutes with $A^2$. Set $S=ARA^\dagger$. Then $M_1=SA^2$ and $RS=-SR$. Conjugation by A exchanges R and S.

S maps the positive eigenspace of R isometrically onto the negative one. Choose a basis of the positive space and its S images for the negative. In that order $R=Z\otimes I$, $S=X\otimes I$. Their product $J=SR$ is skew-adjoint and $J^2=-I$. Conjugating by H also exchanges the two reflections, so $(H\otimes I)A$ commutes with both. Commuting with Z makes it block diagonal and commuting with X makes the diagonal blocks identical. This gives precisely the claimed A and $B=AR$. It also works over real coordinates with orthogonal W. Conversely the sign cancellation in [68Y](firstfour.md) applies, with the common factor $W^3$ dropping out.

**Why the quarter-turn has a limited role.** The reflections change the sign of J under conjugation. This is an internal pair of axes, not an operator commuting with every setting as in the [projection geometry](../ProjectionGeometry/README.md). The splitter has a real description. Inferring a shared complex structure from this result alone would overreach.

## Predicting the rest of the train

Discarding one emitted bit applies the average of conjugations by H and HZ to the active part. This first dephases in Z and turns Z into X. Repeating once more kills X. Thus after two steps the active part is exactly uniform and uncorrelated with the remaining memory, which evolves by $W^2$. Stationarity forces $\rho=I_2/2\otimes\sigma$ with $W\sigma W^\dagger=\sigma$. Every word then has the same spectator factor $W^n$, which cancels from every output matrix entry. Ordinary optical or quantum propagation of a two-dimensional memory suffices.

For the stationary train of length $n\ge2$, a compact equivalent is the state proportional to the projector fixing all $n-2$ consecutive XZX signs positive. These independent commuting constraints leave dimension four. The train purity is $1/4$ by [68W](trainpurity.md), forcing uniform weight on that space. A conventional cluster-chain calculation dephases the two ends and exchanges X and Z on each site, giving exactly that projector. The endpoint purity argument also shows why a single expectation controls much more than three signs in this class.

## Attacks, predictions and numerical checks

* A two-dimensional active block and one unused direction suffice to defeat the even-dimension claim without full support. Emit only zero on that extra direction. Giving it weight $p>0$ yields first mean $1-p$ in odd dimension. Arbitrarily close agreement does not establish exact factorization.
* A full-rank but polarized start still gives the perfect correlation. The [85/15 example](onecorrelation-controls.csv) differs from the uniform four-pulse prediction by .35 in Frobenius norm. Changing the fourth pass to an independent plus state instead leaves the first triple perfect but gives zero mean on the last triple.
* Exchanging the two route labels reverses the sign under the specified convention. Check phase references and the sign of Z independently.

For one proposed test, send 64 independent trains of length four. On launches 2–4 of each train measure XZX. Reject the exact fixed-generator prediction at 17 or more negative products, counting missing answers as failures and bounding their contribution together with calibration bias by .01 in absolute probability. Against the specified changed last pass, the alternative error rate is .5 before bias. With cutoff .25 the two Hoeffding risks are below .000629. Passing this short check cannot certify mathematical equality. The physical device must be assessed for drift, loss, hidden ports and preparation. A simpler source could pass the same test if the architecture were changed.

The [program](onecorrelation.py) reconstructs the factors from two supplied matrices for 240 random orthogonal or unitary basis changes and spectator evolutions. It checks independent six-site cluster propagation, nonuniform inputs and 750 generic isometries against the squared-error identity. Largest algebraic recovery error below $2\times10^{-14}$. The angle grid uses $A=\cos\theta Z+\sin\theta X$ and $B=AZ$. It approaches the maximum at 45°. Seed 68026, algebra tolerance $10^{-9}$, 30,000 simulated batches per case within five standard errors. The data are simulations. This is a way to compress a known input-output architecture. It assumes norm-squared probabilities and does not derive discrete energetic payments.
