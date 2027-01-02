# A replacement argument for an actual reporting site

[Reader](litshare.md) · [Checks](litshare-check.md) · [Literature and protocol](litshare-protocol.md)

## Statement

Take a classical random triple of fractions $x_1,x_2,x_3\ge0$ summing to one. Assign the three slots by a uniform random injection into $m\ge4$ sites, independently of the division and a prepared joint state of all lamps. The state can be entangled. An active site $i$ answers with a local yes projection $P_i(x)$ depending only on its own input fraction. There is no communication. For now assume

$$
\arcsin\|P_i(x)-P_i(y)\|\le s\pi|x-y|/2 .
$$

This is a maximal subspace angle in radians with the operator norm. The hypothesis concerns the complete readout, including any dilation used for a binary effect. Only the resulting bound on differences of yes probabilities on every conditional state is needed. A local unitary generated per unit action by a Hermitian operator with half spectral width $V$ for total action $A$ suffices with $s=2VA/\pi$. Indeed a vector in the yes space tracks its rotated image at ray speed at most $V$ per action by the variance bound. Bounding the distances in both directions bounds the largest subspace angle. An arbitrary change in the electronics after this rotation need not obey that bound.

Let $p$ denote the probability of anything except exactly one positive answer among the active sites. Set $L=x_i$ on a unique report in slot $i$ and $L=0$ otherwise. Define, for each division,

$$
d_i=\min_{j\ne i}|x_i-x_j|,\qquad
h_s(t)=1-\sin\big(\tfrac\pi2\min(1,st)\big).
$$

Write $J$ for the reporting slot on success, and $1_U$ for the indicator of success. Then

$$
E[1_U h_s(d_J)]\le3p .
$$

For $s<1$, $p\ge h_s(1)/(3+h_s(1))$. For $1\le s<2$, put $b=(1+2/s)/3$, $g=1-\sin(\pi s/4)$. A finite-error consequence is

$$
\boxed{EL\ge \max\left(0,\ b(1-p-3p/g)-\tfrac2s\sqrt{p/3}\right).}
$$

Use $s=1$ in this last bound whenever the upper calibration is smaller. For perfect reports the lower bound $b$ holds on each launch almost surely and is sharp. The constants at positive error have room for improvement.

## Proof with one extra site

Choose a uniform unused site as spare. For each of the three choices of slot to replace, the resulting ordered triple of sites is again uniform. Its failure probability is therefore $p$. For analysis keep all three original local measurements and additionally query the spare on the input of the replaced slot. Ignoring the old answer on that slot gives exactly the replaced experiment by locality. This is an extension of the joint probability model. The light need never be physically duplicated.

Condition on the assignment, fractions and three original answers. The conditional state at the spare is the same for every choice of replacement, since the original projectors act on other factors. On a unique report in slot $i$, write $r_j$ for the spare's conditional yes probability on $x_j$. Replacement fails with probability $1-r_i$ for slot $i$ and $r_j$ for each dark slot $j$. For the nearest dark input,

$$
1-r_i+r_j\ \ge\ 1-\|P_{\rm spare}(x_i)-P_{\rm spare}(x_j)\|\ \ge\ h_s(d_i).
$$

The remaining replacement failure is nonnegative. Average these conditional inequalities. The three unconditional replacement failures sum to $3p$. The argument requires no joint distribution for incompatible settings of the spare. It also works for classical memories if the same conditional probability bound holds. Since $d_i\le1$, the subcritical conclusion follows.

On a unique report with $x_i<1/2$, at least one other fraction lies in $[0,1/2]$, so $d_i\le1/2$. This event has probability at most $3p/g$ for $s<2$. For $x_i\ge1/2$ the larger of the two other shares is at least $(1-x_i)/2$, so $d_i\le(3x_i-1)/2$. Concavity of sine on $[0,\pi/4]$ gives

$$
h_s(d_i)\ge (1-sd_i)_+^2 \ge (3s/2)^2(b-x_i)_+^2 .
$$

The first inequality follows from $1-\cos(\pi u/2)=2\sin^2(\pi u/4)\ge u^2$ at $u=(1-sd_i)_+$. Apply Cauchy–Schwarz to the shortfall on these large-share successes. Counting all other cases as zero gives the stated mean. If $p=0$, a success must have $d_i\ge1/s$, hence $x_i\ge b$ almost surely for $1\le s<2$.

## Sharp cases and costs

A blank local qubit rotated to angle $s\pi(x-l)/2$ and measured in its second coordinate reaches the endpoint on $(b,l,l)$, $l=(1-1/s)/3$. Both the peak speed and the amount enter only through their product. With $s=2$ the setting $\theta=\pi/2+\pi x$ on $(0,1/2,1/2)$ reverses the pattern and gives $L=0$. With $s=0$ one lamp permanently on among four has $p=1/4$, reaching the subcritical bound there. Always assigning slot one to that lamp breaks the argument and permits $L=0$ with $p=0$.

The order $\sqrt p$ in the high-accuracy bound at $s=1$ is unavoidable. With blank independent qubits and angle $\pi x/2$, use $(1-v,v/2,v/2)$. The large site's miss probability is $\sin^2(\pi v/2)$ and the small sites' report probabilities are $\sin^2(\pi v/4)$. To second order $p=3\pi^2v^2/8+O(v^4)$ while $1-EL=v+O(v^2)$. No linear-in-$p$ deficit bound holds uniformly.

No quantum of action has been deduced. In a sustained model one must explain the calibration, the classical division and why a single report exists. A coherent optical state with no pre-existing three amounts falls outside the premises.
