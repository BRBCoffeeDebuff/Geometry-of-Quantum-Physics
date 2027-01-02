# Energy receipts constrained by a separate surface

[Reader](portwitness.md) · [Checks](portwitness-check.md) · [Literature and protocol](portwitness-protocol.md)

### Model

Work in common energy units. A finite set of orthogonal incoming sectors has local energies $n=(n_i)$. The initial joint reserve is a fixed pure state $\chi$ at the start of the test, with local energy supports $S_i$ having finite, attained extrema. A marked arrival may already be correlated with the reserve if a preparation stage used it. In that case use the **same** target state from before preparation and require the same support bounds at ingress. All other receiver inputs have zero energy. An external screen has pure state $e_n$ on sector $n$, tensor factored on that sector. It exchanges no energy with the sector and stays outside receiver control. Use a joint mark if several screens are needed.

Each reader preserves its local total, with no further exchange between sites. Let $d_i$ be all output energy there apart from the returned share. Include waste, work stores, surviving carriers and detector excitations on the appropriate side of the balance. Read $(y,d)$ on the screen and outputs. These observables commute with a final projection onto $\chi$ on the reserve. We allow a dilation of the operations with all energy and records included. There is no requirement to preserve an unknown message.

### Support argument

For effect $E_y$ set $A_y=\{n:\sqrt{E_y} e_n\ne0\}$. On any nonzero pair $(y,d)$ the output share at site $i$ has support contained in

$$
H_i(y,d)=\bigcup_{n\in A_y}(S_i+n_i-d_i).
$$

Move the screen filter before the receivers. For each allowed summand, local conservation sends an incident reserve level $j$ into $j+n_i-d_i$. A sum of such vectors cannot create support elsewhere. We use enclosure because cancellation may shrink the support.

If the restored state has unit overlap probability with $\chi$, it factors from every other system by purity. Thus $S_i\subseteq H_i(y,d)$ for **every** nonzero pair. The lowest and highest levels separately give

$$
\min_{n\in A_y} n_i \ \le d_i\le\ \max_{n\in A_y}n_i .
$$

A mark singling out just vacuum or just nonvacuum already gives one useful constraint if energies are nonnegative and the gap is known. If $A_y$ fixes $n_i$, equality follows. No intermediate history variable has been assigned. Ignoring heat or local drives, restoring only an average, or letting the reader erase the screen invalidates steps in the proof.

### A little evidence suffices in the exact limit

For linearly independent pure marks with Gram matrix $G$, a contraction sends $e_n$ to $\sqrt{\eta}|n\rangle$ with $\eta=\lambda_{\min}(G)>0$. Indeed the input squared norm of a linear combination with coefficients $v$ is $v^\dagger G v\ge\eta\|v\|^2$. Complete the filter by a failure outcome. This is the [known equal-success discrimination construction](portwitness-protocol.md). Each successful result isolates the receiver input of one sector with a nonzero multiplier. The argument above therefore annihilates the wrong receipt components of **each** sector under the original reader. By linearity they vanish even if the screen is never read. Sector norms are preserved and their outgoing receipts orthogonal, so their energy histogram is unchanged. No conditioning on successful trials enters this conclusion.

For one unit on two paths, $c=|\langle e_L|e_R\rangle|$ gives $\eta=1-c$. Every $c<1$ suffices. Identical marks give no such inference from this filter. For several paths mere pairwise distinction need not give independence. This result uses a quantum norm rule and an existing excitation. It does not fix an action scale, or imply that a photoelectron is emitted.

### A finite tolerance

Write $F=\Pr(\text{project onto }\chi)$ unconditionally. Set $\Delta_{yd}$ to the maximum, over sites, of the target share probability outside $H_i(y,d)$. Conditional return is at most $1-\Delta_{yd}$ by projecting $\chi$ into that allowed subspace and applying Cauchy–Schwarz. Hence

$$
1-F\ \ge\ \sum_{y,d} P(y,d)\Delta_{yd}.
$$

Include inconclusive outcomes. One may replace the separate tests by the joint allowed support. For $\chi=\sum_{j=0}^K r_j|j,K-j\rangle$ with full support, a certified left arrival and right receipt exclude final $j=0$. The reverse excludes $j=K$. With equal edge probabilities $b$, this implies $1-F\ge b P(\text{certified mismatch})$. The left-to-right term alone always uses $|r_0|^2$. This can be arbitrarily weak. A small error in the **support assumption** itself needs separate treatment. Tiny extra input amplitudes can change an extremum.

### A device that nearly returns the reserve

Use orthogonal neutral flags copying the local input occupations. On left incidence and $j<K$ the left store accepts a tick, and the right releases a tick locally because it sees vacuum and has a tick available. At $j=K$ neither exchange is made. On right incidence both store levels stay put. Each rule needs only local information. On the input subspace distinct local columns remain orthogonal within every total, so the maps extend to conserving unitaries with initially blank flags. The joint flags cost memory and are excluded from the return test.

For incident left probability $p$, the left receipt probability is $p|r_K|^2$. Projecting the three orthogonal record components separately gives

$$
F=1-p+p\left(\left|\sum_{j<K}\bar r_{j+1}r_j\right|^2+|r_K|^4\right).
$$

For $r_j=\sqrt{2/(K+2)}\sin((j+1)\pi/(K+2))$ the shift overlap is $\cos(\pi/(K+2))$ by the sine addition rule. The endpoint probability falls as $K^{-3}$ and the failure probability as $K^{-2}$. Every finite example respects the support bound. The joint limit defeats any inference from high return alone without resource information.
