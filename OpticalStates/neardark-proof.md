# A certificate two parts per million from the original source

[Reader](neardark.md) · [Screen](neardark-protocol.md) · [Check](neardark-check.md)

## Exact construction

The scope is the fixed phase-zero preparation of [49C](phaseprice-proof.md), with any independent equatorial analyzer choices. With probability $1-v$ replace the whole three-qubit output by $I/8$. Use the forms $F_k$ and the local response $L_j$ of [49G](switches-proof.md), including the factor $v$ once per nonempty subset. The required coefficient of an ordered tuple of base labels is $F_k(d_{i_1},\ldots,d_{i_k})$. It is the expectation of the product of the signs of the instructions on the selected sites, times the indicator of that tuple of labels. Empty coefficient one. All equations are symmetric in sites, so we may permute the shared list at random.

Take $v=499999/500000$. The [24 half-angle tangents](neardark-nodes.csv) define unit vectors $((1-t^2),2t)/(1+t^2)$ and opposite copies. Resolve $e(\phi)$ using 49G with $d_i$ equal to half the integrated sine hat times that node's unit vector. All these vectors are rational. Each [ticket](neardark-rules.csv) of charge $q$ has unconditional probability $q/10^{14}$. Randomly permute its three entries, counting ties with multiplicity. Entries 0 through 23 mean the positive instruction at that node, entries 24 through 47 mean its opposite. Each site uses its own independent sample of the corresponding private angle.

These tickets deliberately leave probability unassigned. Calculate the signed coefficient they supply at each nonempty tuple by summing over six permutations. For an unordered tuple $I$ of length $k$ with multiplicities $m_i$, write $E_I$ for the target coefficient minus that supplied for **one** order of $I$. The following probability exactly repairs the error for every permutation of this tuple.

$$
p_I=|E_I|\frac{6}{(3-k)!\prod_i m_i!}.
$$

Pad the labels with $3-k$ blanks, then permute uniformly. Each blank outputs a fair independent sign. Pick the signs for the active instructions uniformly subject to product $\operatorname{sgn} E_I$, before choosing settings. Zero errors need no repairs. Every proper nonempty subproduct on the active sites averages to zero. A moment containing a blank also vanishes. For the intended subset and order, the chance of the necessary allocation is $(3-k)!\prod_i m_i!/6$. This proves the formula even when all labels agree or only one site is active.

The exact integer [budget](neardark-budget.csv) leaves 43,771,427 units after the 2,882 tickets. Rounding **each** repair cost up to the next integer unit bounds their total by 564,468. Use the exact costs and give all remaining probability to three independent fair signs. All 2,924 distinct nonempty equations then hold. The finite law can be checked using rational arithmetic without any optimization. By multilinearity and binary moment inversion this proves equality of all eight outcome probabilities over the continuum. Further uniform dilution follows by convexity.

## An independent convergence guarantee

Consider the supremum $v_*$ over **all** setting-independent joint laws of three switching directions. A response at a fixed direction is the sign of the cosine with opposite values at the two ties, with one consistent half-open convention. A private fair tie is also possible. This class includes the construction just given after sampling the private directions.

For $n\ge2$, put $e_j=e(j\pi/n)$ for $0\le j<n$ and $\alpha=\pi/(2n)$. Use the same finite signed-label equations with two choices of coefficients.

* $v_n$ uses $d_j=\sin(\alpha)e_j$.
* $w_n$ uses $d_j=\tan(\alpha)e_j$.

Take maxima capped at 1. Set $r=\sec\alpha$ and $a=1/(1+(r-1)(1+r)^2)$. Then

$$
a v_n\le w_n\le v_*\le v_n.
$$

For the upper bound, consider only the $n$ analyzer dials whose switching boundaries are the edges of the cells of half-width $\alpha$ centered on the $e_j$ modulo $\pi$. A fixed hidden direction gives one of the signed cell instructions on all these dials. At a boundary either neighboring cell handles a tie. The sign matrix on these settings and cells is invertible. Subtract adjacent rows, including the negative of the first after the last. Each difference isolates one cell with coefficient $\pm 2$. In the reconstruction integral of 49G, integrating the unit vector over each cell and combining antipodes now yields exactly $\sin(\alpha)e_j$. Invert the sign matrix in every measured variable. This fixes the signed coefficients at the grid values, including for all lower moments. Hence the finite feasibility problem is necessary. The lower bound $w_n$ follows from the positive sine hats.

To convert a feasible first law into the second, independently draw three correlated flips $u_i\in\{-1,+1\}$ with probabilities

$$
\frac{1-a+a\prod_{i=1}^3(1+r u_i)}{8}.
$$

They sum to one. The smallest product occurs at one minus sign, so all weights are nonnegative. Every nonempty $k$-site product has expectation $a r^k$. Multiply each instruction by its flip. This changes $d_j$ by the factor $r$ and the visibility by $a$, as claimed. Thus the bracket width is at most $1-a=O(n^{-2})$ regardless of whether feasibility reaches one. The [uniform computations](neardark-grid.csv) report uncapped optimizations to show numerical slack. Values above one must be capped for physical use.

## Why a maximum exists

A weak limit of probability laws need not preserve an individual discontinuous sign response. Instead take a sequence approaching $v_*$ and a weakly convergent subsequence on the compact three-torus. For every subset, take its marginal, then its odd part in **each** angle by half the difference with its antipodal translate. These linear operations preserve weak convergence. The odd parts are prescribed uniquely by the measured functions, since convolution with the sign of cosine is invertible on every odd Fourier coefficient. Equivalently, use the signed densities in [49G](switches-proof.md). They depend linearly on visibility. Fourier uniqueness of finite measures gives the prescribed odd parts at the limit as measures. A product of bounded odd responses integrates against the odd part exactly, including at any atoms. Thus the limit law realizes $v_*$ at every setting.

The bracket is a convergent method for finding the optimum in this subclass. It says nothing about the rate of convergence of the **adaptive** sequence or whether $v_*=1$. The proved interval here is $[0.999998,1]$. An infinite shared law at one is still possible. A finite one is excluded by [49F](localdial-proof.md).
