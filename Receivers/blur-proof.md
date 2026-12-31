# 32B · The sharp ceiling for independent private fluctuations

[Reader's version](blur.md) · [Protocol and earlier results](blur-protocol.md) · [Code](blur.py)

## Local information and the classical model

Use uniform ordered pairs of distinct receivers among $m\ge2$ as in [32A](pair-proof.md). Condition on the entire common past $\lambda$, including the source realization, apparatus states, any shared noise and plans made before the setting choice. Assume assignment is independent of this information. Each selected station receives one local signal. Its law depends on the station and its role, never the other address. Conditional on $\lambda$ and the addresses, the two local draws are independent. The station's response uses only this signal, its existing information and any independent randomness. Information about the arm must be included in the signal if available, including control leakage.

Bound the total variation distance between the two local signal laws at each station for every $\lambda$ by $0\le d\le1$. Use the supremum difference of event probabilities. A local response taking values in $[0,1]$ cannot increase the distance, by integrating its level sets. Thus the conditional firing probabilities $p_i,q_i$ of each station in the two roles obey $|p_i-q_i|\le d$.

**Baseline.** Use a maximal coupling at each station to draw its two potential signals. Choose independent couplings across stations so that actual different stations still get independent signals given $\lambda$. The expected fraction of changed answers is at most $d$. With $B$ the equal-field ceiling in 32A the score-only bound gives $B+(1-B)d$. We can do better by retaining independence in the optimization.

## Theorem

Put $b=m$ when $m$ is even and $b=m+1$ otherwise. The sharp conditional and unconditional upper bound on the probability of exactly one report is

$$
S_{\max}(m,d)=\frac{b+\max(0,d(bd-2))}{2(b-1)} .
$$

It stays at $B=b/[2(b-1)]$ through $d=2/b$. For two stations it is always one. For four stations $d=.2$ the coupled bound is .73333 and the exact bound is .66667. At $d=1$ all sizes permit perfect disagreement.

**Proof.** For a fixed common past the score is the average of $p_i(1-q_j)+(1-p_i)q_j$ over $i\ne j$. The absence of self-pairs makes it affine in each station's pair of probabilities with the others fixed. A maximum therefore occurs at vertices of the square intersected with $|p_i-q_i|\le d$. Set

$$
u_i=p_i+q_i-1,\qquad v_i=p_i-q_i.
$$

Vertices are $(u,v)=(\pm1,0)$ or $(\pm(1-d),\pm d)$ with signs independently chosen, allowing degeneracies. Expansion yields

$$
2m(m-1)(S-\tfrac12)=
\sum u_i^2-(\sum u_i)^2+(\sum v_i)^2-\sum v_i^2 .
$$

If $k$ stations use the second type, align all nonzero $v_i$ to maximize this expression. With $U=\sum u_i$ the result is
$$
F=m-2kd+k^2d^2-U^2.
$$

For even $m$, dropping $-U^2$ gives a convex quadratic in $k$ whose maximum occurs at 0 or $m$. Both endpoints allow exactly balanced signs in $u$, so the larger one is sharp.

For odd $m$, the endpoint scores for $F$ are $m-1$ and $m-1+(m-1)d((m+1)d-2)$, obtained by balancing the signs as closely as possible. To prove no intermediate $k$ helps, write $U=a+(1-d)c$ where $a$ sums the signs of the $m-k$ first-type vertices and $c$ the remaining signs. Since $a+c$ is odd,

$$
|U|\ge 1-kd,\qquad |U|\ge 1-(m+1-k)d .
$$

The second follows from $U=(1-d)(a+c)+d a$. Put $A=kd-1$, $L=(m+1)d-2$. Then $F=m-1+A^2-U^2$ and $|U|\ge\max(-A,A-L,0)$.

* If $A\le0$ or $L\le0$, $F\le m-1$.
* If $0<A<L$, then $A^2<L^2\le (m-1)d L$ because $d\le1$.
* If $A\ge L>0$, then $A^2-U^2\le A^2-(A-L)^2=(2k-m-1)d L\le(m-1)dL$.

This proves both parity cases. Averaging over $\lambda$ preserves the bound. To attain the nonconstant branch let the input laws have a common part of mass $1-d$ and two disjoint exclusive parts of mass $d$ each in their respective laws. All stations say yes on the first exclusive part and no on the second. Split the stations as evenly as possible into constant yes and constant no on the common part. This realizes the required vertices, including with shifted uniform intervals at fixed known brightness. The constant branch uses a balanced division ignoring the light. This is sharp over the specified class, even though particular devices can have much lower scores.

**Independent checks.** Directly enumerate all six possible response vertices and every ordered route for $m\le6$. Count multiplicities through eight stations. Separately solve a mixed-integer program with three response bits per station on the common and two exclusive intervals. Each ordered distinct pair and each pair of local intervals contributes a weighted disagreement edge. For bits $x,y$ maximize its edge variable under the upper bounds $x+y$ and $2-x-y$. This method needs neither the parity argument nor a presumed strategy. [Checks](blur-data.csv) include held-out five stations and $d=.33$, agreement within $10^{-9}$ for enumeration and $10^{-6}$ for the optimization subset. [Ceiling curves](blur-curve.csv).

## Apparatus and statistics

Assume the only accessible field at a receiver is a scalar times a fixed normalized waveform. The scalar's squared magnitude is power in common units. Both roles are dark together or their initial powers satisfy $|\log(P_1/P_2)|\le D=.024$ at every station for every permitted launch. Apply a fresh hidden uniform phase and independent log power loss $U\sim{\rm Unif}[0,W]$ to each occupied arm. The field multiplier is $e^{-U/2+i\phi}$. Output log powers are shifted intervals of length $W$, and output phases have the same independent law. Hence $d\le\min(1,D/W)$ by the overlap length, regardless of absolute brightness. At $W=.12$, the bound is .2. This requires a conditional power ratio, never just an average. A known linear splitter with one populated classical mode, an empty second input and fixed calibrated paths is one way of modeling it. Unknown classical fields in that second input need separate treatment.

For the number mixture, phase drops out of standard counting in separated arms. Given independent losses let $A_i=\eta e^{-U_i}/2$, $\eta=.80$, the probability of detection in a specified arm per input photon. With source generating function $F(s)=.02+.97s+.01s^2$ and dark survival $k=.9999$,

$$
V=kE F(1-A_1),\quad Z=k^2 E F(1-A_1-A_2),\quad S=2(V-Z).
$$

With $a=EA_i$ and $b_2=EA_i^2$, use $E e^{-jU}=(1-e^{-jW})/(jW)$ for $j=1,2$. Thus $V/k=1-.99a+.01b_2$ and $Z/k^2=1-1.98a+.01(2b_2+2a^2)$. An independent two-dimensional Gauss integration checks both at $10^{-9}$. For coherent mean .99 replace $F(s)$ by $\exp(.99(s-1))$, giving $Z=V^2$ after averaging. [Loss scan](blur-loss.csv). The actual experiment must propagate measured deviations from balance into the power and systematic estimates. The reference numbers use the nominal balance even though the classical ceiling tolerates the full bounded variation.

Use the [same herald and gate design](pair-proof.md#how-to-run-and-interpret-the-test), choosing the private controls after isolating the source. Log transmitted powers and phases in independent calibration trials. Check mode purity, phase range, extinction, spectrum, timing, shared electronics, paths to unselected stations, separation of the two random sources and whether the settings are visible to a receiver. Test unconditional local counts and times versus routing and previous exposures. Include afterpulses, recovery, background and input-number tails. No simulated waveform or timestamp is claimed. Monitor operation at zero and at full input. Finite observations cannot verify an unrestricted full-signal total variation bound. A physical mode restriction and control law, or a bound on the measurement resolution, are essential to the interpretation.

The predeclared test on $n=16,384$ independent gates rejects for $\widehat S>.70$. With combined systematic error .010, the worst-case size bound is $\exp(-2n(.70-.010-2/3)^2)<1.79\,10^{-8}$ and the miss bound at $S=.737775137587$ is $\exp(-2n(S-.70-.010)^2)<1.06\,10^{-11}$. A known fraction $\epsilon$ of arbitrary bad launches can increase the classical score by up to $\epsilon(1-2/3)$ and has to fit inside the budget together with all other errors. At .2 distinguishability the simple coupled ceiling plus systematic allowance would already exceed the cutoff. The sharper result matters to this design.

[Design](blur-design.csv) · [Trials](blur-test.csv) · [Local routes](blur-routes.csv). One primary decision. All 28 aggregate cells from seven cases fell within Bonferroni 99% simultaneous binomial prediction ranges. Routing, attenuation and loss are sampled separately. The phase uniformization is integrated analytically because the simulated photon counter is phase insensitive. Numerical mesh points supply no additional trials.

## Attempts to break it

1. **Shared dither.** For a fixed classical test flash let the log losses be $U,U+.024$ with the same $U$ on both arms. The marginal total variation remains .2. A response alternating with the parity of $\lfloor U/.024\rfloor$ reverses under the shift. All pairs disagree. An independent common bit may flip both answers to balance the local rates. Conditioning on the shared randomizer would restore conditional independence but then the conditional total variation is one.
2. **Visible dither.** With independent settings exposed to each receiver, subtract the known local loss from the measured log loss of a fixed source and identify the arm exactly. A separate polarization marker works as well. Both examples violate the full-input overlap premise.
3. **Discrete attenuation.** For $n$ uniformly spaced log losses including 0 and .12, a shift of .024 equals $(n-1)/5$ steps. If this is nonintegral, the supports are disjoint. Even with ten thousand steps a shift of $.024/\sqrt2$ gives no equal atoms. The [finite list check](blur-discrete.csv) uses exact index arithmetic. A fixed detector with modest precision may see almost no difference. The supremum over arbitrary responses is a different question.

**Assessment.** Two local probability coordinates per station replace unknown sensitivity curves. Their allowed polygon, plus independent sampling and a common upper limit on path information, explains the plateau. The conventional photon prediction needs just the two moments of the attenuation in this example. The geometry simplifies an exclusion proof. It has relocated the issue to the preparation of the waves and the isolation of the receiver. It does not identify a physical minimum route, fix action spacing or improve on the quantum prediction.
