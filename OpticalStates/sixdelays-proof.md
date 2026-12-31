# From saturated readings to orthogonal translations

[Reader](sixdelays.md) · [Checks](sixdelays-check.md) · [Literature and protocol](sixdelays-protocol.md)

## Meter assumptions

Use [58F](returnmodes-proof.md) with total action two and $E_i\le I/2$. Let $A_i=2E_i$, $q_i=\langle A_i\rangle$. A one forces $A_i v=v$ and a zero forces $A_i v=0$ by positivity. Any two different prescribed binary pairs differ at a port, hence their inputs are orthogonal. More generally, if at **each** delay the sum outside its prescribed pair is at most $\epsilon\le1/2$, every required high is at least $1-\epsilon$. Split an overlap using $I=A_i+(I-A_i)$ at a differing port. Cauchy gives
$$
 |\langle v,w\rangle|\le\sqrt{q_i(v)q_i(w)}+\sqrt{(1-q_i(v))(1-q_i(w))}\le 2\sqrt{\epsilon(1-\epsilon)}.
$$
For the last inequality put $q=\cos^2\theta$ with $\theta$ in the first quadrant. This refers to full continuous readings. Observing only one of the two bright exits by sampling a single photon would give a different inference.

## Clock inequality on the half-line

Normalize the spectral measure by incident action. Let $x=\tau(\nu-\nu_0)\ge0$ with ordinary frequency in Hz and a common lower bound $\nu_0$ fixed in advance. For the [traveling wave](../ActionScale/boundary-proof.md), the measure is proportional to spectral energy divided by angular frequency. Thus $\bar x=\tau(\mathcal E/(2\pi\mathcal A)-\nu_0)$ for energy $\mathcal E$ and action $\mathcal A$. Use positive frequencies only. A delay of $j\tau$ multiplies the spectrum by $e^{-2\pi i jx}$ up to a common phase per pulse. Overlap at difference $k$ has magnitude $|\int e^{-2\pi ikx}\,d\mu|$. Stationarity of each $E_i$ under translation would make every $q_i$ constant, so the construction below requires a timed reference.

Here is a direct proof of the [known clock bound](sixdelays-protocol.md). For $N\ge2$ take a real trigonometric polynomial $P$ of degree at most $N-1$ and period one with
$$
 P(j/N)=j/N\quad (0\le j<N),\qquad P'(j/N)=1\quad(1\le j<N).
$$
These $2N-1$ linear conditions have a unique solution. A homogeneous solution has at least $2N-1$ zeros with multiplicities, too many for a nonzero polynomial of this degree after multiplying by the appropriate power of $e^{2\pi ix}$. Its constant coefficient is $(N-1)/(2N)$ by discrete averaging.

Let $g(x)=x-P(x)$. On one period $g'$ has at most $2N-2$ zeros counting multiplicities, since its constant term is one. The $N-1$ prescribed derivative zeros and the $N-1$ Rolle zeros between successive prescribed value nodes exhaust the count. Hence the interior nodes are exact double zeros of $g$. No additional value zero is possible between nodes or after the last node by Rolle. Since $g(1)=1$, the sign is positive off the nodes on $[0,1]$. Also $g(x+1)=g(x)+1$. This proves the minorant and identifies all contacts without assuming the wave is periodic.

For orthogonal translations the first $N-1$ moments vanish, giving $\bar x\ge\int P\,d\mu=(N-1)/(2N)$. Equality forces support on just the nodes and the Fourier equations force equal weights. For $N=6$ the sum of the magnitudes of the sine-cosine coefficient pairs is 0.67269031 approximately, computed by the [interpolation solve](sixdelays.py). An exact expression is
$$
 C=\sum_{k=1}^{5}\sqrt{[(6-k)/36]^2+
 [((1-k/6)\cot(\pi k/6)+1/\pi)/6]^2}.
$$
Indeed the negative of the first term inside the first square is the cosine coefficient, and the negative of the second bracket is the sine coefficient, as substitution or the discrete Fourier transform of the samples and derivatives verifies. Thus $\bar x\ge5/12-2C\sqrt{\epsilon(1-\epsilon)}$. This error estimate is conservative.

## Realizations and control

Use the normalized six-point Fourier matrix $F_{kj}=e^{-2\pi i kj/6}/\sqrt6$ and transform the six frequencies by $F^\dagger$. At a prescribed delay only the named mode remains. Split that mode equally into two separately retained output shapes in the designated groups. Each output effect is half a projection. For a traveling pulse choose six translated copies of one spectral band of width $0<b<1/6$ in $x$, with uniform action weight on each. Apply the same transform at each within-band offset. The offset contributes just a common phase, so the labels remain exact while the price increases by $b/2$. Discrete lines require a modal clock or a periodic idealization. All bands can be carried above a positive optical edge. Exact band limits do not describe a compactly supported pulse.

For the uncapped construction order the pairs $12,13,14,34,24,23$. Let $Y$ be the four-by-six incidence matrix divided by $\sqrt2$. Its columns have unit norm. Its Gram matrix has first row $(1,1/2,1/2,0,1/2,1/2)$ and is circulant because complementary pairs are three steps apart. Thus $YF^\dagger$ has orthogonal columns of squared lengths $(3,1,0,1,0,1)$. Normalize the four nonzero columns for the sorter and weight frequencies $0,1/6,3/6,5/6$ by $(3,1,1,1)/6$. Propagation gives exactly $Y$ at the six delays. The mean is $1/4$ and a single output can take the entire pulse on other inputs since this sorter is unitary. This is an upper example for the uncapped problem.
