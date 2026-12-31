# 18 · How much can light forget on its way to the detector?

[Research index](README.md) · [Prior work](search.md) · [Frozen tests](protocol.md)

Imagine two paths with a switch on each. Flipping one switch reverses the wave on that arm. Equal switches make one output bright. Opposite switches make the other bright. Suppose both paths compete and the detector learns everything about the winner. Could that be enough?

Write down each path's two possible offers before setting the switches. Among those four offers there is a best one. Whenever that switch is in the corresponding position, the best offer wins, *whatever happens to the other switch*. The detector will give the same answer twice. The right answers in those two cases are different.

Even when changing a switch changes the winning path, the detector can get at most three answers right in four. A pair of waves that meet can get all four right. Timing can expose failures even when the output totals look perfectly ordinary.

~~~text
                                 A₀ or A₁
                              ╭── switch x ─╮             ╭── plus
emission • ──── splitter ─────┤             ├── compare ─┤
                              ╰── switch y ─╯  or add     ╰── minus
                                 B₀ or B₁

         correct port               one possible minimum rule
                y                          y
             0     1                    0     1
       x 0   +     −              x 0   +     +   ← A₀ always wins here
         1   −     +                1   −     +   ← B₀ or B₁ wins here
~~~

Both ordinary waves and one-photon quantum mechanics beat this limit. This is an information test at a common recombiner. It establishes neither Bell nonlocality nor a shorter physical path for light.

## Which distance?

| Quantity | Units | Meaning |
|---|---|---|
| $t,\tau$ | seconds | Lab clock reading and transit time in a static apparatus |
| $\sigma$ here | seconds | Trial extra coordinate with fixed endpoints |
| $\chi$, $\int A\,du$ | radians, dimensionless | Angle of a clock hand and transported phase |
| $b$ | seconds squared | New penalty scale |
| $X_i,p_i,R$ | dimensionless | Residual share, squared gain and adjustment cost after propagation |
| $T,N$ in Note 12 | model sweep duration, action | Neither is a photon flight time |

Fix one source event, static routes and a receiver worldline at a fixed spatial point per port. Allow the arrival event to vary along that worldline. Specifying a future endpoint in a boundary problem requires no signal sent backwards.

### A. Ordinary arrival time

A vacuum ray has zero proper time since $c^2dt^2-d\ell^2=0$. This ties all null routes. Instead use the apparatus clock and a positive, static, isotropic, nondispersive refractive index,

$$
\tau[\gamma]=\frac1c\int n(\mathbf r)|\mathbf r'|\,d\lambda .
$$

Homogeneity in the velocity ensures invariance under monotone changes of path parameter. Varying the path at fixed spatial endpoints gives $d(n\hat{\mathbf t})/d\ell=\nabla n$ in arclength. Constant index gives straight segments. A variation of the crossing point along an interface sets the tangential component of $n_1\hat{\mathbf t}_1-n_2\hat{\mathbf t}_2$ to zero. Thus $n_1\sin\theta_1=n_2\sin\theta_2$ for transmitted rays. In the same medium with reversed normal component it gives equal reflection angles. Angles are relative to the normal. The mirror and allowed reflected route are boundary data.

Arrival time is stationary. Consider the thin point lens away from caustics. Up to a constant and a positive time scale the delay is

$$
F(\mathbf r)=\tfrac12|\mathbf r-(1,0)|^2-\log|\mathbf r|.
$$

Stationarity puts both images on the first axis with $x-1-1/x=0$, so $x_\pm=(1\pm\sqrt5)/2$. The radial and transverse second derivatives are $1+1/x^2$ and $1-1/x^2$. The positive root is a minimum, the negative root a saddle. Both have finite nonzero magnification since $1-1/x^4$ is finite and nonzero. Coherent high-frequency optics sums both amplitudes with their delays and the saddle phase. Retaining the global minimum erases a whole image. The earliest front can still be a useful prediction. See [Perlick and Takahashi & Nakamura](search.md).

### B. A literal second time

Try flat null curves with $c^2(dt^2+d\sigma^2)=d\mathbf r^2$. Choose $t$ by the detector clock and require $dt/d\ell>0$. Admit piecewise smooth paths with equal endpoint $\sigma$, spatial separation $L>0$, minimizing elapsed $t$. Translations and spatial rotations are immaterial. A rotation mixing times changes the chosen clock unless the apparatus is also transformed.

On a straight projected segment take $dt/d\ell=\epsilon/c$ and $d\sigma/d\ell=\pm\sqrt{1-\epsilon^2}/c$, changing sign halfway. Every $0<\epsilon<1$ works. The infimum is zero and unattained. Allowing zero lab time admits instantaneous transit. Restricting to straight geodesics in the full space with these endpoints forces constant $\sigma$ and restores ordinary transit time on that segment.

For the free scalar equation $\partial_t^2\psi=c^2\nabla^2\psi-\partial_\sigma^2\psi$, modes with wave numbers $(\mathbf k,\nu)$ have $\omega^2=c^2|\mathbf k|^2-\nu^2$. Growth rates are unbounded on unrestricted data. The conserved quadratic energy with respect to $t$ contains $-|\partial_\sigma\psi|^2$ alongside $|\partial_t\psi|^2+c^2|\nabla\psi|^2$ by integration by parts with vanishing boundary flux. Projecting out the unstable modes restricts initial data nonlocally. [Craig & Weinstein](search.md) treat constraints of this kind. These failures concern this metric, admissible curves and scalar wave equation. Other theories remain open.

### C. A circular temporal coordinate

Try a clock hand carried along each route. Let $du=n\,d\ell/c$ and $\chi$ be an angle. Calibrate the transport rate $A$ including phase plates. Admit absolutely continuous lifts of the angle with square-integrable derivative. Minimize

$$
C=\tau+b\int_0^\tau (\dot\chi-A)^2\,du,\qquad b>0.
$$

The cost adds on successive segments with a common joining phase. It is invariant under reparametrization and under $\chi\mapsto\chi+\alpha$, $A\mapsto A+\dot\alpha$ with transformed reference endpoints. Interpreting it as an actual arrival time would add a clock law.

For specified endpoint angles and $\tau>0$, lift the endpoint difference by $2\pi k$. The integral of $\dot\chi-A$ is fixed. Cauchy–Schwarz is saturated by a constant mismatch. Minimizing over $k$ gives

$$
C_*=\tau+\frac b\tau\,\operatorname{dist}\left(\chi_f-\chi_i-\int_0^\tau A\,du,\,2\pi\mathbb Z\right)^2 .
$$

Two lifts tie at the antipode. Freeing the final angle makes the penalty zero. Fixing it genuinely changes some rankings. Even then the theorem below applies to every $b$ if the detector gets only the best local proposal. Jointly optimizing an endpoint using *both* arms changes this premise.

### D. A minimum at the detector

Minimizing $|a|^2$ under $z_i+g_i a=0$ gives $R=\min_i X_i/p_i$. Every strictly increasing transformation preserves this ordering. Neither seconds nor action can be read off from the ordering. If the gains already include both waves, the score can depend on both switches. The theorem then does not apply. This places the minimum after interference and leaves the gains and residual measure to explain. [Notes 13–17](../PhaseRouting/FollowUp/README.md) also constrain transfer at finite speed.

## Technical appendix · An exact test of what the detector can learn

Draw $\lambda$ independently of the settings. It may contain arbitrarily correlated randomness, detector memory fixed before the trial and all four potential responses. Given this seed, A depends on $x$ alone and B on $y$ alone. Each produces a candidate with a priority and a full potential record. Select the lesser priority, resolving ties by a preassigned total order on candidates. Return the selected record. Stochastic response to the winning state and seed can be included in the candidates. Any attained arm-local minimum over subpaths reduces to one offer per local setting.

The receiver has no separate access to the settings, the cost difference, the losing state, or even a flag saying the offers tied. For sufficiency allow arbitrary hidden assignments, including priorities correlated with marks and arbitrary tie ranks chosen before the settings. Smooth dynamics or rigid hardware tie rules can only reduce this class.

**Switching bound.** For each seed the least of $A_0,A_1,B_0,B_1$ appears in two adjacent cells, once for even parity and once for odd parity. Its record is identical. Every preassigned binary decoder of that record must fail at least once. The diagram attains three successes with order $A_0<B_0<B_1<A_1$ and marks $+,-,+$ on the first three. Randomly relabel the two settings on each arm and compensate the output sign for the relabeling to distribute the error equally over cells. This proves sharpness. For uniform independent bits the maximum success rate is $3/4$. A fixed-path mixture independent of the settings is restricted to $1/2$. The two forbidden binary checkerboards have a [known combinatorial counterpart](search.md).

The balanced calculation at equal delays gives $P(+|xy)=[1+(-1)^{x+y}V]/2$ for aligned contrast $V$. Hence $V\le 1/2$ in this switching class with complete detection. The bound concerns the four settings with a fixed phase reference. A visibility fitted at an arbitrary offset is a different statistic.

### Full records

Let $P_i$, $i\in\{00,01,10,11\}$, be the four unconditional probability laws on a common standard Borel space of records, including silence. Define finite measures

$$
E=P_{00}+P_{11},\qquad O=P_{01}+P_{10},\qquad H=E\wedge O .
$$

Take the smaller of the two densities with respect to $E+O$ to form $H$. With bins, add within each parity and take the minimum **in each full record bin before summing**. Write $F_M(u)=M\{t\le u\}$ for a measurable record time $t$ with silence at $+\infty$.

**Theorem.** With unrestricted hidden priorities the four laws are realizable exactly when $H(\text{all})\ge1$, equivalently $\operatorname{TV}(E/2,O/2)\le1/2$ with total variation defined by the supremum over events. With priority by the recorded time and ties as above the exact condition is

$$
\boxed{\quad F_H(u)\ \ge\ \max_i F_{P_i}(u)\quad\text{for all }u\text{ including }+\infty .\quad}
$$

Coarsening time allows arbitrary prearranged order within a bin. Passing a coarser test assures existence only for the coarsened data. Failing rules out finer first-arrival explanations that coarsen consistently.

**Necessity.** Let $C$ be the probability law of the globally earliest candidate among all four for each seed. Its record appears at least once on each parity, so $C\le E,O$ and $C\le H$. With temporal priority its time is no later than any of the four actual times. Thus $F_{P_i}\le F_C\le F_H$. The variation identity follows by integrating the smaller density of two equal-mass measures.

**Sufficiency.** Manufacture a hidden model whenever the inequalities hold.

1. Take the earliest unit of $H$ as $C$, splitting the last time slice proportionally if needed. Include infinity when needed. Then $F_C=\min(1,F_H)$ and $F_{P_i}\le F_C$. For arbitrary hidden priorities treat all times as a single rank while retaining them in the mark.
2. Draw a record from $C$. Choose one even cell using probabilities $dP_i/dE$ at the drawn record, and independently one odd cell using $dP_j/dO$. Each pair shares exactly one arm setting. Assign the record to that globally winning candidate. The sublaw of repeated records assigned to cell $i$ is $C_i=(dP_i/dE)C$ for even cells and analogously for odd cells. It is dominated by $P_i$.
3. On the event that cell $i$ was left unpaired, the earliest record has sublaw $C-C_i$. Cell $i$ still needs sublaw $P_i-C_i$. These have equal mass, and the first time CDF dominates the second by $F_C-F_{P_i}\ge0$. For positive mass normalize and couple their times with the same uniform quantile, so the missing time is never earlier. Draw the remaining mark conditional on that missing time. This yields a conditional kernel given the earliest record by disintegration. Regular conditional laws exist on the stated spaces. Zero mass needs no filling.
4. Given the chosen pair and earliest record, use these kernels separately for the two unpaired cells. Their proposals belong to distinct settings of the opposite arm. Put both after the global winner in priority and before the remaining unused proposal, which can be infinite. Resolve equal times in that order. All assignments are part of $\lambda$ before the actual settings are drawn. Each cell now has exactly $C_i+(P_i-C_i)=P_i$.

The construction uses the special adjacency and two remaining cells of a two-by-two design. It makes no sufficiency claim for larger grids. It certifies abstract explanations without deriving a physical mechanism.

### Cases designed to break the argument

* **Suppression after the race.** Let the best candidate always output a miss, eliminating one whole row. Let the other row be correct via the opposite arm's two settings. Randomly choose the removed row and adjust signs accordingly. Half the trials click with perfect parity. This works for hidden priority. It fails when every miss ranks after a click. For symmetric efficiency $\eta$ and aligned positive contrast $V$ among the clicks, with only the two signs and a miss, total overlap is $2(1-\eta V)$. Thus the hidden bound is exactly $\eta V\le1/2$.
* **First arrival.** In that same three-record case the finite-time overlap is $2\eta(1-V)$ when all clicks share a time. The test requires at least $\eta$, hence $V\le1/2$ for any positive efficiency. More generally let $D$ denote any arrival by a fixed cutoff, $W$ a correct decoded arrival by then. For a seed with any such arrival, the global earliest offer arrives twice and makes at least one error. Out of at most four arrivals the correct fraction is at most $3/4$. Averaging over all launches gives $\mathbb E[W-3D/4]\le0$ even with unequal efficiencies. This needs genuine time priority. A suppressed winner is a counterexample to extending it.
* **Why order matters.** Suppose every setting has 1/4 early perfect parity, followed by 3/4 late fair signs. The overlap mass is 1.5, enough for hidden cost. Early overlap is zero against a required 0.25. The time test fails.
* **Why joint records matter.** Suppose equally likely early and late outputs have perfect then reversed parity. Port totals alone and time totals alone are identical across settings. The joint laws have zero overlap. A decoder reversing the late sign succeeds every time.
* **What evades the proof?** Let a tie resolver inspect both phases. It can output their parity even with every cost identical. The same is true if the detector reads the relative phase of two arrivals, or the source knows the settings. These rules remove explicit hypotheses. Removing a set of ties of measure zero cannot affect the bound.

### Check and decision

[Enumeration and mixture solver](races.py) · [All counts](feasibility.csv) · [Control probabilities and margins](controls.csv)

There are 14 possible binary tables out of 16. With two time bins, two ports and silence, 365 of 625 deterministic tables work for hidden cost and 205 for first arrival. In the three-record half-probability grid the counts are 1,032 and 690 out of 1,296. Among 3,188 linear programs across both hypotheses the criterion disagreed with none. Largest successful-fit residual was below $7.2\times10^{-10}$. These are finite checks of the proof. They are not photon trials.

**Decision.** Retire a sole surviving local route as a full account of interference. A geometry retaining both phase histories survives. The detector-only minimum also survives at the price of receiving gains from a separate propagation theory. [Note 19](waves.md) works out how much ordinary wave transport already explains and what a measurement could reject.
