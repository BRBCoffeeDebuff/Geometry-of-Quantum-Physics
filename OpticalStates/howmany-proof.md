# A sharp zero-count threshold and an obstruction for fixed passive optics

[Reader](howmany.md) · [Checks](howmany-check.md) · [Literature and protocol](howmany-protocol.md)

## Two ways to encode the circle

Use a reference mode $R$, orthogonal signal modes $H,V$ and unit vectors
$$v_{\rm real}(\theta)=\frac{R+H\cos\theta+V\sin\theta}{\sqrt2},
\qquad
v_{\rm phase}(\theta)=\frac{R+e^{i\theta}H}{\sqrt2}.$$
Choose one of $m\ge1$ distinct axes modulo $\pi$ with positive weights. Send either $\theta_i$ or $\theta_i+\pi$ with equal chance. These endpoints are orthogonal. Send $k$ photons in that same normalized mode, represented by $v(\theta)^{\otimes k}$ in the symmetric subspace. Require a classical record before disclosing $i$. Allow arbitrary quantum measurements initially.

**The minimum count giving perfect answers is $\lceil m/2\rceil$ for the real plane and $m$ for the phase mode.** In these ideal fixed-count states the total excess energy is $k\hbar\omega$, including the reference component. No probability of vacuum or losses has been hidden.

## Necessity

Coarsen all records to the finite sign lists. Any positive effect for a list must annihilate every input carrying a wrong sign for that list. This follows from nonnegative probabilities and zero average error. Some rank-one component of some effect has nonzero response on an input by completeness. Its amplitude as a function of $z=e^{i\theta}$ is a Laurent polynomial of powers $-k,\ldots,k$ for the real plane and an ordinary polynomial of degree at most $k$ for a single phase mode. Multiply the former by $z^k$. The resulting nonzero polynomial must vanish at one distinct point per axis. Its degree bounds $m$ by $2k$ or $k$. Duplicate axes need only one answer with relabeling. No finite count can cover the entire circle exactly.

## Sufficiency

For a single named axis measure its two orthogonal endpoints, completing the measurement on the unused space. For two real axes $u,v$ at angle difference $\Delta$ the two-sign distribution $q_{st}=(1+st\cos\Delta)/4$ realizes their Gram matrix. By [50X](signspace-proof.md) a single-photon measurement gives the correct sign for either possible axis. Explicitly in their plane choose $x_{st}$ with $u\cdot x_{st}=s,v\cdot x_{st}=t$. Use rows $\sqrt{q_{st}}(R+x_{st})^T$. The weighted first moment of $x$ vanishes, and its second moment equals identity by the two projections. Each row annihilates the two wrong endpoints.

Group real axes in pairs with a possible singleton. Assign one copy per group. For a phase mode use singletons. With separately prepared time slots the measurements act independently, and only the relevant group's record matters. With $k$ photons in one mode, the isometric identification of the Fock sector with the symmetric tensor subspace lets us compress the product measurement to that subspace. The compressed effects sum to its identity and preserve the same probabilities. This proves unrestricted attainability. It does **not** supply a passive deterministic device for routing identical photons into labeled slots.

## Passive obstruction with a quantitative margin

Restrict to a fixed passive mode unitary with vacuum auxiliaries followed by number detection, no adaptivity. Given a symbol, occupations have the multinomial law of $k$ independent draws from the one-photon output probabilities. Giving the entire ordered sample can only help. Let $p_i^\pm$ denote the two one-photon port laws on axis $i$ and $e_i=\sum_j\min(p_i^+(j),p_i^-(j))/2$. For product samples the minimum of the two likelihood products dominates the product of pointwise minima. The binary error on this axis is at least $(2e_i)^k/2$. Averaging and applying Jensen for $k\ge1$ gives
$$P_{\rm error}^{\rm fixed}(k)\ \ge\ \tfrac12(2e_*)^k,$$
where $e_*$ is the best one-photon average error for this list over **all** measurements. This remains valid with arbitrarily many ports, classical random choice of a fixed network per launch or coarse counters. Once the one-photon threshold fails, compactness of the finite sign-list measurement set gives $e_*>0$. A fixed passive measurement therefore fails for every finite $k$ in that case. A time-dependent network addressing separate prepared photons changes the premise.

The shorter conventional computation is the same symmetric tensor expansion and binary likelihood test. The geometric simplification is the zero count, which also removes any need for equal angle spacing. These statements assume the state and number law and give no independent derivation of quantization.
