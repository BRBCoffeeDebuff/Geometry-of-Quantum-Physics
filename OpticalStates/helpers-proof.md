# 41P · Local target with unrestricted final auxiliary state

[Overview](helpers.md) · [Comparison](helpers-protocol.md) · [Checks](helpers-check.md)

## Domain

Extend [41O](detour-proof.md) by $h$ auxiliary fermion modes and hold total number $N=3+k$ fixed, $0\le k\le h$. The rank-one target on the six selected orbitals is still $W$. No final measurement of the other modes is required. Start with any global Slater determinant $D$ and call its occupied one-body projector $P$. Let $Q$ project on the many-body states with at least three particles in $P^\perp$. The available Hamiltonians and the charged spectral half-width are defined on the **whole** $N$-particle sector.

For each pure successful state $\chi=W\otimes\eta$ with $\eta$ any normalized $k$-particle state, set $A=|\langle D|\chi\rangle|$ and $B=\|Q\chi\|$. We prove $A^2-B^2\le1/3$. Tensor notation uses a fixed ordering with the six local orbitals first. A pure local marginal forces this factorization for an exact pure output. A statistical mixture cannot reach probability one unless its components do so almost surely.

## The count forces a preferred configuration

Diagonalize the local compression of $P$. Write its eigenvalues as $\lambda_i$ and its orthonormal orbitals as $e_i$. In this basis the reduced initial occupations are independent Bernoulli variables ([Klich and Peschel](helpers-protocol.md)). For local configurations $J$ write $p_J$ for their probabilities and $w_J$ for the amplitudes of $W$. With $p=\sum_{|J|=3}p_J$,

$$
 A^2\le\sum_{|J|=3}p_J |w_J|^2\le(4/9)p .
$$

The first inequality allows every final auxiliary state in the target projection. The second uses the known maximum free overlap. If $p\le3/4$ this suffices.

Suppose $p>3/4$. Odd local number has probability at least $p$. The mean parity $\prod_i(1-2\lambda_i)$ is therefore at most $1-2p<0$. In the most probable configuration $J_*$ each mode with $\lambda_i>1/2$ is occupied. Its probability obeys

$$
 p_*=\prod_i\max(\lambda_i,1-\lambda_i)\ge\sqrt{2p-1},
$$

since $\max(x,1-x)^2\ge|1-2x|$. Thus $p_*+p>1$ and $J_*$ must have three particles. Also

$$
 p-p_*\le p-\sqrt{2p-1}
 =\frac{(1-p)^2}{p+\sqrt{2p-1}}\le (1-p)/3 .
$$

## A part of the final amplitude cannot hide

Put $J'=J_*^c$ within the six modes. For $i\in J'$ define global one-body orbitals $f_i=(I-P)e_i/\sqrt{1-\lambda_i}$. These three orbitals are orthonormal in $P^\perp$. Each has local component $\sqrt{1-\lambda_i}\,e_i$. Their simultaneous occupation implies membership in $Q$. Annihilate these three modes in $\chi$ and keep the part with zero remaining local particles. It can arise **only** from annihilating three local particles. Its squared norm therefore gives

$$
 B^2\ \ge\ |w_{J'}|^2\prod_{i\in J'}(1-\lambda_i)
 \ \ge\ p_* |w_{J'}|^2.
$$

This projection avoids any assumption about auxiliary phases or factorization of $\eta$ into orbitals. Apply the [six-orbital inequality](detour-proof.md) to the determinant occupying $J_*$,

$$
 A^2-B^2\le p_*(|w_{J_*}|^2-|w_{J'}|^2)+(p-p_*)
 \le p_*/3+(1-p)/3\le1/3.
$$

## The same exact minimum

Along the evolution let $a=|\langle D|\psi\rangle|$, $b=\|Q\psi\|$, $d=\arccos a$. A one- or two-body generator cannot connect $D$ to the range of $Q$. Internal evolution within that range leaves its norm unchanged. Both derivatives still arise from projecting the action of the centered generator on the remaining component. Thus $(a')^2+(b')^2\le1-a^2-b^2$. The proof in [41O](detour-proof.md) carries through with $b$ a subspace norm and yields $T\ge U=\arccos(1/\sqrt3)$.

For attainment, use the original exchange with a spectator determinant. Check its spectral width on all local sectors because other local numbers are now possible. With three singly occupied pairs it has norm one. With two, at most one edge of the exchange is active, of magnitude $1/\sqrt2$. With fewer it vanishes. The full sector contains the original eigenvalues $\pm1$ and no larger magnitude. This attains $U$ exactly.

## An input-independent bound for imperfect success

For $T\le U$ the [speed estimate](detour-proof.md) gives $T^2-d^2\ge K_T b^2$ with $K_T>3$ for $T>0$. The derivative magnitude of $\cos^2\sqrt{x}$ on $0\le x\le U^2$ is at least $\sin(2U)/(2U)>1/3$. Hence $a^2-b^2\ge\cos^2 T$, also true at zero.

Use the mathematical effect $E=(I+|D\rangle\langle D|-Q)/2$. Its expectation on the reached state is at least $(1+\cos^2 T)/2$ and on any successful target at most $2/3$. For two pure states with effect probabilities $u,v$, splitting the inner product using $E$ and $I-E$ gives modulus at most $\sqrt{uv}+\sqrt{(1-u)(1-v)}$. This is largest at the nearest permitted probabilities. Choose $\chi$ along the normalized projection of the reached state onto the successful subspace. The resulting local success probability is bounded by

$$
 F_{\rm local}\le\cos^2\!\left[\frac{\arccos(1/3)-\arccos(\cos^2 T)}{2}\right].
$$

A zero projection satisfies the bound directly. It is uniform over initial determinants, so it also holds for classical mixtures. It is loose at zero where the earlier $4/9$ limit is stronger. The auxiliary effect $E$ need never be measured. The laboratory test measures just the target projector.
