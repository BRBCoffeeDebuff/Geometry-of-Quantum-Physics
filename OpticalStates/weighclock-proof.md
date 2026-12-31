# A sharp inverse inequality with a clipped monitor

[Reader](weighclock.md) · [Checks](weighclock-check.md) · [Literature and protocol](weighclock-protocol.md)

Let $K=Q+R$ as [registered](weighclock-protocol.md), $S=\langle Q\rangle$, $C=\langle\min(K,2+w)\rangle$, $0<w\le1$. Write $P$ for switched success. Suppose $\Pr(K\notin[2,2+w))=\delta\ge d$. For any $z\ge0$ put
$$
\lambda_1=(\sqrt{1+z^2}-z)/2,\qquad
\lambda_2=\sqrt{1/2+z^2}-z,\qquad
\Delta=\lambda_2-\lambda_1.
$$
Then with $\beta=2z/3$ and $\gamma=2\Delta/[3(1+w)]$,
$$
P-\beta S-\gamma C\le \tfrac12+\tfrac23\lambda_2-\gamma(2+wd).
$$
This is an inequality on expectations. No upper cap on individual reference energies is required.

### Why four bins suffice

Pinch into $[0,1),[1,2),[2,2+w),[2+w,\infty)$ with weights $a,b,1-\delta,\delta-a-b$. This finite pinching does not affect any allowed probability since every effect commutes with the total. The phase encoding also preserves the bins. Nonnegative reference energy excludes signal orders above zero in the first bin and above one in the second. Even allowing a completely unrestricted receiver within each bin, [52B](insideclock-proof.md) gives
$$
\tfrac32(P-1/2)-z S\le \lambda_2-\lambda_2 a-\Delta b.
$$
Indeed the adjacent-block trace estimate uses only the signal-order projections within a bin. There is no need to condition on a specific energy of a continuous spectrum. The monitor satisfies
$$
C\ge 2+w\delta-(2+w)a-(1+w)b.
$$
Since $\lambda_2\le2\lambda_1$, we have $\lambda_2\ge 2\Delta\ge(2+w)\Delta/(1+w)$. Substitute to obtain the claim. This derivation also allows any other apparatus that cannot make use of coherence **between these bins**.

### Exactness at $S\le1/2,\ C\le2$

Take $a=0$, $b=wd/(1+w)$, $\delta=d$ and use totals $1,2,2+w$ at the lower edges of the remaining bins. Within each occupied block use the corresponding positive top vectors of [52B](insideclock-proof.md) with its multiplier at $L=2-b$. The total $2+w$ uses the same signal vector as two, with all reference orders shifted up by $w$. All means and the score saturate the inequalities. Thus the minimum error under the stated caps is
$$
e_{\min}(w,d)=1/2-\tfrac23 F(2-wd/(1+w)).
$$
This is sharp over allowed spectra. At fixed integer spectrum the width-one window directly tests an atom. With unrestricted spectrum exact optimal error forces $\delta=0$ for every $w>0$ by strict increase of $F$ below two. Taking a countable decreasing sequence gives unit mass at two.

Conversely choose $d=1$ and let $w\downarrow0$. The weights on 1 and $2+w$ are $w/(1+w)$ and $1/(1+w)$. There is never an atom at two. For an absolutely continuous version put a common auxiliary coordinate $r$ uniform on $[0,\epsilon]$ into each sector, with reference generator increased by $r$. This is a normal wavefunction on that interval tensored with the finite state, with the mixer acting trivially on the extra coordinate. Increase the low weight to $(w+\epsilon/2)/(1+w)$ and use the corresponding signal multiplier. This keeps true mean two, signal mean one half and removes all point masses for $\epsilon>0$. For small $\epsilon$ no total lies at two and the scores approach the same ideal as both parameters vanish.

### Broken assumptions

A total or clipped mean alone permits a mixture of one and three with no weight at two. A signal mean of one half can also be arranged in that mixture. A driven receiver ignoring conservation can read the ideal pure three-order signal with a zero-order reference. Its probability at total two is only $1/16$ and its mean total is $1/2$. The calibrated phase encoding, signal spectrum and absence of such a drive are substantive hypotheses.
