# 59Y · Sharp asymptotic price of a correct first date

[Reader](pairedshift.md) · [Checks](pairedshift-check.md) · [Literature and protocol](pairedshift-protocol.md)

### Statement

Use [59X](wrongdate-proof.md) with the tick grid refining on a fixed duration, $q>0$ fixed probability of a first report, correct fraction among reports tending to $c\in[0,1]$, and conditional date masses $p_j$ summing to one. Require the square-root vector $u_j=\sqrt{p_j}$ extended by zero off $1,\ldots,N$ to satisfy
$$
b_N=\sum_j |u_{j+1}-u_j|^2\longrightarrow0.
$$
This forces negligible mass in any fixed number of initial and terminal bins by telescoping from zero. It holds for bin integrals of any fixed probability density, since $(\sqrt a-\sqrt b)^2\le|a-b|$ and translations are continuous in $L^1$.

Write $R=2\pi$ and
$$
F(c)=\sup_{\lambda>0}\left\{\frac{Rc}{\log(1+R/\lambda)}-\lambda\right\}.
$$
The minimum asymptotic launch mean $h\langle G\rangle$ is $q F(c)$. More precisely, every sequence obeys this lower limit by 59X and a sequence attains it, even with exact retention of every recorded label at all later ticks through the horizon. We allow arbitrary dimensions. The true first time and displayed date are distinct random variables.

### One angular distribution

For normalized angular integration $d\sigma=dx/R$ on $[0,R)$, minimize $\int x f^2 d\sigma$ subject to $\int f^2d\sigma=1$, $f\ge0$ and $(\int f d\sigma)^2=c$. Cauchy–Schwarz against $x+\lambda$ gives the bound $F(c)$. Equality for $0<c<1$ holds with
$$
f_\lambda(x)=\frac{\sqrt{\lambda(\lambda+R)}}{x+\lambda},\qquad
c=\lambda(\lambda+R)\left[\frac{\log(1+R/\lambda)}R\right]^2.
$$
The right side increases continuously from 0 to 1. For example set $y=\tfrac12\log(1+R/\lambda)$, so $c=(y/\sinh y)^2$. At $c=1$ the constant wave gives $F=\pi$. At zero use a limit concentrating at zero, giving $F(0)=0$.

### An autonomous construction

Take a dark stationary vector of weight $1-q$ and a separate active product space of weight $q$. Use two cyclic position pointers of sizes $2N,N$. Both shift forward one place per tick. Position $-j$ on the first has initial amplitude $u_j$. Before it becomes nonnegative report blank. After crossing, report the second position minus the first modulo $N$, reading residue zero as date $N$. The first position has representatives $-N,\ldots,N-1$, so it does not wrap after crossing within this run. At tick $k$ the component starting at $-j$ and second position $l$ has positions $(k-j,k+l\bmod N)$. Thus first report occurs at $j$ and the fixed answer is $j+l\bmod N$. Both the first date test and all later checks work with the same projectors. The evolution permutes these basis configurations up to phase, so intermediate inspections cannot alter the probabilities. The dark state always reads blank.

On the second pointer choose Fourier amplitudes proportional to $1/(2\pi l/N+\lambda)$ with positive real coefficients. The positive generator times $h$ has eigenangles $2\pi l/N$. The probability of initial **position zero** is the squared sum of Fourier amplitudes divided by $N$. Its limit is $c$ and the mean angle tends to $F(c)$ by Riemann sums. One may tune the finite parameter for exact $1/N<c<1$ by continuity. For perfect dates use equal Fourier amplitudes, for limiting zero accuracy only the zero order. This is the usual cyclic phase measurement in a position basis.

The first pointer needs a translation but its mean angle can vanish. Under its spectral probability the mean of $|1-e^{ix}|^2$ is $b_N$ by Parseval. For signed angles in $[-\pi,\pi)$ this bounds the second moment by $\pi^2 b_N/4$. Add a common phase offset $\delta=b_N^{1/4}$ to the eigenangles before folding. The folded mean is at most $\delta+\pi\sqrt{b_N}/2+2\pi\Pr(x<-\delta)$, tending to zero by Chebyshev. The shift adds only a common phase on the active block. The total generator is the sum on the product space, and zero on the dark vector. This proves attainment. The absolute energy for the first motion can still grow as $h$ shrinks.

### Domain

An alternating law supported only on even ticks has $b_N=2$, despite converging weakly to a uniform wait. The proof of negligible first-pointer cost fails. The construction requires a preparation of the active packet, a gate defined by position, and one register readable on a time grid. It does not imply a continuously irreversible recorder or a unique optimal apparatus.
