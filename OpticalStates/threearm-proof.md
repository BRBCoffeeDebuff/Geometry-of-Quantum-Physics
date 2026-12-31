# 43T · A positive test for every wrong harmonic

[Guide](threearm.md) · [Screen and design](threearm-protocol.md) · [Checks](threearm-check.md)

## 1. Three controlled branches

For fixed input and apparatus write the [43R](oneport-proof.md) controlled unit vector on an $m$-torus as $\Psi(t)=\sum_k v_k e^{-ik\cdot t}$ in $L^2$. Put $p_k=\|v_k\|^2$ and $b=\sum_{k\notin\{e_i\}}p_k$. Neither a cutoff nor orthogonality of the vectors $v_k$ is needed.

For $m=2$ choose independent uniform $u,v$ in $[0,2\pi)$ and a uniform independent vector $t$ on the torus. Set $x=e^{-iu},y=e^{-iv}$ and $d=(u,v)$. Prepare $\Psi(t+jd)$ in coherent branch $j=0,1,2$ with path amplitudes $(1,\sqrt2,1)/2$. Use a fourth, empty input to the analyzer. One allowed output row is
$$
 (xy/2,\;-(x+y)/\sqrt8,\;1/2,\;(x-y)/\sqrt8).
$$
The row has norm one by the parallelogram identity and extends to a unitary. The output vector is
$$
 W=\tfrac14[xy\Psi(t)-(x+y)\Psi(t+d)+\Psi(t+2d)] .
$$
This is the familiar polynomial filter with two prescribed roots. The monitored probability or power fraction is $\|W\|^2$.

For $z=e^{-ik\cdot d}$, averaging over $t$ gives by Parseval
$$
 \mathbb E_t\|W\|^2=\sum_k p_k |(z-x)(z-y)|^2/16.
$$
For either permitted label this is a zero factor. Otherwise the four monomials in the numerator have distinct exponent vectors
$$
 (1,1),\quad k+(1,0),\quad k+(0,1),\quad 2k.
$$
The only possible additional collision would require $2k=(1,1)$, impossible on the integer lattice. They are orthogonal over the two random angles. Nonnegative summation gives
$$
 \boxed{D=\mathbb E\|W\|^2=b/4.} \tag{1}
$$
Thus [43S Eq. (1)](twomix-proof.md) gives $\eta/16\le\mathbb E_{a,U}D\le\eta/4$ for uniform inputs and the two bases. The proof assumes a coherent controlled vector on all branches. The same interpretation need not hold for separate channels with uncontrolled environment records.

**Why a third path?** Consider a universal dark output that combines just two prepared vectors using scalar coefficients independent of the device. To vanish on a linear isometry, it must already vanish with the identity. Nontrivial cancellation forces the two input vectors to be proportional, hence related by a global phase. Every device obeying the unit common character then cancels too. Randomizing cannot help an exactly dark reference, because its probability is nonnegative on every trial. This minimality is limited to one such scalar path comparison. It does not cover access to internal output coordinates, sequential calls or a higher-order measurement.

## 2. Many dials, still three preparations

Assign each dial independently to one of two groups with equal probabilities. Use increment $u$ throughout the first group and $v$ throughout the second. A uniform independent starting vector $t$ is still required. For any $k$ let $h$ be the pair of sums of its labels over the two groups. The same calculation gives conditional response $1/4$ if $h$ lies outside $(1,0),(0,1)$ and zero otherwise.

If the sum of the original labels differs from one, detection always has coefficient $1/4$. For sum one, a group sum outside $\{0,1\}$ is enough. If $|k_j|\ge2$, fixing all other assignments and toggling that index gives two sums differing by at least two, so at least half the assignments expose it. Otherwise the nonzero entries are $\pm1$ and their number $r$ is odd. For an exterior label $r\ge3$. Twice the first group sum minus one has the distribution of a sum of $r$ fair independent signs. The probability of $\pm1$ is $2\binom{r}{(r-1)/2}/2^r$, at most $3/4$ by the ratio of successive odd cases. Consequently
$$
 \boxed{ b/16\le D_{\rm grouped}\le b/4 .} \tag{2}
$$
The lower coefficient is attained by $(1,1,-1)$ and zero padding. The upper one applies for instance to a zero label. For the random bases of [43R](oneport-proof.md) this bounds $\eta$ by $16(1+2/m)$ times the mean monitored probability. The test detects unwanted labels. It does not read the identity of a port.

## 3. Imperfections

For two inputs suppose branch $j$ uses phases $t+jd+\delta_j$ with additive errors independent of the randomized angles, possibly correlated between branches. Keep the analyzer at the intended settings. Conditional on these errors each term in the polynomial for label $k$ merely acquires the corresponding factor $w_j=e^{-ik\cdot\delta_j}$. The four different exponents for any exterior $k$ stay orthogonal. Its mean response remains exactly $1/4$. For a permitted $k$ the two surviving pairs give
$$
 \frac{|w_0-w_1|^2+|w_1-w_2|^2}{16}\le\epsilon^2/2
$$
if each component of each error is at most $\epsilon$ radians in magnitude. This is a one-sided background, with $b/4\le D\le b/4+\epsilon^2/2$. The bound applies to additive angle offsets before the same preparation. It does not cover drift correlated with the settings, loss, nonunit visibility or a faulty recombiner.

In contrast, if the increments belong to a regular grid of size $L$, the harmonic $(L+1,-L)$ agrees with $(1,0)$ on each increment. A random origin alone cannot detect it. Averaging over a grid or rounding a requested continuous phase changes the hypothesis, even if the angular error is tiny. The measured probability is a bounded function of the actual settings in the ideal protocol. A total variation error $\tau$ in their **joint sampling law** therefore costs at most $\tau$ in mean probability. A purely discrete law has distance one from the continuous law. No resolution-free guarantee follows by assuming small rounding errors are independent.

A known finite bandwidth permits exact quadrature with a sufficiently fine common grid because the squared amplitude then has finite Fourier support. If the input components carry a known total character one, a common increment drops out of the intensity, so one increment can be set to zero. This simplification does not test the common character itself.
