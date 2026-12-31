# A mean energy bound with no separate controlled bypass

[Reader](selfreference.md) · [Screen](selfreference-protocol.md) · [Reproduction](selfreference-check.md)

## 1. Model and phase comparison

Use [46N](arcaddress-proof.md) for two stationary receivers. Keep its trusted optical reference, but drop the operator ceiling on total stored energy. Let $X_1,X_2,S$ be strongly commuting nonnegative energies in units of a specified $E>0$, including all other storage in $S$. Let $v_j=V|j\rangle$ be orthonormal captured inputs. Assume
$$
 \tfrac12\sum_j\langle v_j|(X_1+X_2+S)|v_j\rangle\le1+\delta,\qquad\delta\ge0 .
$$
Finite quadratic-form means suffice. Input preparations can be mixed by purification. The common readout $W$ is an isometry including all unobserved records.

Let $q=\pi/2$, $U_k=e^{iqX_k}$ for the two active settings, $U_0=I$. Define ideal path phases $d_{kj}=i$ if $k=j$ and 1 otherwise. Each unconditional Choi test projects the returned light and untouched reference onto $2^{-1/2}\sum_j d_{kj}|jj\rangle$. Let its failure probability be $e_k$. No information about the setting reaches $W$ except through the stated unitary. A constant common phase per setting cancels. A gate that reads the path label and supplies the nominal phases instead of coupling to stored energy can fake the result.

On row $k$, let $z_A$ denote the expectation of $U_k$ on its own path and $z_B$ on the other. Then
$$
 |z_A-i z_B|\le r_k=2(\sqrt{e_0}+\sqrt{e_k}).
$$
To verify this, remove $d_{kj}$ from each returned vector and swap optical labels on the second vector to align the named outputs, leaving other optical outcomes unchanged. The squared norm of their average is at least $1-e_k$, by projecting it onto the first optical label. Each vector has norm one, so their difference has norm at most $2\sqrt{e_k}$. Compare their inner products with the corresponding aligned baseline vectors. The swap cancels within each inner product and the difference costs at most $r_k$. This uses no fixed phase for the environment.

## 2. Two simultaneous energy bounds

Set $b_1=q-1$ and $\kappa=1-(1+2b_1)/\pi=1/\pi$. For $t\ge0$,
$$
 \begin{aligned}
 t&\ge1-\cos t+b_1\sin t,\\
 t&\ge b_1(1-\cos t)-\sin t+\kappa t.
 \end{aligned}
$$
For the first inequality the difference has derivative $1-\sin t-b_1\cos t$. On the first period it increases, decreases, then increases, with minima zero at $0$ and $q$. This follows by solving $\sin t+b_1\cos t=1$ on that period. Later periods add $2\pi$. The second follows for $t\le\pi$ from $\sin t\ge0$, $1-\cos t\le t$ and $b_1<1-\kappa$, and for $t\ge\pi$ from $2b_1+1=(1-\kappa)\pi$. The first is an instance of the [supporting line method](selfreference-protocol.md).

Apply the first line at $t=qX_k$ on input A and the second on B. Denote the respective means of $X_k$ by $a_k,m_k$. All phase terms combine into $-\Re(z_A-i z_B)+b_1\Im(z_A-i z_B)$. Thus
$$
 a_k+m_k\ge 1+\kappa m_k-\sqrt{1+b_1^2}\,r_k/q. \tag{1}
$$
A bar denotes the average of the two rows, or of the two inputs for spill $s$. The independent energy bound gives
$$
 \kappa\bar m+\bar s\le \delta+\sqrt{1+b_1^2}\,\bar r/q. \tag{2}
$$
For zero errors and $\delta=0$, all unintended and spill energies vanish almost surely. Thus $z_B=1$, $z_A=i$, which admits only $X_k=1,5,9,\ldots$ on the intended input. The mean cap removes all levels above one. Equivalently, equality in the first trigonometric bound allows only zero and one and the phase selects one. For a coherent combination the two stored columns are in disjoint joint eigenspaces. The spectral probabilities on the two whole assignments are the squared path amplitudes by the Born rule. No choice of energy spacing was assumed.

## 3. Finite sensitivity

For the intended input let $u_k=\mathbb E_A(1-X_k)_+$. For $0\le x\le1$, $1-\sin(qx)\ge(1-x)^2$ by the chord lower bound on $\sin$ on $[0,\pi/4]$. Also $1-\Re z_B\le q m_k$. Thus
$$
 u_k^2\le1-\Im z_A\le q m_k+r_k .
$$
Let $D$ be the average over the two basis inputs of the expected sum of absolute energy errors on both bodies and spill relative to the intended whole deposit. Then
$$
 D=\bar a+\bar m+\bar s-1+2\bar u
 \le\delta+2\sqrt{q\bar m+\bar r}.
$$
Equations (1) and (2) give $O(\sqrt e)$ unintended mean and $O(e^{1/4})$ absolute error for $e=\max e_k$ at $\delta=0$. These finite statements are about the two basis inputs. They control actual energies even when the spectrum is unbounded. They give no positive lower bound on exact target occupancy at nonzero tolerance.

## 4. Why both powers are necessary

Choose a small $h>0$, $p=\sin^2(qh/2)$, $r=1-2p=\cos(qh)$. On input $j$ prepare a pure coherent encoding of independent local spectral variables. The intended body has energy $1-2p\pm h$ with equal weights, the other has 2 with probability $p$ and zero otherwise. Take $h$ small enough that $h\ge2p$ and $h+2p\le1$. The total mean is one, the intended absolute error $h$, and the other mean $2p$.

Use orthogonal input tags and the following fixed decoder. In each tagged sector map each local initial vector to a blank qubit. Choose the phase of the orthogonal vector so the component left by a shift, after division by its ideal scalar, is positive real. This phase can be fixed separately in each local factor. Output the original label and retain the two qubits. The baseline is perfect. On shifting receiver $k$ the two corrected environment vectors are
$$
 r e^{-i\pi p}|00\rangle+\sqrt{1-r^2}|1_k\rangle,\qquad
 r|00\rangle+\sqrt{1-r^2}|1_k\rangle .
$$
Here $|1_k\rangle$ is the same one-flag vector for either label. The Choi failure is one quarter of their squared difference, $r^2\sin^2(\pi p/2)=\Theta(h^4)$. No measurement choice enters the decoder. A controlled bypass testing just the intended local energy as in 46R instead fails with probability $(1-r\cos(\pi p))/2=\Theta(h^2)$. The construction permits a changing total energy and arbitrary degenerate tags. Excluding such spectra or imposing an energy-preserving retrieval on specified output levels would be extra physics.

## 5. Failed variants

Dropping the second shift lets the second input store zero while retaining its coherent label. Without a mean cap add the same positive offset to both input energies of a receiver. Only an unobserved phase changes. With signed local energies, opposite offsets can do this while preserving total one. A known nonnegative energy zero, a complete mean account and both shifts all carry information. The stationary proof does not authorize exponentiating a time average during noncommuting motion.
