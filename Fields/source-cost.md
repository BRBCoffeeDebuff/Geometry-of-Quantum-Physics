# 26C · The photon price of nearly optimal loading

[The experiment and its geometry](source.md) · [Prior work and protocol](source-protocol.md) · [Numerical check](source_cost.py)

## A very long, very weak correction

The early pulse that best fills the oscillator generally leaves an imbalance in the voltage integral. Spread an opposite correction over ten times as long and it costs only a tenth as much energy for the same area. This makes almost perfect imitation of the best pulse look cheap. A slow oscillation carries little energy per photon, however. A meter that counts only rapid oscillations misses the rising cost.

For the example in [the loading note](source.md), fix the total incident energy to that of one photon at resonance. This is an energy normalization for coherent light. The incident state can contain zero, one or several photons. The table refers to the simple construction below. The lower bound applies to **all** qualifying waveforms in the stated model.

| Relative shortfall from the free optimum | Correction length in $1/\Omega$ | Proved lower bound on mean count | Constructed mean count | Count above $0.01\Omega$ |
|---:|---:|---:|---:|---:|
| 1% | 95.10 | 0.462 | 1.710 | 1.676 |
| 0.01% | 9,605 | 1.855 | 3.121 | 1.702 |
| 0.0001% | 960,608 | 3.263 | 4.529 | 1.702 |

The cost diverges only in the limit. At every listed shortfall the entire pulse is finite. In this circuit even the unrestricted optimum stores only 77.22% of the total energy. Near-optimal loading does not mean near-unit storage.

## Domain and normalization

In a stationary scattering quantization of the ideal lines, use incoming energy coordinates $u_j(t)=\sqrt Y\,v_j(t)$, equivalently the orthogonal even and odd coordinates. Set $\widehat u(\omega)=\int e^{i\omega t}u(t)\,dt$. For real compact $L^2$ pulses of total energy $E>0$ write $u=\sqrt E\,g$ with $\|g\|_2=1$, using the sum over ports. Let $a$ be the action per quantum, conventionally $\hbar$. Positive frequencies supply the independent oscillators. Parseval and energy $a\omega$ per excitation give the coherent mean

$$
 \bar n=\frac{E}{a}\,J(g),\qquad
 J(g)=\int_0^\infty\frac{|\widehat g(\omega)|^2}{\pi\omega}\,d\omega .
$$

Here $J(g)$ is a time-valued functional, unrelated to the quarter-turn operator in earlier notes. A compact waveform has $\widehat g(\omega)=\widehat g(0)+O(\omega)$. Thus finite $J$ is equivalent to zero integral **in each incident mode**. The high-frequency part is finite by Parseval. The photon formula and zero-area observation are [prior work](source-protocol.md#originality-checkpoint). We use energy above the stationary vacuum. In a coherent state the mean fields solve the classical boundary problem, and vacuum-subtracted quadratic energy equals the energy of these means.

## A sharp leading term for a loading deadline

Fix the circuit and $T$. Allow any finite total duration after $T$ but no input before zero. All energy, including the late correction, counts. Let $\lambda>\lambda_2$ be the two eigenvalues of the unrestricted loading matrix $W$ and $f$ the unit optimal even waveform, extended by zero elsewhere. Pick its sign so $A_0=\int_0^T f(t)\,dt>0$. These hypotheses hold except at the [half-period ties](source.md#exactly-when-is-balancing-free). Here $A_0$ has units of square-root time. Let $J_*(\delta)$ be the infimum over compact unit waveforms of finite $J$, with stored fraction at least $(1-\delta)\lambda$. Then

$$
 \boxed{J_*(\delta)=\frac{A_0^2}{\pi}\log(1/\delta)+O_{T,\Omega,\gamma}(1)}
 \qquad (\delta\downarrow0).
$$

This bounds the best possible leading coefficient, without assuming a fixed shape of correction or a prescribed early waveform. It makes no assertion that the finite-shortfall optimum has been found. Priority of this particular comparison remains open.

### Lower bound

The loading operator ignores the odd channel and all times after $T$. Its squared norm on the orthogonal complement of the top input $f$ is $\lambda_2$. Hence the fraction for $g$ is at most $\lambda|\langle f,g\rangle|^2+\lambda_2(1-|\langle f,g\rangle|^2)$. Choose the sign of $g$ closest to $f$. It follows that

$$
 \|g-f\|_2^2\le D_\delta=\frac{2\lambda\delta}{\lambda-\lambda_2}.
$$

For $\xi>0$, completing the square separately at each frequency gives

$$
 \frac{|G|^2}{\omega}+\frac{|G-F|^2}{\xi}
 \ \ge\ \frac{|F|^2}{\omega+\xi}
$$

where $F=\widehat f$, $G=\widehat g$. Therefore $J(g)\ge\int_0^\infty |F|^2/[\pi(\omega+\xi)]\,d\omega-D_\delta/\xi$. The key is that the cost of making the waveforms differ even at very low frequencies is constrained by their time-domain energy gap.

An explicit bound follows from $\Re F\ge A_0-b\omega^2$ with $b=T^{5/2}/(2\sqrt5)$, by Cauchy–Schwarz and $1-\cos x\le x^2/2$. Take $L_0=\sqrt{A_0/(2b)}$ and $c_0=A_0^2/\pi$. On $[0,L_0]$ use $|F|^2\ge A_0^2-2A_0 b\omega^2$, together with $\int_0^{L_0}\omega^2/(\omega+\xi)\,d\omega\le L_0^2/2$. Setting $\xi=D_\delta/c_0$ gives

$$
 J(g)\ge \max\{0,c_0[\log(1+L_0/\xi)-1/2]-D_\delta/\xi\}.
$$

This has the claimed logarithmic coefficient. It uses no constraint on the sign or duration of the compensation.

### Attaining the leading coefficient

Take $f$ on $[0,T]$ followed by $-A_0/S$ on $(T,T+S]$. Divide the whole waveform by $\sqrt{1+A_0^2/S}$. Its integral is zero. Choosing $S=A_0^2(1-\delta)/\delta$ makes its energy division exactly $1-\delta$ before and $\delta$ after $T$, with the required stored fraction.

For compact piecewise smooth balanced profiles the spectral integral is also

$$
 J(g)=-\frac1\pi\iint g(t)\cdot g(s)\log(|t-s|/t_0)\,dt\,ds .
$$

For the sign, subtract a reference cosine at lag $t_0>0$ and insert $e^{-\epsilon\omega}$ before integrating over $\omega$. The kernel is $\tfrac12\log[(\epsilon^2+t_0^2)/(\epsilon^2+(t-s)^2)]$. Zero area removes the reference term. The limit follows by integrability of the logarithm for these profiles. This argument fixes the sign from the positive frequency formula independently of any rendered time-domain convention.

In the unnormalized double integral with positive log, the initial self term is fixed. The late self term is $A_0^2[\log(S/t_0)-3/2]$. The two cross terms total $-2A_0^2[\log(S/t_0)-1]+o(1)$, since the mean of $\log((T-t+y)/S)$ on $0<y<S$ tends uniformly to $-1$ for $0\le t\le T$. Thus $J=c_0\log(S/t_0)+O(1)$ after normalization. This proves the upper bound. A tied leading subspace containing a balanced waveform gives a finite cost at zero shortfall. No uniform divergence near the exceptional times is implied.

### Checks and limits

[The constructed pulse and lower bound](source-cost.csv) give a final slope of 0.305773 per unit natural logarithm against $A_0^2/\pi=0.305771$ in the chosen time units. [Frequency and log-kernel checks](source-refine.csv) agreed within $3.4\times10^{-9}$ at the tested shortfalls. In frequency space the calculation integrates the damped sinusoids explicitly, then uses panels up to angular frequency 10,000. For $\omega S>24000$ only the rapidly oscillating cross term with the distant end of the correction is omitted. The table changes this threshold, the high-frequency cutoff and the quadrature order separately. The log-kernel calculation uses an analytic tail integral and changes of variable at the diagonal. The reported agreement is numerical, not a guaranteed rounding bound. The proof is independent of quadrature.

[Band-limited readings](source-infrared.csv) are the incident spectral integral above the indicated frequency. They are not the output of a threshold counter. A real cable, low-frequency coupling and finite acquisition time change what can be seen. At a fixed positive lower edge $\omega_{\min}$, the count is bounded by $E/(a\omega_{\min})$. The theorem is a statement about the ideal continuum and arbitrarily long allowed correction.

## High frequencies and the vacuum

The energy-normalized incoming field has positive-frequency coefficient $\sqrt{a\omega/(4\pi)}$ with annihilators normalized to a frequency delta. The node voltage response to the even input is $-2i\omega\sqrt{2Y}/(CD)$ with $D=\Omega^2-\omega^2-2i\gamma\omega$. Its vacuum contribution to mean bare capacitor energy up to a frequency $\Lambda$ is

$$
 \frac{a\gamma}{\pi}\int_0^\Lambda
 \frac{\omega^3\,d\omega}{(\Omega^2-\omega^2)^2+4\gamma^2\omega^2}.
$$

This grows as $(a\gamma/\pi)\log(\Lambda/\Omega)+O(1)$. The inductor replaces $\omega^3$ by $\Omega^2\omega$ and converges. [The regulator scan](source-vacuum.csv) shows the two behaviors. In particular the absolute bare node energy is not finite in the ideal model. At fixed bandwidth subtract the stationary vacuum mean using the same filter, then remove the bandwidth regulator for the coherent **excess**. The remaining means converge at the read times here. The circuit has continuous node voltage and flux even at the finite jumps in input voltage. A real measurement retains a physical high-frequency response. Neither the vacuum variance nor an unfiltered energy measurement on every trial has been regularized by simply subtracting a mean.

**Decision.** A deadline and a photon budget impose different restrictions even on a linear circuit. The appearance of $a$ in the count formula uses the oscillator quantization. Nothing in the waveform projection fixes it. The scattering experiment cannot turn a coherent-state mean into a single registered photon by an interpretation of time.
