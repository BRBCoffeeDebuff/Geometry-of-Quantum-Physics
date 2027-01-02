# The extra invariant on a real plane of coherent displacements

[Reader](areacost.md) · [Checks](areacost-check.md) · [Literature and protocol](areacost-protocol.md)

Use two equal-frequency paths. Express time within one period by $t\in[0,2\pi]$. For complex displacement $a$ take the real boundary primitive componentwise as
$$f_a(t)=\sqrt{\hbar/\pi}\Re(\bar a e^{it}).$$
With the [36H normalization](clock-proof.md) the harmonic extension to a disk is linear in Cartesian coordinates. Integrating its squared gradient and summing over paths gives
$$\mathcal A(f_a-f_b)=\hbar\|a-b\|^2,\qquad
\sum_r\int f_{a,r}\,df_{b,r}=\hbar\Im(a^\dagger b).$$
The latter follows by integrating the sine and cosine products and is invariant under any common orientation-preserving reparametrization. Both quantities have action units. We **import** the coherent-state calibration including $\hbar$. Here $n$ is the mean signal photon number at the receiver, of energy $n\hbar\omega$ above vacuum.

Put $A=\sqrt{(n+m)/2}, B=\sqrt{(n-m)/2}$ with $|m|\le n$. Set $u=(A,B), v=(iA,-iB)$. For all real $x,y$,
$$\|xu+yv\|^2=n(x^2+y^2),\quad u^\dagger v=im.$$
Thus every distance on this plane is fixed as $m$ varies. Every ordered equal-length real-orthogonal pair with this same $m$ has the same complex Gram matrix, hence an isometry of its complex span to this representative, extendible to a unitary in equal dimensions. Changing $m$ generally changes that matrix. This concerns distances **restricted to the signal plane**. Probing also a known quarter-turn of one input can recover the missing area by polarization. The source knows the four labels and prepares the signals directly. We use no device for conjugating arbitrary unknown light.

## Four signals

Use uniform coherent states displaced by $u,v,-u,-v$. The squared overlap of any two is $\exp(-\mathcal A/\hbar)$ by the coherent-state inner product. Successive complex overlaps are $e^{-n+im}$, opposite ones $e^{-2n}$. The product around the triangle $0,1,2,0$ is $e^{-4n+2im}$, unchanged by independent rephasings of the three state vectors. The triangle alone sees a phase modulo $2\pi$.

The phase step acts by $i^{N_+-N_-}$ on the two number modes. The independent Poisson means are $A^2,B^2$. For $p_k=\Pr(N_+-N_-\equiv k\bmod 4)$ the characteristic function at $i$ gives
$$p_0-p_2=e^{-n}\cos m,\qquad p_1-p_3=e^{-n}\sin m.$$
At $-1$ it gives $E-O=e^{-2n}$ for even and odd mass, with $E+O=1$. The [exact optimization in 50S](pulsebits-proof.md) now applies. For $n>0$ the late score equals the early binary optimum exactly when
$$\frac{\cos^2 m}{\cosh^2 n}+\frac{\sin^2 m}{\sinh^2 n}\le1
\quad\Longleftrightarrow\quad |\sin m|\le\sinh^2 n.$$
Multiplying by $\cosh^2 n\,\sinh^2 n$ leaves $\sin^2 m\le\sinh^4 n$. At $m=0$ there is never a loss. At $|m|=n$ recover 50S, at vacuum both scores are $1/2$. Reversing handedness swaps the two odd masses, leaving the optimum unchanged.

## Achievable comparison

For $m=0$ a sum and difference mixer with a fixed phase shift on the difference maps the signals to $\pm\sqrt n$ in either path and vacuum in the other. Both sign records are frozen before disclosure. Independent optimal binary receivers attain the early ceiling. Homodyne with variance $1/4$ on each real amplitude gives $(1+\operatorname{erf}\sqrt{2n})/2$. Adding a positive real displacement $d$ to each mode and guessing positive on a click gives
$$P_d=\tfrac12+\tfrac12\left(e^{-(d-\sqrt n)^2}-e^{-(d+\sqrt n)^2}\right).$$
Both formulas average every trial. Auxiliary oscillator energy is outside $n$. A classical noiseless field meter reads all four distinct signals perfectly for any $n>0$. A classical field with the same Poisson photodetection and displacement model reproduces $P_d$. The optimal receiver bound uses quantum measurement theory.
