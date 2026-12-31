# 59N · Bounded-energy causal drives with vanishing modal action

[Reader](rotatingdrive.md) · [Checks](rotatingdrive-check.md) · [Literature and protocol](rotatingdrive-protocol.md)

### Apparatus

Take $m$ real lines, each with field $v_i$ in square root of power. On definite input $i$ an unresolved system declares its path at hazard $\lambda_i(t)=v_i(t)^2/E_*$ for a separately calibrated energy $E_*>0$. Survival is $s_i(t)=\exp[-\int_0^t\lambda_i]$. The conventional quantum instrument has unresolved diagonal entries $\sqrt{s_i}$ and event density operators with the sole nonzero entry $\sqrt{\lambda_i s_i}$ in position $i$. Integration plus the final unresolved operator gives completeness in squared amplitudes. Events absorb. An ordinary random label with these hazards gives the same dates. Aligned unresolved amplitudes supply the interruption test. The rate law and arbitrarily rapid response are inputs.

Fix $0<q<1$, observation duration $L$, $r$ cycles, $n=mr$ ticks of width $h=L/n$. In cycle $j=0,\ldots,r-1$ set
$$
b_j=-\log(1-q/(r-jq)).
$$
Within a tick at local time $a\in[0,h]$ its addressed line carries
$$
v=\sqrt{2 E_* b_j/h}\,\sin(2\pi a/h)
$$
and all others vanish. Outside the observation window all fields vanish. These are prescribed forward signals independent of future reports, paid for in full even if the detector fires early.

### Timing, energy and frequency

Each addressed tick has integrated rate $b_j$. Conditional on each definite input the survival falls from $1-jq/r$ to $1-(j+1)q/r$ on its tick. For equal priors each tick thus has event probability $q/n$, exclusively on the addressed path. The total variation from the same times with independent uniform labels is $q(1-1/m)$ for all $n$. Survivor masses differ by at most $q/n$ even inside a tick. The [59L intact test](firstlabel-proof.md) therefore misses on at most $m^2q^2/[n^2(1-q)]$ of all launches at any specified time. There is no first-label error.

The controls have energy $E=m E_*\sum b_j=-m E_*\log(1-q)$ and peak power at most $2m E_* q/[L(1-q)]$, since $b_j\le q/[r-(j+1)q]$. The energy-weighted root mean square angular frequency is
$$
\Omega=(\sum\int |v_i'|^2/E)^{1/2}=2\pi/h .
$$
This is a second moment about zero, not a strict spectral cutoff. Each waveform has tails to arbitrarily high frequency. Jumps in the derivative do not introduce impulses in the first weak derivative of these continuous fields.

### Surface cost

Use the [33G normalization](../ActionScale/boundary-proof.md) with $f_i(t)=\int_{-\infty}^t v_i$. Each primitive vanishes between active intervals. A tick gives $\int f_i^2=3h^2 E_*b_j/(4\pi^2)$ by integrating the squared primitive proportional to $(1-\cos(2\pi a/h))^2$. Hence
$$
\frac{hE}{2\pi}\le \mathcal A=\sum_i\int\frac{|\widehat v_i(\omega)|^2}{|\omega|}\frac{d\omega}{2\pi}
\le \sqrt{E\sum_i\int f_i^2}=\frac{\sqrt3 hE}{2\pi}.
$$
The upper estimate is Cauchy–Schwarz on the Fourier transforms of field and primitive. For the lower use Jensen on $1/\sqrt{\omega^2}$ as a function of squared frequency under normalized spectral energy. Thus the action tends to zero as $1/n$ even for a fixed visible effect. This conclusion prices these waves only.

Rectifying every control preserves the squared rate but gives nonzero integral and infinite full-line action from the low-frequency end. Adding a prescribed reset outside the experiment would change the controls. At $q=0$ there is no control and no event. At $q=1$ the last integrated rate diverges. At fixed $q$ the control bandwidth and the resolution needed to see the time pattern grow without limit.
