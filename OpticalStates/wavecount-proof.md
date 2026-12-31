# 41B · A sharp linear readout bound for a minimum pulse

[Reader](wavecount.md) · [References and protocol](wavecount-protocol.md) · [Reproduction](wavecount-check.md)

## 1. Class of measurement

Use [41A](onepole-proof.md) with full global distinction, $p=1$, and minimum harmonic cost, $S=1$. The observable is the total number in selected modes of the **diagonal** neutral density currents of a fixed orthonormal channel basis. One may choose that basis before the trial, freely mix the resulting bosonic modes by number-preserving linear optics with ancillary vacuum, and discard any subset of outputs. This includes attenuation. It excludes adding coherent light, conditioning on charge, nonlinear transformations, heralding and a device reporting one for every positive count.

Define the measurement first on frequencies bounded away from zero, or on a finite set of such wave packets. The ceilings hold under limits of these count probabilities. This avoids assigning a finite Fock vector of the neutral vacuum representation to an infrared-divergent coherent cloud. A mode filter mixing different frequencies may need a time reference and work even if its number transformation is unitary.

Set the pulse center to zero. Let $u,v\in\mathbb C^m$ be its particle and vacancy directions after the channel choice, normalized with $v^\dagger u=0$. In positive particle and positive hole energies $l,r$ measured as angular frequencies, the pair wave on channels $i,j$ is, up to constant phases common to the clock,
$$
 u_i\bar v_j\ 2\tau e^{-\tau(l+r)} .
$$
This follows by Fourier transforming the two adjacent chart functions in 41A. Each orbital has squared spectral density $2\tau e^{-2\tau l}$ on the appropriate side. The time width is $\tau$. The count conversion below uses no rotor clock or fitted transfer time.

## 2. Which interference survives?

Diagonal current measurements commute with each channel's net charge. Each ordered pair $i\ne j$ has its own charge vector $e_i-e_j$. All terms $i=j$ have charge zero and **remain coherent with one another**. Set $c_i=u_i\bar v_i$ and $w=\|c\|^2$.

* In the zero-charge sector the pair amplitude depends only on the total $k=l+r$. The current isometry of [40U](octaves-proof.md) is exactly the normalized constant vector on $0<l<k$ at fixed $k$. Thus this component is one quantum of amplitude $c_i\,2\tau\sqrt k\,e^{-\tau k}$. Its total squared norm is $w$. It has no total-density component since $\sum c_i=0$.
* In sector $i\ne j$, the two orbitals are independent displacements of their respective filled edges. The state is an eigenstate of each positive-frequency density annihilator at $k$ with amplitude $(e_i-e_j)e^{-\tau k}/\sqrt k$. To verify this, the current lowers a particle momentum or moves a vacancy toward the edge. Shifting the exponential by $k$ multiplies it by $e^{-\tau k}$. The vacancy commutator has opposite sign. There is no recombination term between different channels. This is the [standard coherent-state result](../Receivers/ripples-protocol.md), also obtained by taking the spacing to zero in [32P](../Receivers/ripples-proof.md). The eigenvalue statement holds after smearing away from zero. The weight of this sector is $|u_i|^2|v_j|^2$.

Put $x=2\tau k$ and use the unitary change of variables to measure amplitudes in $dx$. The normalized neutral shape is $g(x)=\sqrt x\,e^{-x/2}$. The coherent displacement is $(e_i-e_j)e^{-x/2}/\sqrt x$. Both sectors have mean energy $\hbar/\tau$, since their spectral energy integrals have dimensionless moments $\int x^2e^{-x}dx=2$ and $\int 2e^{-x}dx=2$ on the positive axis. The second number density diverges logarithmically near zero. Energy and number cannot be interchanged.

## 3. A ceiling for any number of channels

Write the linear transmission into measured modes as a contraction $T$. Each coherent sector gives Poisson counts with mean $\mu_{ij}=\|T[(e_i-e_j)e^{-x/2}/\sqrt x]\|^2$. The unconditional probability is
$$
 P_1=\|T(cg)\|^2+
 \sum_{i\ne j}|u_i|^2|v_j|^2\,\mu_{ij}e^{-\mu_{ij}}
 \le w+(1-w)/e .
$$
If the mean diverges on increasing bands the Poisson single term goes to zero. To bound $w$, put $s_i=|u_i|^2+|v_i|^2$. These are diagonal entries of a rank-two orthogonal projection. They lie in $[0,1]$ and sum to two. Hence
$$
 w\le\frac14\sum_i s_i^2\le\frac12,\qquad
 P_1\le\frac{1+e^{-1}}2 .
$$
Two equal-magnitude perpendicular columns on two coordinates attain $w=1/2$. Conditioning on net-zero charge in all channels would retain only the first component. At full collection that subensemble can give one with certainty at the cost of discarding at least half of all trials.

## 4. Why the ceiling is sharp as a supremum

Use $u=(1,1)/\sqrt2$ and $v=(1,-1)/\sqrt2$. The one-quantum and both coherent sectors live along the same normalized channel difference, with coherent signs opposite. On $x\ge a>0$ let $g_a$ be the truncated $g$ and $h_a=\sqrt{2/x}\,e^{-x/2}$ there, zero elsewhere. Direct integration gives
$$
 G=\|g_a\|^2=(1+a)e^{-a},\quad
 J=\langle g_a,h_a\rangle=\sqrt2 e^{-a},\quad
 H=\|h_a\|^2=2E_1(a),\qquad E_1(a)=\int_a^\infty e^{-x}\frac{dx}{x}.
$$
Take unit vector $e=g_a/\sqrt G$ and unit vector $f$ along the component of $h_a$ orthogonal to $e$. Then $h_a=s e+t f$ with $s=J/\sqrt G\to\sqrt2$ and $t=\sqrt{H-s^2}\to\infty$. For small $a$, project onto the single mode $\cos\beta\,e-\sin\beta\,f$ with $s\cos\beta-t\sin\beta=1$. A solution in $(0,\pi/2)$ exists by monotonicity and tends to zero since $t\sin\beta\le s-1$. Both coherent means are exactly one, while the neutral capture $G\cos^2\beta$ tends to one. Thus the ceiling is a supremum. For any positive lower cutoff some neutral weight is missing. Access to extremely low frequencies is a severe resource cost. A mathematical limit here is no proposed finite device.

## 5. Two channels and a stationary filter

In two dimensions $c$ is proportional to $(1,-1)$ and both coherent displacements are along this same vector. Any frequency-diagonal transmission into any set of ports therefore reduces to its transmitted power $0\le D(x)\le1$ on this direction. Put
$$
 s=\int_0^\infty D(x)x e^{-x}dx,\qquad
 \mu=2\int_0^\infty D(x)e^{-x}dx/x .
$$
Then $P_1=w s+(1-w)\mu e^{-\mu}$. For fixed finite positive $\mu$ a sharp high pass $D_*=\mathbf1_{x\ge a}$ with the same $\mu$ maximizes $s$. Integrate $(D_*-D)(x^2-a^2)e^{-x}/x\ge0$ and use equality of the means. The extremes of zero and infinite mean give no improvement. This optimization is over transmissions including ideal sharp filters, with no guarantee of exact causal realization.

For a fixed filter the endpoints $w=0,1/2$ suffice by linearity. The first gives at most $1/e$. At $w=1/2$ the objective is
$$
 F(a)=\tfrac12[(1+a)e^{-a}+\mu e^{-\mu}],\qquad \mu=2E_1(a).
$$
Its derivative has the sign of $2(\mu-1)e^{-\mu}-a^2$. For $\mu\le1$ this is negative. For $\mu>1$ the ratio $2(\mu-1)e^{-\mu}/a^2$ decreases strictly, since its logarithmic derivative with respect to $\log a$ is $-2-2e^{-a}(2-\mu)/(\mu-1)<0$. The ratio starts at infinity since $\mu=-2\log a+O(1)$ at zero and goes to zero as $\mu\downarrow1$. The unique maximum exceeds $1/2$, the limit at zero. Numerical evaluation gives $a\simeq.42085909$ and $P_1\simeq.64194063$. The equation, uniqueness and reduction to a high pass are analytic. Decimal values are numerical estimates. With more channels the universal ceiling remains valid. This two-channel stationarity proof uses collinearity and gives no optimum for general multi-channel stationary transmission.

## 6. Limits of the result

An ideal integer charge record, a neutral boson number, a click and a stored action are four distinct observables. A direct operation on the whole one-pair subspace could map a known complete input vector to one stored excitation, with a suitable energy supply and charge sink. A receiver coupling to the charged off-diagonal fields is outside the diagonal-wave model. An ordinary single bosonic input can pass through a lossless receiver with exactly one count. These comparisons show where the failure resides. The bound neither restricts general quantum sources nor gives an alternative to their probabilities.
