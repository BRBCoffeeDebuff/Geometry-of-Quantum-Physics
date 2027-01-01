# 72R · When square loops fix every rectangle

[Index](README.md) · [Prior work and test design](smallloops-protocol.md) · [Program](smallloops.py) · [Data](smallloops-data.csv) · [Grid](smallloops-grid.csv) · [Controls](smallloops-controls.csv) · [Trials](smallloops-trials.csv) · [Replay](README.md#replay)

**Imagine a wave that is almost absent where a circle closes.** Move it a short distance around the ring, change the phase at a steady rate along the ring and undo both steps in the same order. A tiny part crosses the place where the coordinate goes from one back to zero. That part picks up a different phase. The smaller the move, the harder it is to see that the coordinate is circular.

At the smallest square in our example the unwanted intensity is about $1.2\times10^{-34}$ of the input. Now change the shape. Two rectangles of the **same area** give zero and 50% at the nominally dark output. A wave on an infinite line gives zero for both. The distinction is visible with an ordinary wave instrument.

![A quiet region at the cut hides a circle on small squares. Two rectangles of area pi over two give very different intensities on the circle.](smallloops.png)

A surprisingly simple exact statement survives. If the reference detects every local operator, *perfect* returns to its initial ray along even one sequence of shrinking squares force the usual area law for every rectangle. An error smaller than every power of the side on that reference can still fail. This difference is the main result.

## Why the exact statement holds

Let $U(s)$ and $W(t)$ each be a strongly continuous one-parameter unitary group in the same operator algebra $\mathcal M$. The real parameters are additive and signed. There is no assumed law between families. Use

$$
 L(s,t)=U(s)W(t)U(-s)W(-t).
$$

Take a unit vector $\Omega$ separating for $\mathcal M$, meaning that $A\Omega=0$ for $A\in\mathcal M$ implies $A=0$. For example, if a commuting remote algebra applied to $\Omega$ has dense span, such A vanishes on that whole span. This is where locality can help. Locality alone gives no return rule.

**Claim.** If $|\langle\Omega,L(h_j,h_j)\Omega\rangle|=1$ for some positive $h_j\to0$, there is a single real constant c such that

$$
 L(s,t)=e^{-icst}I\quad\text{for all real }s,t.
$$

The converse holds on every unit vector. The hypothesis is a statement about a ray, insensitive to the phase on the square. It requires perfect coherent return of the entire state.

1. Equality in Cauchy–Schwarz gives $L(h,h)\Omega=z_h\Omega$, with $|z_h|=1$. Separation gives $L(h,h)=z_h I$ on the whole space. Thus interchanging two steps of that size contributes only $z_h$.
2. The group laws let us tile rectangles. For all integers m,n, including negative values by inversion, $L(mh,nh)=z_h^{mn}I$. Choose the nearest integers to $s/h,t/h$ for each h. Strong continuity and boundedness give convergence to $L(s,t)$. Scalars are strongly closed, as is also seen by taking their matrix element on $\Omega$. This argument needs no phase unwrapping.
3. Write the scalar as $\lambda(s,t)$. Commuting one step past two consecutive steps gives multiplicativity in each variable. For fixed t the continuous character of the real line is $e^{-is b(t)}$. This elementary character formula follows by taking a continuous argument near zero, using additivity there and subdividing arbitrary intervals. Uniqueness gives $b(t+u)=b(t)+b(u)$. Continuity of b follows because $\int_0^1\lambda(s,t)\,ds\to1$ as $t\to0$, whereas the integral for a frequency bounded away from zero has modulus bounded strictly below one. Thus $b(t)=ct$. This is the familiar [alternating bicharacter argument](smallloops-protocol.md) after step 2 supplies the missing scalar commutation law.

There is a useful stronger error premise. If $\|L(h,h)-z_h I\|_{\rm op}=o(h^2)$ along that sequence, each interchange costs at most this norm, even on intermediate states. Summing at most $|mn|$ costs proves the same conclusion, without requiring separation. A bound of order $h^2$ alone would hold for any two bounded generators by Taylor expansion. Noncommuting Pauli rotations fail scalar return for general angles. Converting a one-state error to an operator bound is the missing step in the proposed approximate inference.

## The counterexample on a separating state

Use $H=L^2([0,1))$. Addition inside the argument of a function is modulo one. Let

$$
 (U(s)\psi)(x)=\psi(\{x+s\}),\qquad
 (W(t)\psi)(x)=e^{-itx}\psi(x).
$$

Both are strongly continuous groups, by density of Fourier polynomials for shifts and boundedness of x for ramps. Direct substitution gives

$$
 (L(s,t)\psi)(x)=e^{-ist}e^{it\lfloor x+s\rfloor}\psi(x).
$$

On the line the floor term is absent. For $0<s<1$ it affects just $x\ge1-s$. The discontinuity belongs to the prescribed phase ramp at its cut. At a multiple of $2\pi$ the ramp matches across the cut and that extra factor disappears. A physical implementation must realize this spatial phase profile, including its reset.

To get an actual separating state on $B(H)\otimes I$ rather than a single pure packet, set

$$
 \rho(x)=Z^{-1}\exp[-1/(x(1-x))],\qquad
 \Omega=\sum_{k\in\mathbb Z}\sqrt{p_k}\,(\sqrt\rho\, e^{2\pi ikx})\otimes |k\rangle ,
$$

with $p_k=2^{-|k|}/3$, $Z$ the position normalization and zero density at the cut. The second factor is an untouched reference register. The terms have squared norms $p_k$ summing to one. An operator annihilating this vector kills every $\sqrt\rho\, e^{2\pi ikx}$. Their span is dense since multiplication by the bounded $\sqrt\rho$ has dense range by positivity almost everywhere. The reference is therefore separating. Every multiplication operator has expectation given by the density $\rho$. This construction is a laboratory countermodel for the stated algebra assumptions. No relativistic vacuum spectrum or Maxwell dynamics has been established for it.

At the difference port of [72Q](areatest.md), use the bypass $e^{-ist}$, corresponding to c equal to one. Define $M(s)=\int_{1-s}^1\rho(x)\,dx$ for $0\le s\le1$. Then

$$
 p(s,t)=\tfrac14\|(L(s,t)-e^{-ist})\Omega\|^2=M(s)\sin^2(t/2).
$$

For negative s the opposite edge has the same mass by symmetry. The edge bound $M(h)\le h e^{-1/h}/Z$ follows from $x(1-x)\le h$ on the edge. The vector error on positive squares is at most $h^{3/2}e^{-1/(2h)}/\sqrt Z$, smaller than every positive power of h asymptotically. Yet the operator error is $2|\sin(h/2)|$ for $0<h<1$, because a normalized state can be concentrated entirely in the crossing strip. At $(1/2,\pi)$ the two halves cancel in the complex overlap. The loop does not even return this ray. This disproves the all-orders approximate inference.

## Which assumptions mattered?

* Without separation, a packet supported on $[3/8,5/8]$ passes every sufficiently small square **exactly**. The half-circumference test still fails.
* For the finite dyadic list down to $1/64$, use the translation $U(64s)$ instead. Every tested translation is identity. At $s=1/128,t=\pi$ the dark probability with zero phase reference is one half for a uniform density. Tensoring this system with the ordinary line retains any desired nonzero square phase on that finite list. No claim is made about arbitrary other finite lists.
* A nonlinear ramp command $t+t^3$ returns every ray on the line, but contributes phase $-s(t+t^3)$. It violates the additive calibration. Conversely two translations commute and give $c=0$. Changing the units $U(s)\mapsto U(\alpha s)$ changes c by $\alpha$ while preserving the theorem's hypotheses. Orientation reversal changes its sign. In finite dimension d, determinants require $\exp(-idcst)=1$ for all s,t and hence $c=0$.
* Classically one substitutes the translation in the ramp to get the two factors above. In ordinary quantum theory the same operators act on wave functions and the Born rule gives the difference-port probability. A phase-space area in mechanical units requires separate displacement calibration. If $st$ already has units of action, c has units of inverse action. The theorem supplies neither a nonzero value nor an indivisible deposited amount.

## Measured records and numerical checks

The [program](smallloops.py) applies four array operations right to left. On the line the packet is surrounded by empty space so that none crosses the numerical boundary. On the circle the shift wraps. Each Fourier carrier gives the same intensity because the net coordinate shift is zero. This allows a single carrier in the direct calculation. Independent 62-digit quadrature integrates the edge density, with the uniform and compact packets as controls.

* The largest absolute probability differences on grids of 256, 1,024 and 4,096 points per unit were $4.66\times10^{-6}$, $2.91\times10^{-7}$ and $1.82\times10^{-8}$. The largest final complex mean error was below $4.21\times10^{-8}$ over both signs of both commands. At $h=1/64$ direct subtraction gave $3.07\times10^{-33}$ instead of $1.19\times10^{-34}$. That tiny value lies below reliable relative precision of the array calculation. The asymptotic claim rests on the bound.
* The two held-out settings both have area $\pi/2$. At $(1/4,2\pi)$ the dark fraction vanishes. At $(1/2,\pi)$ the circle predicts .5 and the line zero. The third shape $(3/4,2\pi/3)$ and continuous shape scan are exploratory. Only the second setting decides the registered test.
* Use a stable bypass, record both ports and every missed trigger. For a classical optical analogue compare intensities. For binary trials assume a calibrated path measurement on independent preparations. The 1,024-launch simulation with seed 72018 gave 485 dark records on the circle and zero on the line at the primary setting. Sampling standard error at .5 is .015625. The 128-launch series is exploratory. With total bias no greater than .02, the rule of at least 256 dark records against the specified line model has each risk at most $\exp[-2(1024)(.23)^2]<9\times10^{-48}$ by Hoeffding for these two alternatives. Such a small conditional sampling risk makes systematic checks decisive.
* Independently image the position density, the cut and the translations. Verify additivity with split pulses, inverse phases, the ramp near its seam, aperture transmission, path coherence, parasitic modes, loss and readout. A failure beyond the allowed budget challenges the specified realization. A finite null result cannot establish an exact return law.

**Decision.** Scale composition plus exact return on a separating state gives the area dependence with one free coefficient. The circle rules out inferring it from arbitrarily good small-square asymptotics on that input. Retain the equal-area shape comparison as a control on the instrument. There is no distinction from ordinary wave theory in the tested intensities.
