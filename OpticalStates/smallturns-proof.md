# A bounded witness for a repeated phase operation

[Reader](smallturns.md) · [Checks](smallturns-check.md) · [Literature and protocol](smallturns-protocol.md)

## Available operations

On one reproducible state take three commuting unitary steps $V_i$ and their coherent inverses. The final binary marker is a plus qubit controlling $V_i^3$, followed by a plus/minus test for each site. There is no need for a continuous interpolation or for identifying a generator. This is the [55L meter](threephases-proof.md) if $V_i=\exp(i\pi A_i/3)$ with strongly commuting generators. Write $e^{iu_i}$ for the joint spectral coordinates in the prepared state's measure.

Use two comparison probabilities on **other** launches. $M$ is the probability of at least two minus signs with $V_i$ once each. $Z$ is the probability of the selected output of a coherent seven-way test with amplitude operator

$$
K=\frac{1}{11}\left[\sum_i(V_i+V_i^\dagger)-5I\right].
$$

One implementation uses a control with weight $5/11$ on doing nothing and $1/11$ on each signed step. Project back onto the initial control direction with the reference sign reversed. This implements the amplitude above. It tests a coherent sum, not an average of intensities.

If $q$ is the probability of anything other than one minus on the three-step test, then

$$
\boxed{q\le242Z+273M.}
$$

This is a sufficient bound, not an optimized error threshold. No phase-word success is needed for this count implication.

## Why it works

Condition algebraically on a joint spectral point. Tracing out the signal gives the integral of the conditional meter probabilities, even for a pure coherent preparation. Put $d_i=1-\cos u_i$, $S=\sum d_i$, $T=\sum_{i<j}d_i d_j$. Single-step marks at this point are independent with probabilities $s_i=d_i/2$. Thus $121 Z=E(1-2S)^2$ and $ET\le12 M$ since the number of pairs is at most three on an event with multiple marks.

If $M=Z=0$, exactly one $d_i$ is nonzero and that value is $1/2$. Therefore only one eigenphase is nonzero modulo $2\pi$, and it equals $\pm\pi/3$. Cubing gives one minus, irrespective of orientation.

For errors, each three-step mark has conditional probability

$$
r_i=\sin^2(3u_i/2)=s_i(3-4s_i)^2\le9s_i,\qquad
1-r_i=\tfrac12(2-d_i)(1-2d_i)^2 .
$$

Thinning independent three-step successes with probability $1/9$ gives independent bits dominated by the weak ones. Each multiple event keeps at least a chosen pair with probability $1/81$, so the probability of a final multiple event is at most $81M$. Let $k$ maximize $d_i$. The conditional chance of no final mark is at most

$$
1-r_k\le4(d_k-1/2)^2
\le8(S-1/2)^2+8(\sum_{j\ne k}d_j)^2
\le8(S-1/2)^2+16T .
$$

The final step uses $d_j^2\le d_kd_j$ for the smaller terms. Averaging gives at most $242Z+192M$. This proves the bound.

## What happens to the interference?

In the exact case the only possible triples of step eigenvalues have one signed step. Apply the [55M word argument](oneorder-proof.md) using $V_i^{2s_i}$ with signed trit symbols here in place of the weak probabilities. Perfect decoding separates the two orientation sectors by the random offset and makes the arms equally weighted in each. The same reader then has the Fourier probabilities on **all integer step settings**. An incoherent diagonal mixture also passes the short count tests but has no phase-label information. The pattern experiment serves a separate purpose.

With rate seven in place of one, $e^{7i\pi/3}=e^{i\pi/3}$. All repeated operations agree, while at the independent half step on a single arm the return of a balanced three-arm wave is $(5+4\cos(k\pi/6))/9$ for rate $k$. This changes from 0.940456 to 0.170655. The [absolute cost](oneorder.md) cannot be inferred from the two short comparisons.

Dropping the joint comparisons fails. The equal mixture of the three unit vertices has weak marginal $1/12$ at each site. A mixture of the origin with probability $2/3$ and the triple $(1,1,1)$ with probability $1/3$ has the same marginals and always gives a wrong final count. Further, the vacuum has no pairs, and a split with $s_1+s_2=1/4$, $s_3=0$ passes the dark comparison alone.
