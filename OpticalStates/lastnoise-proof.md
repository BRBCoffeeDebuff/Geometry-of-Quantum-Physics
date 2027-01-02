# Exact cost of a terminal event with an uncontrolled final Brownian interval

[Reader](lastnoise.md) · [Checks](lastnoise-check.md) · [Literature and protocol](lastnoise-protocol.md)

## Model

In whitened coordinates let $dZ_s=dW_s+v_s\,ds$ on $0\le s\le1$, starting at zero, with $W$ standard Brownian motion in any finite dimension. The drift is adapted, has cost $C=\tfrac12 E\int_0^1\|v_s\|^2ds$ and vanishes after $\tau=1-\epsilon$. The blank has no drift. One reader sees only $Z_1$ and independent private randomness. Write $x$ and $y$ for its blank and pulse event rates, $0<x<y<1$. This is a new control premise, using the same quadratic action units as [56W](manymarks-proof.md) when integrated white noise is the recording coordinate. The order $s$ need not be laboratory time.

By [Lehec's Proposition 1 and Theorem 2](lastnoise-protocol.md), the relative entropy of the path law to blank is at most $C$, and an absolutely continuous path law of finite entropy has an adapted drift realization in law with cost equal to that entropy. In particular, for a density proportional to $f(Z_\tau)$ under blank, define $h(s,z)=E f(z+W_{\tau-s})$. The drift before $\tau$ is $\nabla\log h(s,Z_s)$, as follows from the change of measure by the martingale $h(s,Z_s)/h(0,0)$. The increments after $\tau$ remain independent. This is a weak stochastic control statement with arbitrary time resolution.

## Full feedback

With $\epsilon=0$ even a whole count record is attainable at the information bound. On a single standard normal terminal axis cut intervals of blank probabilities $p_b(n)={\rm Pois}(b)\{n\}$ and use their labels as counts. Given desired mean $\lambda$, put $f=p_\lambda(n)/p_b(n)$ on interval $n$. It has integral 1 and entropy $H_b(\lambda)$ from 56W. Conditional paths given that endpoint are ordinary Brownian bridges. By the drift theorem this costs exactly $H_b(\lambda)$. The reader is common to all inputs. The drift depends on the desired count law, and its instantaneous magnitude need not be bounded. The same argument with two cells costs

$$
 D(y\|x)=y\log(y/x)+(1-y)\log((1-y)/(1-x)).
$$

## The exact cost for one event

Let $0<\epsilon<1$, $c=-\Phi^{-1}(x)$, and define for standard normal $R$

$$
 p_\epsilon(R)=\Phi\!\left(\frac{\sqrt{1-\epsilon}\,R-c}{\sqrt\epsilon}\right).
$$

The minimum of $C$ over all allowed controls, terminal readers and finite dimensions is

$$
 C_\epsilon(x,y)=\sup_{\theta\ge0}\{\theta y-\log E\exp(\theta p_\epsilon(R))\}.
$$

**Lower bound.** Under blank write $V=Z_\tau/\sqrt\tau$, $U=Z_1$. Their coordinatewise correlation is $\sqrt\tau$. For a general reader with conditional rate $w(U)$ let $g(V)=E[w(U)\mid V]$. Because the final increment is uncontrolled, the pulse expectation of this same $g$ equals $y$. The entropy bound on the stopping law and nonnegativity of relative entropy against its exponential tilt imply $C\ge\theta y-\log E_{\rm blank}e^{\theta g}$.

For any real $a$, $E(g-a)_+$ equals the supremum of $E[1_B(V)w(U)]-a\Pr(V\in B)$ over sets $B$. Encode private randomness by one extra independent normal component of $U$, adjoining a correspondingly correlated unused component of $V$. The reader becomes an event of blank measure $x$. [Borell's two-set inequality](lastnoise-protocol.md) makes each joint probability at most that for parallel half-spaces of the same two measures. Their conditional probability is $p_\epsilon(R)$. Optimizing $B$ now gives $E(g-a)_+\le E(p_\epsilon-a)_+$. Both variables have mean $x$. Integrating these inequalities against the nonnegative second derivative of the exponential gives $E e^{\theta g}\le E e^{\theta p_\epsilon}$. This is the known convex noise-stability comparison.

**Attainment.** Use the terminal half-line $U>c$ in one dimension. Tilt the stopping law by $\exp(\theta p_\epsilon(V))$ divided by its blank expectation. The tilted expectation of $p_\epsilon$ increases continuously from $x$ to 1, with derivative its positive tilted variance. Choose the unique $\theta$ giving $y$. The adapted drift construction at $\tau$ attains the asserted cost with no later control. This proof optimizes one event. It does not establish simultaneous optimality for a histogram with late noise.

**Checks.** For $\epsilon>0$, strict convexity gives $E e^{\theta p_\epsilon}<1-x+x e^\theta$ for $\theta>0$. Evaluating at the binary entropy optimizer proves a strict penalty. Earlier cessation can only restrict the controls. At $\epsilon=1$ there is no way to change the rate and the dual is infinite for $y>x$. At $y=x$ the minimum is zero, and $x=0$ rules out $y>0$ by absolute continuity. Complementation handles $y<x$. A deterministic push before stopping costs $[\Phi^{-1}(y)-\Phi^{-1}(x)]^2/(2\tau)$ by Cauchy–Schwarz and the optimal Gaussian shift test. If the reader can store $Z_\tau$, apply the full-feedback construction on the shortened interval with variance rescaled by $\tau$. Its cost remains $D(y\|x)$ for any $\tau>0$.

## First correction

Put $M_0(\theta)=1-x+xe^\theta$, $\theta_0=\log[y(1-x)/(x(1-y))]$ and

$$
 J(\theta)=\int_{\mathbb R}
 \big[1+(e^\theta-1)\Phi(r)-\exp(\theta\Phi(r))\big]\,dr.
$$

The integrand is nonnegative by convexity and bounded on compact $\theta$ ranges by a constant times $\Phi(r)(1-\Phi(r))$, as are its first two parameter derivatives in absolute value by linear interpolation error. In $M_0-E e^{\theta p_\epsilon}$ make the substitution $r=(\sqrt\tau R-c)/\sqrt\epsilon$. The density factor becomes $\sqrt{\epsilon/\tau}\,\phi((c+\sqrt\epsilon r)/\sqrt\tau)$, where $\phi$ denotes the standard normal density. Dominated convergence gives the leading difference $\sqrt\epsilon\,\phi(c)J(\theta)+o(\sqrt\epsilon)$ locally uniformly, also for its first derivative. The maximizing tilt therefore converges to $\theta_0$ and differs by $O(\sqrt\epsilon)$ because the limiting log moment has strictly positive curvature there. Stationarity cancels its first-order contribution, giving

$$
 C_\epsilon=D(y\|x)+
 \sqrt\epsilon\,\frac{\phi(c)J(\theta_0)}{M_0(\theta_0)}+o(\sqrt\epsilon).
$$
