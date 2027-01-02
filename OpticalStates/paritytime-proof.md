# Why opposite times remove the hidden-label error

[Reader](paritytime.md) · [Literature](paritytime-protocol.md) · [Checks](paritytime-check.md)

## The two moment identities

Use the [one-step collector](slotphase-proof.md) on $M\ge3$ input slots and all $M+1$ exit times. Assign each delayed amplitude arriving in even slots sign $s$, each in odd slots sign $t$. Draw these independently and fairly for each pulse, independently of its state. Use vacuum auxiliary ports. The single-particle effects are

$$T_E=(I+sA)/4,\qquad T_O=(I+tB)/4.$$

$A$ joins adjacent input times whose common output is even, $B$ those whose common output is odd. Each has ones in both directions of the relevant edges and zero diagonal. Each input contributes one squared amplitude $1/4$ to each group, including the boundaries. The operators need not commute on one particle. They represent mutually exclusive output events compressed to the input.

Let $E,O$ denote the actual counts after independent efficiencies $\eta_E,\eta_O>0$, and $n$ the input occupation. With $\langle\cdot\rangle$ including the random settings,

$$\langle T_E\rangle=\langle T_O\rangle=I/4,\qquad
\langle T_E\otimes T_O\rangle=I\otimes I/16.$$

Indeed the nonconstant terms are proportional to $s,t,st$. Tensor with the identity on every hidden degree of freedom. Use the first identity on every particle and the second on every ordered pair of distinct particles. There is no self-pair because a detection cannot occur in both time classes. Thus for arbitrary quantum inputs with finite second moment,

$$F_1=\langle n\rangle=2\langle E/\eta_E+O/\eta_O\rangle,\qquad
F_2=\langle n(n-1)\rangle=16\langle EO\rangle/(\eta_E\eta_O).$$

The argument uses ordinary linear optical evolution and the number rule. Coherences between number sectors drop out. A coherent classical field with independent Poisson detection yields the same moment transformation for a Poisson mixture, with incoming $F_2$ the mean of the squared incident intensity in photon units. In that class $F_2\ge F_1^2$. Both example sources violate this inequality.

For $n\le2$, $P_2=F_2/2$, $P_1=F_1-F_2$, $P_0=1-F_1+F_2/2$. In general $F_1-F_2\le P_1$ since $n(2-n)$ is negative above two. This last bound is [known, Eq. (13)](https://arxiv.org/pdf/2002.05937#page=3). The task here is to access its premises through one interferometric exit. In [48O](onein-proof.md) the two mixtures have $F_1=.8$ and $F_2=1.6,1.2$ respectively.

## Minimality within this design

* A single total discards the distinction even if the setting is saved, by [48O's equality for every mask](onein-proof.md). If the product of two disjoint class counts is to be a **nonzero constant** on every two-particle input, both outputs of every basis time must have opposite colors. Test two in any one time. This forces alternation up to exchange on the line.
* For $M\ge3$ even and odd shared-output edges both exist. Allow arbitrary unit complex phases $u,v$ at one edge of each kind, in any correlated mask. To get the mean identity for all states their first moments vanish. The pair identity for arbitrary labels forces the mixed moments $\mathbb E(uv)$ and $\mathbb E(u\bar v)$ to vanish. To see necessity use a product of two copies of a one-particle wave supported on three consecutive times. Vary the two adjacent relative phases independently. The product of the two interference terms has Fourier modes at their sum and difference. Both coefficients must vanish. Hence $1,u,v,uv$ are orthonormal in the mask distribution, requiring at least four patterns. Our two signs attain four regardless of length. This minimality concerns this raw cross product and the mean, not every reconstruction scheme.
* Retaining all ends is essential. With a shared sign the extra term $A\otimes B$ survives. With three particles a repeated color is inevitable. The naive scaled third moment $64\langle E(E-1)O\rangle$ at unit efficiency retains a term from $A\otimes A\otimes I$. For three copies of the equal superposition of slots 1 and 2, $A$ has expectation one and $B$ zero. The estimate doubles the truth. This failure leaves open a combination of different triples.

## Limits

Equal slots are orthogonal modes with calibrated one-tick overlap and a common phase action across labels. A general time response or dispersion spoils the identities. There is no conditioning on a detected event. Unknown tails can make the variance of $EO$ unbounded even for finite $F_2$. The finite test below uses a bounded event on two **specified** preparations, not a precision guarantee on the moments of arbitrary bright sources.
