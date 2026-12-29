# 39S · Controller and field budget

[Reader](replycost.md) · [Frozen comparison](replycost-protocol.md) · [Power extension](replycost-power.md) · [Lower bounds](replycost-bounds.md) · [Checks](replycost-check.md)

## 1. The decision

Use [39P §1](pilot-proof.md) with signed amplitude $t\in[-1,1]$. Age $a$ runs backwards from the decision, so $f(a)=1$ for $0<a<1/2$ and $-1$ for $1/2<a<1$. The reply $w$ has zero area on the next unit interval. In normalized units the score is the log action of the joined history plus $\|w\|_2^2/8$. On the zero-mean subspace write $A=H+I/8$, with $H$ the compressed kernel $-\log|x-y|/\pi$ on the reply. The cross kernel $C$ is $-\log(x+a)/\pi$, projected on the output. Completion of the square gives
$$
w_f=-A^{-1}Cf,\quad K=\|w_f\|_A^2,\quad
\ell(t,w)=\|w-tw_f\|_A^2
\ge K(\langle w,w_f\rangle_A/K-t)^2 .
$$
The first equality for $\ell$ is the excess over the best reply for that input. Require $\sup_t\mathbb E_t\ell\le10^{-4}$. The apparatus has 32 possible fixed reply waveforms. Only the message passes the deadline. Randomization independent of the input can be conditioned on in the prior lower bounds. There is no adaptive choice of instrument using earlier observations.

Take the [39R coupling](effort-proof.md) restricted to the pulse, on $m$ freshly prepared coherent signals. Time and energy units are $\tau$ and $\hbar/\tau$. Each has mean occupation $t^2$ and mean energy $t^2/A_0$ with $A_0=\log(2)/\pi$. The record in the Gaussian class is a single reading with mean $t$ and variance $1/(4S)$ after calibration. A stronger reading can simulate a weaker one by adding independent centered Gaussian noise equal in variance to the difference. At blank mean outgoing energy budget $E$, the largest $S$ is
$$
S_m(E)=\frac{m}{A_0}\sup_{\int g=0}
 \frac{M^2}{V+\lambda D},\qquad
M=\langle p,g\rangle,\quad V=\langle g,Hg\rangle,\quad D=\|g\|^2,\quad
\lambda=\frac1{4E}.
$$
Here $p(s)=\min(s,1-s)$, $g=h'$ for a nonzero time weight vanishing at both ends, and $s$ runs forward. Thus $\int f(1-s)h(s)\,ds=M$. The same optimization gives the maximal Fisher information $4S_m(E)$ of the larger probe class. It gives no automatic lower bound on the energy for a biased decision beyond information inequalities.

## 2. The same return template, a better error bound

For the real [1,024-cell template](pilot-template.csv) $y$ use $b=\|y\|_A^2$, $q=-\langle y,Cf\rangle$. The [integer checks](pilot_cert.py) now also verify
$$
K\ge2q-b>0.0046638,\quad b<0.004664,\quad |b-q|<10^{-9},
\quad\|y\|_2<0.128 .
$$
We can sharpen [39P §2](pilot-proof.md) without another solve. The magnitude of the derivative of the past potential at $x>0$ is
$$
\pi^{-1}\log\left(1+\frac1{4x(x+1)}\right)
\le\pi^{-1}\log(1+1/(4x)).
$$
The squared integral of the upper bound on the positive half-line is $1/12$. Indeed integration by parts gives $\int_0^\infty\log^2(1+1/u)\,du=2\int_0^\infty v/(e^v-1)\,dv=\pi^2/3$ by $v=\log(1+1/u)$ and the positive exponential series. The derivative of $Hy$ has norm at most $\|y\|_2$ by the full-line Hilbert transform. Thus the sum has norm below $0.417$. On cells the term $y/8$ is constant. Apply cell Poincaré to the nonconstant part, add the squared residual in the cell subspace and use $A\ge I/8$. With $n=1024$ and $\epsilon=4n^2 10^{-18}$ from [39O](message-proof.md),
$$
\|y-w_f\|_A^2\le8[(10^{-8}+2\epsilon)^2+0.417^2/(9n^2)]<1.5\,10^{-7}.
$$

## 3. A uniform upper bound

Use $S=10.65$. In the [table](replycost-book.csv) each code gives its lower threshold in units $1/4000$ and its reply coefficient $c$ in units $10^{-5}$. The outer cells are unbounded. Play $cy$. Put $R(t)=\mathbb E_t(c-t)^2$. Expanding about $ty$ gives
$$
\mathbb E_t\ell=bR(t)+2t(b-q)\mathbb E_t(c-t)+t^2\|y-w_f\|_A^2
\le0.004664 R(t)+4\,10^{-9}+1.5\,10^{-7}t^2.
$$
All coefficients lie in $[-1,1]$. The [checker](replycost_cert.py) evaluates the [grid](replycost-risk.csv) at $j/4000$ by differences of Gaussian probabilities. Use [39P §4](pilot-proof.md) with density $\sqrt{21.30/\pi}\exp(-21.30x^2)$ and Simpson node spacing $1/8000$. The CDF error is below $10^{-10}$ over the required offsets, which all lie inside $[-2.05,2.05]$. Add $0.004664(256\,10^{-10})$ for risk propagation. Since $|R''|\le412$, add $(0.004664\cdot412+3\,10^{-7})/(8\cdot4000^2)$ for interpolation of the whole upper function. Symmetry gives the negative half. The final bound is **below 0.00009998928**. It holds between nodes too. Numerical search for these thresholds supplies no premise in this proof.

## 4. Prices and optima

Each lower endpoint below is an excluded budget, each upper endpoint is sufficient. Use the [two converses](replycost-bounds.md) for necessity. For sufficiency use the [stored weights](replycost-trial.csv) with the centered pointer of 39R, and reduce its effective strength to 10.65 before applying the fixed table. The [bounds](replycost-bounds.csv) use exact comparisons before display rounding.

| $m$ | Lower, any probe readout | Lower, Gaussian and five bits | Upper for both | Incoming at full strength |
|---:|---:|---:|---:|---:|
|15|57|159|195|67.9854|
|16|20.9|29.2|30.6|72.5178|
|17|12.3|15.35|15.8|77.0501|
|18|8.7|10.25|10.5|81.5825|
|19|6.68|7.65|7.81|86.1148|
|20|5.42|6.09|6.19|90.6472|

In both classes the ratio of infimal meter costs for 15 versus 16 is at most $195/20.9<9.34$. A factor above fifty in [39R](effort.md) belonged to the precision target. It fails for the actual decision.

Add $m/A_0$ to the meter cost. By [39Q §3](gatecost-count.md) even free ideal local observation fails at $m\le14$. At $m\ge21$ the incident light alone costs more than 95. The upper budget for 18 is below 92.083. In the Gaussian column every other total exceeds 92.4. In the general column all except 17 and 18 exceed 92.79. This compares **infima** over implementations for each count. It makes no compactness assertion for arbitrary apparatus families. With a price of 20 per signal, the Gaussian optimum is 16 by the same inequalities. This changed price is a sensitivity test with an extra preparation charge.

Allow arbitrary coherent gain instead. A passive mixing of equal copies gives one line with amplitude $\sqrt m\,t$ and unused vacuum lines. Supplying that amplitude directly permits continuous positive brightness in place of $m$. Even the optimized integer count therefore depends on the preparation rule. These are field costs. A complete thermodynamic account would also include operating the sources, switches, phase reference, memory and reply actuator.
