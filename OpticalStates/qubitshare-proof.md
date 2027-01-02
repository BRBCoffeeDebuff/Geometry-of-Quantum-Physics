# Exact quantum fraction for the two rotated readouts

[Reader](qubitshare.md) · [Prior formulations](qubitshare-protocol.md) · [Reproduction](qubitshare-check.md)

## Claim and domain

For $j=0,1$, use the [49U effects](sixrays-proof.md) with six directions at angles $k\pi/3+j\pi/6$. A directional effect is $r(I+v n\cdot\sigma)/6$ with $0\le r,v\le1$. The remaining effect $(1-r)I$ can be randomly split into the prescribed scalar records. The ideal three-output channel has $r=15/16$, $v=1$. Visibility acts in the target after the input is supplied. Partial records are merged into a blank if simulating additional erasure.

A quantum instrument on one unknown input qubit, before the setting choice, produces a classical label and optionally a quantum register. Nothing else may convey input information across the cut. Count any branch retaining dimension greater than one. Require the exact effects on the input disk. Allow arbitrary decoding in one place. Put $c=\cos(\pi/12)$ and $d=1-c$.

**Result.** The optimal forwarded fraction on the maximally mixed input, the minimum worst-input fraction and the minimum preset probability of retaining a qubit are all

$$q_*=\max\{0,\,2r-1-r(1-v)/d\}.$$

For qubit inputs, these costs are related to the known compression programs in [Cope and Uola, Eqs. 12–14](https://arxiv.org/pdf/2207.05722#page=7). The preset probability is the incompatibility weight. Equality with the other optima is specific to the argument here. The maximally mixed cost also averages over any source ensemble with that mean.

## Lower bound including decisions made on the input

Use the four diagonal probes of [49V](unanimous-check.md) with equal probabilities and a fair choice. For a directional answer score $2u\cdot n-(2c-1)$ and otherwise zero. The target mean is $r(v-2c+1)$ by the second moment of the probes. On a branch with a classical message only, generate both hypothetical answers from that message. A parent effect $p(I+h\cdot\sigma)$ has $|h|\le1$ and contributes at most $pd$. This follows from the [49U angle bound](sixrays-proof.md) with zero, one or two directional answers. It does not require a branch of input-independent probability.

For a retained branch, each later directional effect pulled back to the input has the same positive form and contributes at most $p[1-(2c-1)]=2pd$ for the chosen arrangement. The effect masses for that setting sum to the branch probability on $I/2$. Thus with total retained fraction $q$ the mean score cannot exceed $(1-q)d+2qd$. Rearranging gives the claim as a lower bound on $q$, hence on any worst-case or preset cost. The argument also applies to continuous instrument outcomes by integrating against the mixed-state probability measure.

## Attainment

When $q_*=0$, use the [49U positive joint measurement](sixrays-proof.md). For $0<q_*<1$ choose a preset coin with that probability. If retained, measure the requested sharp hexagon after the choice with no blank. On the other launches the required classical residual has directional rate and signed amplitude
$$r'=(r-q_*)/(1-q_*),\qquad A'=(rv-q_*)/(1-q_*).$$
Because $q_*\le 2r-1$, $1/2\le r'\le1$. Substitution gives $A'=r'-(2r'-1)d$. This is exactly the attainable parent of 49U. The two pieces sum to the desired effects with all scalar patterns restored by private sampling. For $q_*=1$ simply keep every input.

The early guess at perfect visibility saturates the support restriction. With identical settings the fraction is zero for every visibility, since measuring once and saving the answer suffices. The angular separation matters. This argument places no bound in seconds, joules or units of action.
