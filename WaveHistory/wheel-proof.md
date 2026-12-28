# 27G · Capacity required by a probability law for mark times

[Explanation](wheel.md) · [Prior work](wheel-protocol.md) · [Checks and measurement](wheel-test.md)

## Setup and ordinary prediction

Fix a unit of action $A>0$, so a monochromatic energy unit would be $\omega A$. Use the constant-carrier envelope approximation and an input flux of action $nA|f(t)|^2$, with $\int |f|^2 dt=1$ and positive integer $n$. Write $x(t)=\int_{-\infty}^t |f(v)|^2dv$. This coordinate discards dark gaps. Use strictly increasing $x$ across the support or its generalized inverse and a fixed edge convention. Only spacings in delivered action matter for the model. For the quantum benchmark $A=\hbar$, $f$ is a single occupied mode in ideal time-resolved counting. A quantum number state does **not** supply a deterministic classical current of this shape in every run. This is a premise of the alternative.

At any time cut split the mode creation operator into normalized early and late parts with coefficients $\sqrt{x}$ and $\sqrt{1-x}$. Taking the normalized $n$th power on vacuum yields probabilities $\binom{n}{k}x^k(1-x)^{n-k}$. The multinomial expansion across arbitrary disjoint bins gives the complete counting law. It is equivalent to sorting $n$ independent uniforms in $x$. Bose symmetry is already included in the normalized power. This equivalence does not assert individual paths, apply to general multimode or correlated inputs, or hold for an arbitrary detector. Ordinary classical optics gives the flux. A Poisson counter at prescribed intensity has an additional random total.

## Counting turns

Start at fraction $U\in[0,1)$ of a turn. Let the unwrapped angle in turns be $U+nx$ and release one unit on every positive integer crossing. The count is $\lfloor U+nx\rfloor$ and the store in units of $A$ is its fractional remainder. Use left and right limits at crossings. This is the prior systematic sampling rule in [Douc et al. §2.4](wheel-protocol.md). It needs no signal from the future.

For uniform $U$ the mean count at every cut is $nx$. If $\rho$ is its fractional part, the variance is $\rho(1-\rho)$. The quantum variance is $nx(1-x)$. At $n=1$ every probability agrees. Exact agreement for that continuum of cuts forces $P(U\ge1-x)=x$, i.e. a uniform start. At $n=2$ and $x=1/2$ the count is identically one, whereas the quantum chances are $(1/4,1/2,1/4)$. The wheel has perfectly spaced marks for any starting law. A uniform start is preserved by fixed translations on the circle. The choice of its ensemble, the coupling $2\pi/A$ per action and the physical unit released are inputs. The angle tracks integrated action, not the optical phase advancing at $\omega$. A simultaneous phase rotation of the field does not change the input here. Reversing the angle convention and the counted crossing direction together changes nothing.

**The total is useful information.** Compare a one-unit pulse ending at time $t_*$ and a two-unit pulse with the identical early classical flux and one more unit later. In a slotted guide this is a comparison of one occupied early bin with a normalized superposition of early and late bins occupied twice. A receiver seeing only that classical history with identical initial statistics must give the same early count law. The quantum one-mark probabilities at $t_*$ are 1 and $1/2$. At least one absolute error must be at least $1/4$. An initial signal about $n$, extra variables or different input fluctuations can escape this argument. The two quantum preparations have different reduced early states and cannot be interchanged by a late choice on a fixed preparation. No remote signalling follows.

## The sharp balance restriction

Consider any apparatus producing exactly $n$ unit payments at $x_1\le\cdots\le x_n$. Assume no other inflow or outflow except the prescribed continuous wave, with a store in $[0,B]$ in units of $A$. Initial charge $s$ may be random and arbitrarily correlated with the receiver's seed. Then

$$
 S(x)=s+nx-K(x),\qquad K(x)=\#\{i:x_i\le x\}.
$$

Include the level before each jump, before any mark at zero and after all marks. Coincident payments may be treated in succession. Conservation returns $S$ to $s$ at the end. Define $H=nx-K(x)$ and $v_i=nx_i-i$.

**For one record**, a feasible initial level exists exactly when

$$
 B\ge B_*(x_1,\ldots,x_n)
   =\sup H-\inf H=1+\max_i v_i-\min_i v_i .
$$

Indeed, the pre-release values of $H$ are $1+v_i$ and post-release values $v_i$. They include extrema since the balance rises between jumps and $1+v_1\ge0\ge v_n$. Choose $s=-\min v_i$ for minimum capacity. This is a pathwise statement including ties and endpoints, also when a supremum is only approached. Fixed $s$ requires both $s+\min v_i\ge0$ and $s+1+\max v_i\le B$ separately. For all ideal records up to a null set, fixed $s$ must be at least $n$ and $B-s$ at least $n$ by clustering near the two ends. Thus $2n$ is necessary and sufficient for a fixed preload. Randomizing the preload independently of the whole list of thresholds cannot improve the exact requirement, by conditioning on it.

**For a probability law**, let $Q_n$ denote the uniform order-statistics benchmark. Use total variation $\sup_E|P(E)-Q_n(E)|$. For $B\ge1$, among all such receivers told $n$ and allowed arbitrary private random data the minimum is precisely

$$
 \inf_P\|P-Q_n\|_{\rm TV}=Q_n(B_*>B).
$$

The infeasible set forces the lower bound. For attainability draw the threshold list at initialization from the target law restricted and renormalized to the feasible set, set the preload as above, and pay on reaching the listed thresholds. The field needs only to be integrated up to the present. This can be expensive to generate and assumes knowledge of the total. The discrepancy of this law is exactly the discarded target mass by direct integration. If the feasible set has target probability zero, choose the wheel, which is always feasible at $B\ge1$. For $B<1$ no full unit can be paid instantaneously in this model. With $n=1$ exactly one unit of storage suffices. For all $n$, $B_*\le n$ since a net change on any interval cannot exceed the entire input or the entire payout. Clustering all marks in an arbitrarily small interval approaches $n$ with positive probability. Exact reproduction with freely correlated preload thus requires and allows $B=n$.

These attainability statements give the detector memory of a whole list of addresses, beyond its action store. They bound a resource and do not explain the origin of the thresholds. The output addresses can also be sampled for any finite resolution using partitions. An exact real-valued record here is an idealization.

## Known distribution and a direct check

Under $Q_n$, $B_*/n$ is exactly the one-sample Kuiper statistic for a uniform distribution. [Paltani Eqs. 1 and 4, after Stephens](wheel-protocol.md) give, for $n\ge2$, $1\le B\le2$,

$$
 Q_n(B_*\le B)= n!\left(\frac{B-1}{n}\right)^{n-1}.
$$

For a check, translate a labeled point to zero on the unit circle. The range is unchanged because the balanced path is periodic and only the origin and the vertical offset change. The remaining $n-1$ points are still independent uniforms. In units of delivered action define $y_i=nx_i-(i-1)$, so $y_1=0$. On the event $\operatorname{range}(y)\le c=B-1\le1$, ordering and endpoints are automatic for the inverse coordinates. The joint density in the remaining ordered coordinates transformed to $y$ is $(n-1)!/n^{n-1}$. The allowed volume is $c^{n-1}$ if zero is minimum. For each other minimum at $-u\in[-c,0]$ the volume is $\int_0^c c^{n-2}\,du=c^{n-1}$. Boundaries have zero volume, giving the formula. At $B=1$ every allowed list is equally spaced and the continuous quantum law gives this set measure zero.

For two times at distance $d=x_2-x_1$, the answer reduces to $B_*=1+|2d-1|$. A short gap alone implies $B\ge2-2d$ by examining the interval from just before the first payment to just after the second. **This last inequality needs neither a cyclic reset nor that there were only two payments**. Additional missed payments or dumped action only increase the requirement at a fixed input. An external supply between marks changes it.
