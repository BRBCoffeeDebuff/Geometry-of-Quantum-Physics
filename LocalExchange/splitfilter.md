# 81F · How far can four questions go?

[Index](README.md) · [Prior work and test design](splitfilter-protocol.md) · [Program](splitfilter.py) · [Data](splitfilter-data.csv) · [LP](splitfilter-lp.csv) · [Perturbation](splitfilter-trials.csv) · [Replay](README.md#replay)

**Most four-way splits can be discarded without placing any axes.** Imagine choosing a wiring by flipping one coin per question, once, while assembling the equipment. Some fixed circuit is at least as economical as this average. We can bound that average with just the four individual frequencies. Even in the most favorable case the excess reserve forced by four questions is at most $183/4316$ of a pulse, about 4.24%.

The trap is to take a table that attains this upper bound and call it a successful experiment. On that same table the cleverest builder needs only **0.90457** pulses. Four questions remain undecided. [Five suffice](smallmenu.md).

![Left, splits below the white level of one are excluded. Right, an artificial distribution with a large wiring average can be serviced cheaply.](splitfilter.png)

## Counting the stores in use

Keep the [two local stores](allpreloads.md) and choose a question only after loading. Each question has a stipulated binary answer at the hidden point. A rare answer needs $1-p_i$ in its assigned store and a common one needs $p_i$ in the opposite store. The largest request for each store fixes its required level. These are possible demands on one launch. Only one gets asked.

Sort the rare probabilities $0=p_0\le p_1\le\ldots\le p_n\le p_{n+1}=1/2$. Let $I_i$ be the rare bit, $A_k=\sum_{i=1}^k p_i$ and $N_k=\sum_{i=1}^k I_i$. The law of the answers here is allowed to be completely arbitrary with those marginals. In particular it is fixed independently of how we wire the signs.

The sum of the two levels is the integral, over height, of the number of stores needed at that height. If $j$ demands exceed a height, independent random wiring uses a mean of $f(j)=2(1-2^{-j})$ stores there. Each particular store is missed with probability $2^{-j}$. For $t$ strictly between $p_k$ and $p_{k+1}$, exactly $N_k$ demands exceed $1-t$, and $n-k+N_k$ exceed $t$. Endpoints have zero length. Extend $f$ by straight lines between integers. Its successive slopes halve. Concavity now gives

$$
 \min_{\rm wiring} E M \ \le\ E_{\rm wiring} E M\ \le\
 U(p)=\sum_{k=0}^n(p_{k+1}-p_k)\,[f(A_k)+f(n-k+A_k)].
$$

The last inequality is sharp **for the average and unrestricted tables**. Take one uniform $V$ in $[0,1)$ and form
$I_i=\lfloor V+A_i\rfloor-\lfloor V+A_{i-1}\rfloor$.
This standard systematic sample has the right marginals and every $N_k$ occupies adjacent integers, making both interpolations exact. It need not come from the [projected sphere](stretchdisk.md). Another easy exclusion is a menu of identical probabilities. Wire every rare answer to A. The two levels are then at most $1-p$ and $p$.

## A certificate for four

Write $p=(a,b,c,d)$ and $m=811/646$. Use a supporting line at each term of the concave interpolation to get $U\le Q$ with

$$
\begin{aligned}
 Q={}&15a/8+(b-a)(7/4+9a/8)+(c-b)(3/2+5(a+b)/4)\\
     &+(d-c)(5/2+m(a+b+c-1))+(1/2-d)(1+a+b+c+d).
\end{aligned}
$$

For the first three intervals the expressions are exact. At $A_3=1$ the two one-sided slopes for the sum are $3/2$ and $3/4$, enclosing $m$. The last line for $2f(A_4)$ is exact on $[1,2]$. Choose $m$ by imposing stationarity at $a+b+c=1,\ d=1/2$. Expansion gives

$$
 Q=\frac{4499}{4316}-\frac12(p-z)^\top H(p-z),\qquad
 z=\left(\frac{340}{1079},\frac{361}{1079},\frac{378}{1079},\frac12\right),
$$

$$
 H=\begin{pmatrix}
 9/4&1/8&7/1292&-165/646\\
 1/8&5/2&7/1292&-165/646\\
 7/1292&7/1292&811/323&-165/646\\
 -165/646&-165/646&-165/646&2
 \end{pmatrix}.
$$

The positive diagonal strictly dominates the absolute off-diagonal row sums, so $H$ is positive definite. All lines touch at $z$. Any success must lie strictly inside $(p-z)^\top H(p-z)<366/4316$ and satisfy $U>1$.

## A small region using the geometry

Start with a balanced direction and tilt its positive pole to probability $p$ at fixed azimuth. On the prepared hemisphere the positive set shrinks by mass $\delta=1/2-p$ because the transverse coordinate must now exceed a nonnegative multiple of the height. For a fixed wiring, if the positive answer survives the maximum can increase by at most $\delta$, on mass $p$. On a change of sign the new request adds at most $p$, on mass $\delta$. On the rest the demand decreases. The same argument applies while holding all other requests fixed. Reuse [81E's wiring](rimwords.md) for two balanced axes. A four-setting success is also impossible whenever

$$
 2c(1/2-c)+2d(1/2-d)\le 1/1024 .
$$

## Checks and decision

* Run `python3 LocalExchange/splitfilter.py` with the [pinned environment](README.md#replay). Exact rational second differences check the quadratic and its stationary point. Enumeration and a separate linear program on all binary words match $U$ to $10^{-8}$ in 89 cases through eight settings. This includes the five-axis fractions, two four-axis proposals and vanishing probability.
* The finest grid excludes 1,613,635 of 1,929,501 sorted split designs. The four grids count design points, with equality tolerance $10^{-12}$. They assign no probability to what an experimenter would choose.
* Holding the azimuths of the earlier four-axis proposal fixed, a radial integral with 65,536 angles and 360,000 draws from the sphere law agree within .004 for all eight wirings at each tilt, seed 81006. The angular integration check allows $2\times10^{-5}$ slack. The exclusion proof has no such numerical tolerance.
* This speeds a design search. The control with a cheap minimum invalidates the inference from a large average. The qubit projector supplies the individual rates alone, and still has no prescribed store. There is no new physical rejection rule here. Keep [the five-setting proposal](smallmenu.md) for a test of the stipulated hidden point and payment law. Next ask what it would mean if the early store reading itself were available as a predictor in a calibrated qubit experiment.
