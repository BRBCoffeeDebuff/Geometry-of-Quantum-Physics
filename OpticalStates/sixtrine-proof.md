# A sharp six-preparation bound for any reader of the hemisphere record

[Reader](sixtrine.md) · [Checks](sixtrine-check.md) · [Literature and protocol](sixtrine-protocol.md)

### The two predictions

Let $n_1,n_2,n_3$ be equatorial Bloch unit vectors at 120 degrees, with sum zero. For each of the six ordered pairs take $x_{ij}=(n_i-n_j)/\sqrt3$. Use the score in the [reader version](sixtrine.md). The conventional analyzer has effects $F_k=(I+v n_k\cdot\sigma)/3$, $0\le v\le1$. They sum to identity. In input order $i,j,\ell$ the probabilities are

$$
\left(\frac{1+v\sqrt3/2}{3},\ \frac{1-v\sqrt3/2}{3},\ \frac13\right).
$$

Thus the mean score is $v\sqrt3/6$. At $v=1$ use a lossless three-output isometry with rows $\sqrt{2/3}\langle n_k|$, where $|n_k\rangle$ is the spinor of the corresponding Bloch direction. Completing it with one unused input gives a three-mode interferometer. A classical coherent wave has the same normalized intensities. One photon and the quantum probability law turn those into single-event probabilities. At lower visibility the calculation uses a uniform random replacement with probability $1-v$.

### An arbitrary classical response cannot do better

Let $u$ be the stored direction with the [cosine density](spherepair-proof.md). Write $t_k=n_k\cdot u$. With respect to uniform sphere probability the density on input $ij$ is $4(t_i-t_j)_+/\sqrt3$. At any fixed $u$, the contribution of reporting $i$ to the score, before the common factor $4/(6\sqrt3)$, is

$$
|t_j-t_\ell|-(t_j-t_i)_+-(t_\ell-t_i)_+ .
$$

The positive term adds the two orders of the pair excluding $i$. The negative terms count the two orders where $i$ was second. Sort the projections as $H\ge B\ge L$. Reporting either the highest or middle label gives $B-L$, and the lowest gives $-2(B-L)$. A stochastic response averages these three numbers. An invalid record scored −1 cannot improve the maximum. This argument requires no symmetry of the reader and no identification of separate binary answers.

Reflection gives $E(B-L)=E(H-L)/2$ under uniform sphere probability. Also $2(H-L)=\sum_{i<j}|t_i-t_j|$ and $E|u\cdot w|=\|w\|/2$. Each edge has length $\sqrt3$. Thus the maximum is

$$
\frac{4}{6\sqrt3}\frac{3\sqrt3}{8}=\frac14.
$$

The full ideal rates require $v\le\sqrt3/2$. Conversely at this boundary choose an unordered pair of labels uniformly and return the one with larger projection on $u$. The hemisphere rule at the pair difference gives probability $(1+x\cdot x_{ij})/2$ for $i$ on that branch. Averaging both branches containing $i$ gives $(1+(\sqrt3/2)x\cdot n_i)/3$ for **all** input directions $x$. Use additional unbiased reporting for smaller $v$. This is the [known projective mixture](sixtrine-protocol.md). The upper bound applies to every stochastic reader of this fixed record.

### What drops out

The score proof needs only six input laws and one receiver. It uses neither a fixed hidden dimension for the reader's private randomness nor a context-free response assigned to each quantum effect. Giving the reader the preparation tag allows it to sample the quantum probabilities directly. Keeping the full two-mode amplitude also changes the premise. No assumption about the cost of making, copying or erasing the point has been derived.
