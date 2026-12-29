# 39E · A pathwise energy requirement

[Reader](bright.md) · [Prior work](bright-protocol.md) · [Reproduction](bright-check.md)

Write $J$ here exclusively for the initial nonnegative classical wave action in reference units. Its numerical value is also the initial wave energy divided by $E_0$ at the matched frequency. It is unrelated to the quarter-turn operator elsewhere in this project. Keep the [39D Hamiltonian, units and controls](smooth-proof.md). Fix $q$, with $q=0$ for the primary comparison. Permit arbitrary joint laws of the initial phase and $J$, even including atoms and a dark input.

## Necessary condition

In the notation of 39D the conserved sum gives $|z|^2=J-k$. At all times
$$
k^2-Lk-2g x=-2g x(0)-\int_0^t k\,dL,\qquad L=1+2(r-q).
$$
If $k(T)\ge1/2$, pick $0<d\le1/2$ and take the first time $k=d$. Necessarily $J\ge d$. Up to that point $k\le d$. The control $L$ is nondecreasing, so $\int k\,dL\le d(L(t)-L(0))$. Since $|x(0)|\le\sqrt J$ and $|x(t)|\le\sqrt{J-d}$,
$$
\sqrt J+\sqrt{J-d}\ge h,\qquad h=\frac{d(L(0)-d)}{2g}.
$$
If $h\le\sqrt d$, only $J\ge d$ follows. Otherwise the left side increases strictly with $J$. At equality the difference of the two roots is $d/h$. Therefore
$$
J\ge J_*(d)=\frac14\left(h+\frac{d}{h}\right)^2.
$$
This is a necessary budget. Simultaneously maximizing the two endpoint quadratures and work need not be possible. No claim of sufficiency or optimality over $d$ is needed.

Take $d=1/4$, $q=0$, $g=1/128$, $r(0)=-1/4$. Then $L(0)=1/2$, $h=4$, $J_*=4225/1024$. With $R=\mathbf1_{\{k(T)\ge1/2\}}$ and ideal monitor score $M=\mathbf1_{\{J>5/2\}}$ we have the two pointwise inequalities
$$
R\le J/J_*,\qquad R\le M .
$$
Consequently a known mean $\mathbb E J\le1$ implies $\mathbb E R\le1024/4225=0.24236686\ldots$. Without any moment assumption we still have $\mathbb E(R-M)\le0$. Randomly assigning identical preparations to either arm estimates the two expectations separately. No joint measurement or counterfactual trajectory in the quantum arm is required. The classical argument does require the same input distribution and a monitor sensitive to the same physical wave energy as appears in the Hamiltonian.

For fixed $d$ with $L(0)>d$ the necessary action grows as $g^{-2}$, so bounded mean forces the rate to vanish at least as fast as $O(g^2)$ for this initial momentum. The [39B sweep](chirp-proof.md) has a strictly positive quantum limit under its one-photon assumption.

## Two instructive failures

1. A mean of one does not imply a vanishing hit rate at the fixed strength above. Use action $9/2$ with probability $2/9$ at phase $\pi/16$ and zero otherwise. The two independent numerical solutions give $k(T)\simeq0.832566$ on the bright branch and $-0.000140$ on the dark branch. This is numerical evidence for rate $2/9$ under this law, not a certified lower bound. The monitor also flags the bright branch. A detector that goes blind there can spuriously violate the comparison.
2. A sample of apparently identical energies gives no distribution-free upper certificate for their mean. For any fixed size $m$, take probability $\epsilon=0.01/m$ of energy $1+9/\epsilon$ and otherwise energy 1. The mean is 10 yet with probability $(1-\epsilon)^m\ge0.99$ the entire sample is ones. Replacing 9 by any larger number makes the hidden mean arbitrarily large. This is the elementary rare-contamination obstruction from the [statistical literature](bright-protocol.md). The bounded monitor remains informative because the receiver score is also bounded. An arbitrarily energetic event still contributes at most one hit.

## Limits

This inequality uses classical wave action in a specified mode and the work of a specified controller. An unobserved reservoir, sudden extra force, failed energy calibration or different exchange law can change it. A quantum model of a coherent-state mixture driving a quantized receiver is a different comparator and need not obey it. The result supplies no exclusion of all classical sources or of hidden variables generally. It supplies no novelty claim about Markov's inequality or single-wave mechanics.
