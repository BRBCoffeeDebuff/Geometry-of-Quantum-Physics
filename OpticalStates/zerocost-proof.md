# The variational problem with a free common shift

[Reader](zerocost.md) · [Checks](zerocost-check.md) · [Literature and protocol](zerocost-protocol.md)

Let the input be supported on $Q_1-Q_2=2$ and assume the passive cover representation of [52R](spinread-proof.md). The question is a minimum over allowed preparations **and** sectors. A particular apparatus need not contain every sector. Let $h=(Q_1+Q_2)/2$ be the central label. Mixtures or continuous central spectra are allowed.

### What the surface costs

For a component of order $q$ write the lifted history as $e^{iq\theta}$. Allow the same phase multiplier $e^{2\pi iq}$ when going around the seam at every radius. Setting $y=-\log r$ turns the punctured unit disk into a half-cylinder. For the boundary component of unit amplitude the squared-gradient energy, with angular average and no factor one half, minimizes
$$\int_0^\infty(|u'(y)|^2+q^2|u(y)|^2)dy,\qquad u(0)=1.$$
Completing the square gives minimum $|q|$ at $u=e^{-|q|y}$. For $q\ne0$ finite energy gives a sequence tending to zero at infinity, sufficient for the integration by parts. For $q=0$ use a constant. Other angular harmonics with the same seam are orthogonal and cannot decrease the energy. This is the [twisted disk spectrum](zerocost-protocol.md). Apply spectral decomposition fibre by fibre, including the seam operator for a mixture, and integrate the nonnegative contributions. This prices the **vector** history by $\langle |Q_i|\rangle$. Imposing a single-valued vector at the outset would already restrict orders. The disk is a mathematical extension of the phase trace.

### The two-path decision

A spin block containing magnetic weight one has integer $j\ge1$. After uniform relative rotation the magnetic label $l$ is uniform on $-j,\ldots,j$. The two orders are $h+l,h-l$. Hence the sum of the two averaged surface energies is
$$E_j(h)=\frac{2}{2j+1}\sum_{l=-j}^j\max(|h|,|l|)\ge \frac{2j(j+1)}{2j+1}.$$
The zero-weight term forces $h=0$ for equality. The right side increases strictly with $j$. The global minimum $4/3$ therefore selects $j=1,h=0$, the representation $\det^{-1}\otimes\mathrm{Sym}^2$ with input $(1,-1)$. This is already a genuine integer representation. Neither a fractional seam nor an unbounded spin was needed to defeat the ordinary pair. Pure and mixed states obey the same bound by integration.

At the ordinary $j=h=1$ the energy is 2. Requiring nonnegative orders throughout the orbit forces $h\ge j$ on every component because the magnetic distribution is uniform after averaging. The cost becomes $2h$ and the minimum selects exactly $j=h=1$. Merely requiring nonnegative total leaves the failed minimum untouched. For any other mixing law centering still weakly minimizes at each fixed spin by the pointwise maximum formula. With no mixing the two examples tie, since then $l=1$ always.
