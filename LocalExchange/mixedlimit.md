# 83P · How mixed could the original source be?

[Index](README.md) · [Prior work and test design](mixedlimit-protocol.md) · [Program](mixedlimit.py) · [Data](mixedlimit-data.csv) · [Trials](mixedlimit-trials.csv) · [Calibration](mixedlimit-calibration.csv) · [Optics](mixedlimit-split.csv) · [Gap](mixedlimit-gap.csv) · [Attenuation](mixedlimit-tangent.csv) · [Replay](README.md#replay)

**A very quiet exit can put a finite limit on how mixed the source was.** Here is a deliberately demanding example. Keep a faint reference averaging about one photon per nine launches. Let a box transform a second beam without access to the reference. Mix its output with the reference. Suppose the monitored exit stays quiet for a million independent attempts.

With the local checks below and at least 90% detection efficiency, the original pair must have **at least 93.84% of its weight on one pure state** by a one-sided 99% procedure conditional on calibration. A separable source meeting these same local checks can have at most 91.21% on one state. Thus this example could certify entanglement as well. The state carrying that weight is unspecified. We cannot infer all its phases.

![The certified weight improves quickly with a fainter reference. Calibration limits the final precision and the interval over which the certificate is useful.](mixedlimit.png)

There is a catch. One conservative way to calibrate all the needed quantities from scratch costs over five quadrillion separate preparations. This is a **mathematical stability result**. It fails the practical simplicity test with that calibration. If direct access to two copies of the original pair is available, comparing them by exchange is much simpler.

## What the instruments would have to say

Use the single-mode local model of [83N](sourceprice.md). $R,A$ come out of the source. $R$ stays isolated. A fixed trace-preserving channel with independent private ancilla takes $A$ to $B$. No hidden source flag reaches the channel. Probe the port $c=\sqrt{1-\alpha}\,R-\sqrt{\alpha}\,B$ with $\alpha=x/(1+x)$ and $0<x<1$. An ideal nonvacuum outcome has probability $\epsilon$. Write $H_J$ for the mean number in mode $J$ before the final splitter, measuring $A$ before the device. Natural logarithms give entropy in nats.

Let $r=x/(1-x),\ b=1/(1-x)$ and $g(t)=(1+t)\log(1+t)-t\log t$. The thermal numbers set reference values only. There is **no thermal or Gaussian assumption** on the actual source or device. Use these five quantities or safe upper bounds on them,

$$
u=H_A-r,\quad v=H_R-r,\quad w=g(r)-S(R),\quad z=g(b)-S(B),
\quad H=\max(H_R,xH_B).
$$

The upper bounds in the example at $x=0.1$ are $u,v\le0.001,\ w,z\le0.005,\ H\le r+0.001$. In particular $H_B\le b+0.01$ suffices. The splitter sends $1/11$ of a sole bright input back to the reference when reversed.

Let $\theta=\arccos\max(0,1-(1+x)\epsilon)$ and $f=\theta L(H/\cos^2(\theta/2))$ from [83O](anglecost.md). Put

$$
\beta=-\log x,\qquad
K=\frac{x\beta}{\log(2-x)-x\beta},\qquad
d=-2\log(2(1-x)\sqrt{x}+x^2).
$$

Then the weight outside the leading eigenvector satisfies

$$
\boxed{
1-\|\rho_{RA}\|_\infty
\le \frac{\beta[(1+4K)u+v]+2K(w+z)+2(1+K)f}{d}.
}
$$

Values above one give no information. A negative right side from purported exact input bounds would signal inconsistent assumptions. Both $K$ and $d$ are positive. As $x$ approaches one the cost $d$ vanishes, and equality at exactly balanced splitting can already fail to identify a pure source. These estimates can be loose long before balance.

## Why the inference works

Two ideas do the work. First imagine sorting the source into pure preparations using any label recorded in its environment. Each preparation must on average contain almost as much entanglement as the ideal pair. Then choose a special sorting. All but one of the preparations miss the joint vacuum. Missing that one state while keeping the entropy high has a fixed energy penalty. A small budget leaves little room for those preparations.

### 1. Information that survives attenuation

Purify the source by $E$. The device acts only on $A$. Set $R'=\mathcal L_x(B)$, the output of ordinary vacuum attenuation of intensity transmission $x$. Let $C$ be a classical label obtained by a rank-one measurement on $E$. It induces a pure-state ensemble $\{p_i,\psi_i\}$ of $RA$. We only need the countable projective measurement specified below. The angle argument of [83O](anglecost.md) gives

$$
S(R'|M)-S(R|M)\le f,\qquad M=E\ \text{or}\ C.
$$

These are statements about marginals, so the experiment never has to access $E$.

Let $\Delta=I(E:B)-I(E:R')$. Weak monotonicity on $ERB$ and $S(ER)=S(A)$ give

$$
\Delta\le 2S(A)-S(R)-S(R')+S(R'|E)-S(R|E)
\le 2S(A)-S(R)-S(R')+f .
$$

Dilate the loss to an isometry with discarded mode $J$. The difference $\Delta$ is $I(E:J|R')$. Processing $E$ into $C$ cannot increase this conditional mutual information, by the chain rule and strong subadditivity. Hence

$$
S(B|C)\ge S(B)-S(R')+S(R'|C)-\Delta.
$$

The [one-mode output entropy theorem](mixedlimit-protocol.md) lower bounds the entropy after loss by $G(t)=g(x g^{-1}(t))$ for input entropy $t$. At $t=g(b)$ its slope is $k=x\beta/\log(2-x)=K/(1+K)$. Indeed the slope at $g(y)$ is $x\ell(xy)/\ell(y)$ for $\ell(y)=\log(1+1/y)$. It is below one since $y\ell(y)$ increases. It increases with $y$ since $(1+y)\ell(y)$ decreases, as is seen by differentiating the log slope. Thus $G$ is convex, including the endpoint by continuity. Average its tangent over the **classical** ensemble to obtain

$$
S(R'|C)\ge g(r)+k(S(B|C)-g(b)).
$$

No corresponding sharp inequality with a quantum conditioning system is assumed. Substitution cancels $S(R')$ and gives

$$
S(R|C)\ge g(r)-K[2(S(A)-g(r))+w+z]-(1+K)f.
$$

The Gibbs entropy bound gives $S(A)-g(r)\le\beta u$. The left side is the mean entanglement entropy of the pure components.

### 2. The exact price of missing the joint vacuum

For one pure component with marginal states $R_i,A_i$ define

$$
J_i=D(R_i\Vert\tau_r)+D(A_i\Vert\tau_r)
=\beta\langle N_R+N_A\rangle_i-2S(R_i)-2\log(1-x),
$$

where $\tau_r$ is thermal. The ensemble average is $\beta(u+v)+2(g(r)-S(R|C))$. Thus its upper bound is precisely the numerator in the box.

**Claim.** Over pure states orthogonal to $|00\rangle$, the minimum of $J_i$ is $d$.

Write the coefficient matrix as $W$, with $W_{00}=0$, and let the squared Schmidt coefficients be $\lambda_0\ge\lambda_1\ge\cdots$. At each cutoff $j\ge1$, either marginal has population at most $\sum_{k<j}\lambda_k$ in the lowest $j$ levels, by the variational principle. At $j=1$ the sum of the two populations has the stronger upper bound $\lambda_0+\lambda_1$. To see this project the row space on the output side of $W$ onto the span of the first basis vector and the first column of $W$. The projected squared norm contains the entire first row and first column, whose only intersection is zero. Its rank is at most two. The sum of the two largest squared singular values bounds that norm.

Sum the tails over $j$ to get the sharp energy floor

$$
\langle N_R+N_A\rangle_i\ge
2\sum_{j\ge0} j\lambda_j+\lambda_0-\lambda_1.
$$

The two largest probabilities on $|01\rangle,|10\rangle$ and the remainder on $|jj\rangle$ attain it. Compared with [ordinary passive ordering](mixedlimit-protocol.md), the effective pair energies are now $1,1,4,6,\ldots$. Minimizing energy minus twice entropy gives weights proportional to $\sqrt x,\sqrt x,x^2,x^3,\ldots$ by Gibbs relative entropy. Their partition sum is $2\sqrt x+x^2/(1-x)$, yielding $d$. Strict positivity follows from $1-2(1-x)\sqrt x-x^2=(1-x)(1-\sqrt x)^2$.

### 3. A single direction in the environment

In a purification of $RA$, project the original pair onto $|00\rangle$. The resulting vector of $E$, if nonzero, specifies the first basis direction for the measurement defining $C$. Complete it with an eigenbasis of the complementary compression of $\rho_E$. This measurement has finite entropy since the first binary pinching costs at most $\log 2$ and $S(E)$ is finite. Every other outcome gives a pure component missing $|00\rangle$. The first outcome has probability at most $\|\rho_E\|_\infty=\|\rho_{RA}\|_\infty$. If the vector was zero all components miss the vacuum. Therefore the ensemble average of $J_i$ is at least $d(1-\|\rho_{RA}\|_\infty)$, proving the result. We need no assumption about a real physical ensemble label.

## What would reject a separable preparation

For any separable source, $\rho_{RA}\le\rho_R\otimes I_A$ by convexity and trace-norm closure. The largest eigenvalue of the source cannot exceed that of $R$. For $p=\|\rho_R\|_\infty$ and $H_R\le h$, placing the largest eigenvalue on the lowest level costs the least energy. The normalized remaining spectrum assigned to levels starting at one costs at most $h/(1-p)$ in this ordering. Therefore

$$
S(R)\le h_2(p)+(1-p)g(h/(1-p)-1),
$$

where $h_2$ is binary entropy in nats. This concave function decreases above its thermal maximum at $p=1/(1+h)$. Taking $h=r+0.001$ and solving against $g(r)-0.005$ gives $p\le0.912045$ at $x=0.1$.

For the sole primary test preselect one million independent identical attempts and the $x=0.1$ setting. Verify the click effect dominates 0.90 times the nonvacuum projector. With zero observed hits, use the one-sided 99% upper limit $5.116844\times10^{-6}$ for $\epsilon$. This gives the lower limit 0.938491 on the main source weight. Reject separability only with the required calibration and zero hits. Keep all trials including missed events. At actual hit probability $9\times10^{-8}$ the chance of zero hits is 91.39%. Total accidental hit probability must be about $10^{-8}$ per shot or below for a 99% chance of passing with ideal cancellation. Dark noise reduces power. Losses, mode leakage, drift in the splitter and a hidden source-to-device signal are more serious if they invalidate calibration. Alternative settings and launch counts are sensitivity calculations. At $x=1/2$ even the uncertainty margins alone make this bound vacuous.

## What calibration costs

Here is a sufficient illustrative procedure, **not an optimal sample bound**. It explains why a small number of monitored settings can be misleading.

1. On independent randomly allocated copies of $R,A,B$ measure numbers below cutoffs $6,6,18$, respectively, scoring higher numbers as zero for this partial mean. An independent physical guarantee on the omitted mean must be at most $0.0003,0.0003,0.003$, respectively. A finite sequence of bounded counts cannot by itself guarantee these caps. For each mode allow statistical error equal to its tail allowance. Require the measured partial mean plus error plus tail cap to meet the stated mean limit.
2. For $R,B$ estimate each entry of the low block $D$ by its number probabilities and real and imaginary coherences. The latter are half differences of probabilities in the two superposition bases for a pair of levels. All scores have range at most one. With block size $m$, allow absolute error $0.00005/m^{3/2}$ per real parameter. Require $\sqrt m\|\widehat D-D_{\rm thermal}\|_F\le0.0001$ for the corresponding unnormalized ideal block. Then the trace norm error relative to that target is at most $e=0.0001+\sqrt2\,0.00005$ by the Frobenius norm estimate.
3. Put $l=\operatorname{Tr}D_{\rm thermal}-e$. The low block has mass at least $l$ and its normalized trace distance from the normalized target is at most $e/l$. The full entropy is at least the block probability times its normalized entropy, by purifying and using concavity on the untouched purifier after a binary projection. Apply the finite entropy continuity bound $t\log(m-1)+h_2(t)$ at $t=e/l$ to the normalized block. The [computed shortfalls](mixedlimit-calibration.csv) are below 0.0026 nats on both modes.
4. The calibration table uses Hoeffding bounds at 0.001 failure probability per mean and per matrix, union bounding all entries. Combining the five groups with the dark test gives total statistical size at most 0.015, conditional on correct systematic, tail and detector guarantees. The listed counts assume unbiased observables. Instrument bias would have to consume part of each allowance. The large number reflects one conservative scheme, and cannot serve as a lower bound on experimental cost.

If the two original beams can be compared across independent copies, direct exchange on the pair estimates $\operatorname{Tr}\rho_{RA}^2\le\|\rho_{RA}\|_\infty$. Exchange on $R$ also gives a simple separability check by comparing purities. This is usually the better experiment. The indirect theorem concerns inference when joint access to the original pair is missing.

## Independent checks

Run `python3 -B LocalExchange/mixedlimit.py` with the [recorded versions](README.md#replay), seed 8316. The [gap checks](mixedlimit-gap.csv) use random complex matrices with one forbidden entry, the swapped optimizer through dimension 96, and allowed-vacuum controls violating the extra penalty. The [tangent checks](mixedlimit-tangent.csv) propagate thermal and non-Gaussian inputs through explicit loss Kraus matrices.

For the [full finite devices](mixedlimit-split.csv) use a truncated number-matched pair, flipping every odd amplitude with probability $m$. Propagate through the isometry with amplitudes $\sqrt{\binom{n}{i}/2^{n+1}}$ from $i$ to $|n-i\rangle_B|n\rangle_F$, $n\ge i$, renormalizing each column at the cutoff. Compare exponentiating the final splitter with a binomial projection and compare the source spectrum to the two-vector Gram calculation. The infinite hit probability is $m[1-(1-x)/(2-(1+x)(1-2\alpha)^2)]$ by summing total-number blocks. At $x=2/3$ the cutoff 128 still misses silence by $2.24\times10^{-8}$. At 204 the error drops below $10^{-12}$ but the bound still assigns about 0.018 possible missing weight. This is poor conditioning. Small negative eigenvalue deficits of order $10^{-16}$ in the raw table are roundoff. At $x=0.1,m=10^{-6}$ the true deficit is only $3.31\times10^{-7}$ and the bound with the actual moments allows 0.0101. The theorem is conservative even for this simple example.

All results here assume quantum mechanics, including the photon ladder. They neither establish how a unique event forms nor explain why action has a universal unit.
