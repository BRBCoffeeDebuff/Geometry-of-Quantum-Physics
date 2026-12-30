# A shortest-arc constraint on moving energy

[Reader](during.md) · [Literature](during-protocol.md) · [Tests](during-check.md)

## 1. What the intervention means

Keep the reference, preparation, optical tests and joint energy fractions of [46N](arcaddress-proof.md). Use normalized time $t\in[0,1]$ and the interaction picture of the **unperturbed** storage dynamics. At each time let $X_k(t)$ denote the local nonnegative fractions of the known energy $E$ in this picture, jointly commuting at that time and summing to at most $I$. They may fail to commute at different times. Work on a common invariant space where this budget holds, including the directions reached by the controls. Assume bounded, strongly measurable generators and well-defined unitary propagators, for instance piecewise continuous matrices.

Set $Y_r(t)=\sum_k c_{rk} X_k(t)$. The only change with the chosen row is the calibrated added generator
$$
 \partial_s U_r(s,t)=i\phi Y_r(s)U_r(s,t),\qquad U_r(t,t)=I,\qquad \phi=\pi/2 .
$$
For a uniform shift over physical duration $L$, in $i b\,d\psi/dt_{\rm lab}=H\psi$ this means adding $-b\phi\sum_k c_{rk}H_k/(LE)$ in the laboratory before changing picture. The sign convention may be reversed throughout. Such a control can do work. The budget on the accessible space and the specified coupling are premises, not consequences of arbitrary driving. The baseline motion at the end is absorbed into the common retrieval $W$. No inversion or intermediate measurement is required.

Let $v=V|j\rangle$ for the named input. We bound
$$
 M_j=\int_0^1 \langle v|(I-X_j(t))|v\rangle\,dt .
$$
This uses separate single-time expectations. There is no joint probability distribution over incompatible times in the argument.

## 2. Recovering the relative phase

Write $U_r=U_r(1,0)$ and $z_{rj}=\langle v|U_r|v\rangle$. The trajectory $e^{-i\phi s/2} U_r(s,0)v$ on the unit sphere with real scalar product $\Re\langle\,\cdot\,,\,\cdot\,\rangle$ has speed at most $\phi/2$, since $0\le Y_r(s)\le I$. Its final angle to $v$ is at most $\phi/2$. Thus $\Re(e^{-i\phi/2}z_{rj})\ge\cos(\phi/2)$, exactly the quarter-arc inequality used in 46N. This argument does not replace a time-ordered exponential by an ordinary one.

Use the same Choi comparison with baseline failure $e_0$ and active failures $e_r$. Each row has a named zero and one. By the two endpoint inequalities of [46N](arcaddress-proof.md),
$$
 |z_{rj}-e^{i\phi c_{rj}}|\le \epsilon_r=(1+\sqrt2)\sqrt{2d}\,(\sqrt{e_0}+\sqrt{e_r}).
$$
Briefly, the ideal output isometry for each row has one environment vector common to all paths. A single column is within $\sqrt{2de_r}$ in vector norm. The overlap $g$ of the two environment vectors therefore obeys $1-\Re g+|\Im g|\le\sqrt{4d}(\sqrt{e_0}+\sqrt{e_r})$ from the extreme paths. This controls the otherwise missing common phase.

## 3. Two curves use the whole budget

Use the two circular patterns, more generally any nonnegative unit columns of the pattern matrix, with named endpoints on every row. Let $\gamma=\min_{j\ne k}(1-c_j\cdot c_k)>0$ including the zero spill column as an alternative. For the circle $\gamma=1-\cos(\pi/[2(d-1)])$. At each time the effective column $Y=(Y_r)_r$ is a convex combination of the columns on the joint spectrum. Hence $\sum_r Y_r^2\le I$ and
$$
 I-\sum_r c_{rj}Y_r\ \ge\ \gamma (I-X_j).
$$

**Key choice of curve.** Vary the starting time while holding the final time fixed. For $a_r=\phi c_{rj}$ compare
$$
 p_r(t)=U_r(1,t)v,\qquad p_r^*(t)=e^{ia_r(1-t)}v .
$$
Then $p'_r(t)=-i\phi U_r(1,t)Y_r(t)v$ almost everywhere. All speeds sample the **same** unperturbed vector $v$. This fails for the usual forward curves, which would sample different perturbed states. Thus
$$
 \sum_r\int_0^1\|p'_r\|^2\,dt\le\phi^2=\sum_r a_r^2 .
$$
With ideal data, $p_r(0)=p_r^*(0)$ by unit norm, and both end at $v$. Each real unit-sphere arc between these endpoints has length at least $a_r$ and squared-speed integral at least $a_r^2$. The unique constant-speed shortest arc is $p_r^*$ since $a_r<\pi$. All inequalities must be equalities, so $p'_r=-ia_r p_r$. Cancel the unitary to obtain $Y_r(t)v=c_{rj}v$ almost everywhere. The column inequality forces $X_j(t)v=v$ almost everywhere. For a finite basis a common full-measure set works for all columns, so every coherent input there has the ideal vertex law. Under continuous motion this holds at every time.

## 4. Stability without measuring the path

Let $h_r=p_r-p_r^*$, $D=\sum_r\int\|h'_r\|^2$, $Q=\sum_r\int\|h_r\|^2$, $S=\sum_r\epsilon_r$ and $G=1-\sum_r\int\|Y_r(t)v\|^2\ge0$. Integrals here are over $[0,1]$. Then $h_r(1)=0$, $\|h_r(0)\|^2\le2\epsilon_r$ and
$$
 Q\le \frac{2}{\pi^2}D+\frac43 S.
$$
Indeed subtract $(1-t)h_r(0)$, use the Dirichlet Poincaré inequality on the remainder and add the terms with squared-norm factor two. The derivative of the remainder has integrated square smaller by $\|h_r(0)\|^2$.

Expand the squared speeds about $p_r^*$ and integrate by parts. Since $(p_r^*)''=-a_r^2 p_r^*$ and $2\Re\langle p_r^*|h_r\rangle=-\|h_r\|^2$, the interior cross term is $-a_r^2\int\|h_r\|^2$. At the initial endpoint the tangent tests the imaginary part of $e^{-ia_r}z_{rj}$, costing at most $2a_r\epsilon_r$. Consequently
$$
 \phi^2 G+D\le\phi^2Q+2\phi S,\qquad
 \phi^2G+D/2\le H S,\quad H=2\phi+4\phi^2/3.
$$
As $p'_r+ia_r p_r=h'_r+ia_r h_r$,
$$
 R=\phi^2\sum_r\int\|(Y_r-c_{rj})v\|^2
 \le 2D+2\phi^2 Q\le 3D+(8\phi^2/3)S.
$$
Finally $2\phi^2\gamma M_j\le\phi^2 G+R$ by expansion. Therefore
$$
 \boxed{M_j\le \frac{6H+8\phi^2/3}{2\phi^2\gamma}\sum_r\epsilon_r .}
$$
Clip to one. Constants are conservative. For arbitrary inputs the average single-time transport error is at most $\min(1,\sqrt{\sum_j M_j})$. Apply the column Lipschitz estimate at the end of [46N](arcaddress-proof.md) at each time using the sum of actual column errors and then Jensen. No assertion about joint histories or the [46P](coherentfault-proof.md) sharper frozen estimate is needed.

## 5. Short proof for binary patterns

For one row and one path, $c=c_{rj}\in\{0,1\}$. Remove the ideal scalar phase. The remaining evolution has generator $\pm i\phi A(t)$ with $A=Y_r$ or $I-Y_r$, $0\le A\le I$. Put $m=\int\langle v|A|v\rangle$. The first-order term of the survival amplitude is $\pm i\phi m$. The remainder in modulus is at most
$$
 \phi^2\int_{s<t}\|A(t)v\|\ \|A(s)v\|\,ds\,dt\le\phi^2 m/2 .
$$
This is an exact two-step Duhamel expansion, with the intervening unitary between $A(t)$ and $A(s)$ left intact. The last inequality uses $A^2\le A$. Thus $m\le\epsilon_r/[\phi(1-\phi/2)]$. If the minimum relative Hamming distance including spill is $\rho$, average these mismatches over rows to get $M_j\le\mathbb E_r\epsilon_r/[\rho\phi(1-\phi/2)]$. Exact comparisons again force the correct assignment at almost every time.

## 6. What cannot be inferred

A complete exchange on any subinterval of length $h$ followed by its undoing gives a binary projection failure $\sin^2(\phi h)$ with perfect baseline. The average wrong fraction $h$ therefore really can scale as the square root of the failure. A peak of one can occur at any chosen time no matter how small the admitted positive error. Continuous ramps approximate these examples when there is no uniform speed bound. If a nonuniform probe has zero weight somewhere for a whole interval, even exact data cannot constrain that interval. A positive envelope measures its own weighted time. The unweighted conclusion requires the uniform probe or an independently known lower bound on coverage.
