# 66Z · What the leading edge gives away

[Index](README.md) · [Prior work and test design](earlypiece-protocol.md) · [Program](earlypiece.py) · [Data](earlypiece-data.csv) · [Checks](earlypiece-controls.csv) · [Shapes](earlypiece-shape.csv) · [Trials](earlypiece-trials.csv) · [Replay](README.md#replay)

An arbitrarily short delay can undo the [three-lamp obstruction](watchedtap.md) in a surprising way. The front of the wave reaches each final lamp one arm at a time. A perfect reader can remember that first piece, subtract it from the later overlap and infer how much went to the tap. It can then cooperate with the tap using only prior shared randomness.

This gives an exact local imitation of **which lamp lights and when**, for every strictly positive relative delay in the model. The catch is severe. As the delay shrinks, reproducing the same records requires an unbounded sensitivity to the waveform. At zero delay the construction fails.

![With a delay the early field can identify the untouched wave. The required response sensitivity diverges as the delay shrinks](earlypiece.png)

**Physical scope, updated after [67C](erasepath.md).** This argument uses envelopes with exact time boundaries. Distinct square-integrable complex waves with frequencies bounded below cannot agree exactly on an open interval. The analytic amplitude need not itself be a causal detector input. Applying this result to a real receiver requires a separate account of what that receiver can read.

## Three lamps using one random number

Use a known pulse $f$ of unit squared norm supported on $[0,1]$ and nonzero almost everywhere in its interior. Time is in pulse durations. Delay the surviving part of the tapped arm by $d>0$, with all carrier phases included in the fixed settings. Write $f_d(t)=f(t-d)$ and

$$
 A(t),B(t)=\frac{\sqrt a\,e^{iu} f(t)\ \pm\ \sqrt{1-a-z}\,e^{iv} f_d(t)}{\sqrt2},\qquad C(t)=\sqrt z\,f(t).
$$

An ideal time-resolved single-photon measurement has probability density $|J(t)|^2$ at each output $J$. The three integrals sum to one by pointwise cancellation of the cross terms and normalization. A classical model can reproduce that probability law as follows. It is granted a shared uniform number $U\in[0,1]$, a known time origin, exact local complex envelopes, and arbitrarily short memory read and processing times.

1. Each lamp integrates its own squared amplitude up to the present. C knows $z$ immediately after onset from its own amplitude. Set aside the central interval of length $z$ around $1/2$ for C. C fills it from the left at rate $|C(t)|^2$.
2. The outer intervals total $1-z$. A fills them from the left, skipping the central interval. B fills them from the right, also skipping it. Each fires as soon as its filled set reaches $U$.
3. Before the delayed arm starts, A and B do **not** know the interval to skip. Each has accumulated at most $a/2\le(1-z)/2$ from its own end. No skip decision is yet needed. The assigned early labels cannot be revoked.
4. At any time strictly after the delayed onset the received prefix contains sufficient information. Fit the constant coefficient of $f$ on the initial piece of length $\min(1,d)$. Subtract its known continuation locally. The residual on the newly arrived piece is a multiple of $f_d$. Its coefficient has squared magnitude $(1-a-z)/2$. Thus each late station learns $z$, even for destructive interference. At the onset instant there is zero probability of a new mark. This reasoning also covers a gap between pulses and zero coefficients.

The filled sets never overlap in positive measure. Their final lengths add to one and each grows by exactly its incident action increment. The length added between any two times equals the required probability of a mark there. Endpoints are harmless null events. This is a causal rule on this known family of inputs. It needs no postselection, communication or access to the actual future history. It does require constant arm coefficients and a reference pulse known in advance. A classical threshold crossing still does not transfer one unit of energy to that lamp.

## How fragile is it?

Take $a=1/4$ and the three rows of [66W](watchedtap.md). Write $\rho=\operatorname{Re}\langle f,f_d\rangle$ for the nonnegative real shapes below. The two repeated late fields each differ in norm by $\sqrt{1-\rho}/2$, since their difference is a multiple of $f-f_d$ of modulus $1/(2\sqrt2)$. The tap histories agree exactly. The two-mode Gram matrix has smaller eigenvalue $1-\rho$ here.

The designated disagreement probabilities for an ideal one-photon source sum to $2+(1+\rho)/2$. In the no-tap row each late port has weight .5. In each tapped row the bright late weight is $(1+\rho)/4$ and the tap weight is .5.

Freeze the prior random choices. Replace the changed A and B bits in their second occurrences by their first answers. This creates a triangle of three fixed answers with at most two disagreements. Each changed bit can restore at most one point. Thus the probabilities that the A and B answers change under this coupling must sum to at least $(1+\rho)/2$. The construction attains equality. In the tapped rows each bright late station gets an outer quarter of the seed interval and an extra $\rho/4$ at the opposite end. Its symmetric difference from the original half has length $(1+\rho)/4$.

If the change probability on each repeated input is at most $L$ times the local norm difference in units of square root of source action, then necessarily

$$
 L\ \ge\ \frac{1+\rho}{2\sqrt{1-\rho}}.
$$

This is a sharp requirement for these two comparisons. It concerns sameness of answers at the same hidden seed, a stronger premise than mere continuity of observed click rates. The latter can agree perfectly with quantum predictions.

* Rectangular pulse, $0<d\le1$. Here $\rho=1-d$. At $d=1/64$ the required sensitivity is at least 7.9375, and at $1/4096$ it is 63.9921875.
* Interior sine $f(t)=\sqrt2\sin(\pi t)$. Direct integration gives $\rho=(1-d)\cos(\pi d)+\sin(\pi d)/\pi$. The sensitivity now grows as $\sqrt2/(\pi d)$. At the shortest delay coarse midpoint quadrature even returned overlap greater than one. The [refinement record](earlypiece-shape.csv) retains this failure.
* For $d\ge1$ both shapes have zero overlap. For $d=0$ the first piece is absent and the decoder is undefined. Exact alignment restores the old obstruction.

## Verification and experiment

The [program](earlypiece.py) constructs the fields with a mixer matrix. Three independent streaming readers receive only their own successive constant pieces, $a$, $d$ and the pulse clock. They assign subsets of the same uniform interval. A separate formula integrates the one-photon cross term. Cell lengths agree and intersections vanish within $10^{-9}$, including random settings and endpoints. Within each constant piece the fill is linear. Changing the later arm while preserving the first piece leaves early assignments unchanged. The extra shape experiment checks the overlap formula, without claiming realistic finite-bandwidth edges.

At $d=1/64$ the local ceiling for the registered $L=1$ premise is $(2+1/8)/3=.70833$ to shown precision. The conventional [66W noise model](watchedtap.md) predicts .82000 and the 20,000 simulated trials give .81615. A .76 cutoff with adverse score uncertainty .015 bounds false rejection by $\exp[-40000(.76-.015-2.125/3)^2]$ and miss risk by $\exp[-40000(.81999-.015-.76)^2]$. Measure every pair and third lamp, latch the first reported time per channel, and retain missing or late reports. Calibrate pulse mode, phase stability, timing, recovery and source number mixture. The numerical $L$ bound is a separate hypothesis. Detection statistics alone cannot calibrate the same-seed coupling.

The standard one-photon calculation is shorter. The construction adds a seed, exact coherent signal processing, path knowledge and infinite precision. It exposes why merely changing travel time can change the logical conclusion. To test causality directly, arrange the first part of each repeated waveform to be identical until a preselected read deadline, even though later tails will differ.
