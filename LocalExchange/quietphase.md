# 74X · How much of a hidden switch can a sensor reveal?

[Index](README.md) · [Prior work and test design](quietphase-protocol.md) · [Program](quietphase.py) · [Data](quietphase-data.csv) · [Sharp profiles](quietphase-sharp.csv) · [Meshes](quietphase-grid.csv) · [Controls](quietphase-checks.csv) · [Trials](quietphase-trials.csv) · [Replay](README.md#replay)

**Suppose a hidden marker changes arms once during each half turn. A local sensor tries to guess whether it changed early or late.** In the [explicit model of 74W](hiddenorbit.md), if the sensor's whole output distribution is identical at every distant analyzer angle, it has **no information at all about the switch phase**. It can still show one arm at a chosen time. The random starting sign masks the timing in that single reading.

Approximate agreement is weaker. With the visible probability of answering early confined to 49%–51%, a cleverly chosen sensor can guess the correct half **62.87%** of the time. This is the exact maximum under the assumptions below. A perfect guess would make the visible rate range from 29.29% to 70.71%.

![A reader with a small change in visible rate and the limits on how far its accuracy can rise above chance.](quietphase.png)

These are results about a hypothetical readout of a particular hidden history. A real quantum instrument in one laboratory receives the same reduced state for all the distant choices. Its local probabilities agree exactly, even if it disturbs the motion. No signal from the distant setting has been observed.

## Exact loss of timing information

Consider only the in-plane settings $b$ from 74W. The local path consists of an independent fair sign and flips at $u+k\pi$, where $0\le u<\pi$ has density $|\sin(u-b)|/2$. Allow any common probabilistic rule reading that entire path, with no access to $b$, the remote result or extra variables correlated with the preparation. For an arbitrary report event let $q(u)\in[0,1]$ denote its conditional probability after averaging over the initial sign and independent noise. Its unconditional rate is
$$
 h(b)=\tfrac12\int_0^\pi |\sin(u-b)|q(u)\,du,\qquad
 h''+h=q.
$$
Indeed the kernel solves the homogeneous equation off zero and its periodic derivative has jump one at zero. The second identity holds in distributions and almost everywhere. The rate has a continuous first derivative and bounded second derivative. This is the planar version of [known cosine-transform inversion](quietphase-protocol.md).

A constant $h$ requires $q$ equal to that same constant almost everywhere. Apply to every output event, including joint records and silence. Thus no statistic of the report can predict $u$ better than the prior alone. An extra variable outside the path can change the result. For example an apparatus that is told $b$ can report which half of the **relative** phase $(u-b)\bmod\pi$ occurred, at a constant 50% rate. That does not constitute a common rule on the local path.

## Sharp limit when the visible rates vary a little

Let $b$ be uniform for scoring, making $u$ uniform. Fix a binary guess from the entire local record. Take $q$ to be its probability of saying early, defined as $0\le u<\pi/2$. Put $\epsilon=(\max h-\min h)/2$. The advantage $A$ over guessing fairly is
$$
 A=\frac1\pi\left(\int_0^{\pi/2}q-\int_{\pi/2}^{\pi}q\right).
$$
Define $L=\pi/4$, $e=\min(\epsilon,(\sqrt2-1)/2)$, $R=1/2+e$, $a=\arccos(1/(2R))$. The exact maximum is
$$
 A_*(\epsilon)=\frac4\pi
 \begin{cases}
 a/2+e(L-3a), & 3a\le L,\\
 L/2-\arcsin(R\sin(L-a)), &3a\ge L .
 \end{cases}
$$
The branches meet at advantage $1/6$. Near zero $A_*=(4/\pi)\sqrt{\epsilon}+O(\epsilon)$. This sharp formula was developed **after** comparing a simpler reader to a finite optimization. Its justification is the independent bound and construction below. No priority claim.

### Reduce the circle to a quarter

Shift $q$ by $\pi/2$ and complement it. Reflect about $L$ without complementing. Each transformation preserves the score and half-range. Average the four resulting rules, which cannot increase the half-range. Then $f=q-1/2$ and $z=h-1/2$ are odd about zero, even about $L$ and change sign after $\pi/2$. The new rate is centered. For $\epsilon$ below saturation we need only
$$
 z''+z=f,\quad |f|\le1/2,\quad |z|\le e,\quad z(0)=0,\quad z'(L)=0,
 \qquad A=\tfrac4\pi\int_0^L f(t)\,dt.
$$
Conversely the indicated reflections extend any feasible solution. The periodic solution is unique because no nonzero combination of sine and cosine is $\pi$-periodic.

### Attaining reader

Set $(s,c)=(2a,3a)$ if $3a\le L$. Otherwise put $s=L-\arcsin(R\sin(L-a))$ and $c=L$. On the interval $[0,L]$ choose
$$
 f(t)=
 \begin{cases}
 1/2 & t<s,\\
 -1/2 & s<t<c,\\
 e & c<t\le L .
 \end{cases}
$$
At isolated endpoints any value works. Integrating gives the stated score. Up to $s$ the rate deviation is $z=1/2-R\cos(t-a)$, reaching $-e$ at $a$. Between $s$ and $c$ subtract $1-\cos(t-s)$ from this expression. For $s=2a$ the result equals $-1/2+R\cos(t-3a)$, ending at $+e$ with zero derivative. Continue constantly there.

In the second case $a\le s\le 2a$ and $z'(L)=0$. On $[s,L]$ the derivative is $R\sin(t-a)-\sin(t-s)$, nonnegative since $\sin(t-s)/\sin(t-a)$ increases to $R$ for $a<s<L$. The final value is at most $e$ since
$$
 \sqrt{1-R^2\sin^2(L-a)}\le R(1+\cos(L-a))
 \quad\Longleftrightarrow\quad L\le3a.
$$
The limiting cases follow by continuity. At $a=L$ the reader is perfect, which also covers larger tolerances.

### Why no other rule can do better

Here is an explicit upper certificate for $0<a<L$. Take $m=(s+c)/2$ in the first case and $m=L$ in the second. Let $\gamma=m-s$. Use a continuous weight $y$,
$$
 y(t)=
 \begin{cases}
 1-\dfrac{\cos(m-a)\sin t}{\cos\gamma\sin a} &0\le t\le a,\\
 1-\dfrac{\cos(m-t)}{\cos\gamma} & a\le t\le c,\\
 0 &c<t\le L .
 \end{cases}
$$
At the junction $3a=L$ use the second-case weight. Then $y(0)=1,\ y'(L)=0$ and the weight is positive up to $s$, negative from $s$ to $c$, zero on the plateau. The signed measure $\mu=1-y-y''$ vanishes off the junctions and plateau. At $a$ it has a negative atom since the derivative jumps up by $\cos m/(\sin a\cos\gamma)$. At an interior $c$ it has a positive atom from the downward jump and on the plateau it has density one.

Integrate by parts twice with $1-y$ and use the boundary conditions. For every admissible reader,
$$
 \int_0^L f=\int_0^L yf+\int_{[0,L]}z\,d\mu
 \le \tfrac12\int_0^L|y|+e\,\|\mu\|_{\rm TV}.
$$
Here the norm is the total mass of the absolute measure. The proposed $f$ follows the sign of $y$ wherever nonzero, and $z$ takes precisely the required signed extreme on the support of $\mu$. Equality proves optimality. At the branch junction the second-case weight with $m=L$ and $s=2a$ also works directly. At zero use exact inversion.

## Finite angles and a failed inference

Use an even number $n$ of equally spaced angles on $[0,\pi)$ starting at zero. The grid is preserved since reflection takes $b$ to $\pi/2-b$ modulo $\pi$. If the sampled half-range is at most $\eta$, after symmetrizing $|z|$ is at most $\eta$ at the nodes. For $d=\pi/n$, $E=\|z\|_\infty$ and $|z''|\le1/2+E$, linear interpolation gives $E\le\eta+d^2(1/2+E)/8$. Hence
$$
 A\le A_*\left(\frac{\eta+d^2/16}{1-d^2/8}\right).
$$
A perfectly flat finite scan can hide real timing information. Take $n=4k+2$ and alternate deterministic answers on successive cells, starting with early. Reflection around each sampled angle complements the answer, so every sampled rate is exactly $1/2$. Yet the advantage is $1/n$ because each half has an odd number of cells. This attains the leading term of the grid bound. With ten angles a half-cell offset reveals a .01247 spread. Mesh refinement permits some improvement over the alternating rule, as the [18-angle optimization](quietphase-grid.csv) shows.

## Numerical and experimental checks

Run `python3 -B LocalExchange/quietphase.py` in a disposable copy, seed 74024. A simpler first attempt uses $f=1/2$ through $a$ and $-e$ thereafter on the quarter, giving advantage $2a/\pi-(1-4a/\pi)e$. At .01 it gives .118802. The 512-cell optimization gives .128705 with constraints only at its mesh, versus the exact continuum .128700. Finite programs restrict the reader to be constant on cells while relaxing the continuous settings. Their answers alone are neither certified upper nor lower bounds for the continuum. The initial uncentered 512-cell zero-tolerance solve returned unknown status. Centering by the exact complement symmetry, treating zero tolerance as equality, and checking the residual on every original row resolved this. The [sharp profiles](quietphase-sharp.csv) use independent integrals over all constant-reader intervals, including off-grid extrema. The 140,000 draws per main case test the simpler rule separately from that deterministic check.

For a programmable comparison fix the decoder before the run. Calibrate phase, station isolation, timing and readout independently. Preassign fair answers to missing flags, retain those flags, and separately check all raw data, losses, dark events, multiple reports, timestamps and communication paths. With 32 angles, 32,768 independent launches per angle and .002 maximum absolute rate bias the simultaneous .001 margin is
$$
 r=.002+\sqrt{\log(64000)/(2\cdot32768)}=.014995\ldots .
$$
Reject a flat local answer rate only if the observed half-range exceeds $r$. For a confidence bound on timing accuracy use the observed half-range **plus** $r$ for $\eta$. Among 20,000 synthetic experiments per case the direct reader always rejected and the flat control never did. The simpler .01 reader rejected in 6,982 batches. Even the flat control's median upper accuracy limit was about 67.9%. A null does not demonstrate near-chance timing. Any apparent dependence in a real apparatus requires ruling out control leakage and readout errors first.

**Decision.** A readable local time of the hidden switch fails exactly for this specific periodic model. The finite test can only bound how useful a guessed half interval is. The result neither establishes physically measurable jumps nor requires a second time dimension. The next step is to test which conclusion survives when successive changes do not repeat at the same phase.

### Additional search after the first optimization

The result on finite nonzero tolerance used a direct comparison certificate. I also searched for the same extremum as an optimal-control or spline problem. The available results included the general spline reference above. I did not establish an exact published match.

~~~text
sharp optimal control "x''+x" bounded deviation maximize integral control L infinity state constraints cosine convolution periodic optimal recovery spline
"sharp inequalities" second order periodic linear differential operator optimal integral with bounded harmonic oscillator control and state constraints splines derivative inequality
minimax optimal recovery integral arc from support function curvature measure planar estimates optimal control rates convex geometry cosine transform
optimal recovery "Euler L-splines" Kolmogorov width harmonic operator norms integral periodic exact spline comparisons
~~~
