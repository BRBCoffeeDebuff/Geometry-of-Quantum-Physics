# 32N · Full radiation action, with an all-angle sign check

[Reader's note](memory.md) · [Definitions](memory-proof.md) · [Exploratory status](memory-extension.md) · [Integer checker](memory_sky.py)

Use the **braked** motions. Write $g(u)$ for the dimensionless transverse electric waveform in one direction, $F(\nu)=\int g(u)e^{i\nu u}\,du$, $\mu=\cos\theta$, and $K=Q^2/(16\pi^2\epsilon_0c)$ with units of action for a charge $Q$. Each waveform has compact support, bounded variation and zero integral. The action per unit solid angle divided by $K$ is

$$
J=\frac1\pi\int_0^\infty |F(\nu)|^2\,\frac{d\nu}{\nu}
=-\frac1\pi\iint g(u)g(v)\log|u-v|\,du\,dv .
$$

To justify the identity, insert $e^{-\eta\nu}$, subtract 1 from the cosine under the double integral using zero mean, and integrate to obtain $-\tfrac12\log(1+(u-v)^2/\eta^2)$. The constant $\log\eta$ drops out. The remaining logarithm is dominated on the compact square by a constant plus $|\log|u-v||$ for $0<\eta<1$. This is integrable. The original spectrum is integrable at zero by $F=O(\nu)$ and at infinity by $F=O(1/\nu)$. The logarithm can use any common time unit. The argument does not assign finite total actions to the unbraked histories. See [Stodolsky on the photon number integral](https://arxiv.org/pdf/hep-th/0205313).

## A hand check from the side

At $\mu=0$, $g$ is the acceleration itself. Let the five start times be $s_i$ with increments $j_i=(1,1,1,1,-4)/10$. The last start is 12 for each history. For two unit rectangles integrate the log twice. With $H(d)=d^2\log|d|$ and $H(0)=0$,
$$
L(d)=\tfrac12[H(d+1)+H(d-1)-2H(d)]-\tfrac32,\qquad
J=-\frac1\pi\sum_{i,j}j_i j_j L(s_i-s_j).
$$
This gives $J_A=.228496618$, $J_B=.237628090$. The independent [frequency calculation](memory-full.csv) breaks the integral into periods of $2\pi$. Integer start times make the numerator of $\nu^2|F|^2$ periodic. Its bound $(2\sum |j_i|)^2$ gives an analytic bound on the excluded tail. The table uses twice that bound conservatively. This tail estimate does not include quadrature error on the retained cells. At 5,000 periods both numerical values agree with the log calculation within $7\times10^{-11}$.

## Why B wins everywhere

This extension was motivated by numerical integration **after** the original design. The following finite check proves the strict directionwise result independently of angular and spectral quadrature.

For motion $h$ equal to A or B and local ramp coordinate $r\in[0,1]$, write
$$
U^h_i(r)=s^h_i+r-\mu(X^h_i+v_i r+j_i r^2/2).
$$
Here $X_i^h=\sum_{l<i}j_l(s_i^h-s_l^h-1/2)$, and $v_i=(0,1,2,3,4)_i/10$ are the initial velocities of the five ramps. Let $D^h=U^h_i(r)-U^h_j(s)$ for $i>j$. Each lag is positive except at a possible touching endpoint of measure zero. Identical-ramp integrals in the two histories cancel because only their absolute time origins differ. The other terms give
$$
J_B-J_A=\frac{2(1-\mu^2)}{\pi}\,S(\mu),
\quad S(\mu)=\sum_{i>j}\int_0^1\int_0^1
\frac{j_i j_j\,\log(D^A/D^B)}{[1-\mu(v_i+j_i r)]^2[1-\mu(v_j+j_j s)]^2}\,dr\,ds .
$$

The important simplification is that $D^A-D^B$ is independent of $r,s$. The five retarded shifts A minus B are $0,-2+.2\mu,2-.6\mu,0,0$. Thus each log is zero or has a known fixed sign on the entire sky. A touching endpoint occurs in a **positive** term.

[Run the integer checker](memory_sky.py) from the repository root with Python 3.12 and the dependencies in the [replay instructions](README.md#replay). The function named certificate uses integers for all decisions. It proves lower bounds as follows.

1. Divide each ramp into $n$ equal intervals and $[-1,1]$ into $2m$ equal intervals. Retarded lags increase with the later local time, decrease with the earlier local time and decrease with $\mu$, because the charge never goes backward. Thus their extrema occur at specified corners. The Doppler factors $1-\mu\beta$ are positive and bilinear, so their extrema also occur at corners. Multiplication by $20n^2m$ clears all denominators in the lags.
2. Let $w=|D^A-D^B|$, $g=\min(D^A,D^B)$. The absolute log is $\log(1+w/g)$. For a positive summand use the *least* shift and *largest* shorter lag, with largest Doppler denominators. For a negative summand use the opposite bounds and subtract the upper estimate. A positive logarithmic singularity needs no upper bound. The integer assertions check the required denominators.
3. Set $y=w/(2g+w)$. Enclose it between adjacent multiples of $1/4096$. Use monotonicity of $2\operatorname{atanh}y$, the odd series up through $y^{13}$ and the remainder upper bound $2y^{15}/[15(1-y^2)]$. The lookup table floors each term in units of $10^{-8}$ and adds eight such units on the upper side to cover seven floors and the tail floor. Integer floor division rounds each signed lower contribution downward.
4. Sum the lower estimates and divide by the scale, by 100 for the increments, and by $n^2$ for the cell areas. Integrate each resulting bin bound against the exact weight $4(1-\mu^2)$ to include the azimuth. Only the display of decimal approximations and the separate numerical estimate use floating point.

The [certificate](memory-certificate.csv) preserves the failed coarse discretization, which leaves five angular bins unresolved. With $n=m=32$ the smallest lower bound on $S$ is $54908242609/10240000000000>0$. Consequently B has strictly greater action on every nonzero solid angle. The full-sky difference divided by $K$ is at least
$$
71197613173895496/1006632960000000000 > .07072 .
$$
[Ordinary quadrature](memory-sky.csv) estimates .08384449. The estimate is not the certified lower bound. No angular samples have been treated as independent trials. This statement is conditional on the specified classical trajectories and free propagation. The same ordering applies to the mean emitted photon numbers for the corresponding prescribed-current coherent states.
