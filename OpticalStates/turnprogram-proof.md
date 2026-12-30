# Reading the orientation of two questions without assuming a separate program register

[Reader](turnprogram.md) · [Checks](turnprogram-check.md) · [Literature and protocol](turnprogram-protocol.md)

Use a qubit with $R(t)=Z\cos t+X\sin t$, where $X,Z$ are the real Pauli matrices. For a binary earlier turn $h$, suppose an arbitrary channel $\mathcal E_h$ acts on that qubit. Its output includes everything at the receiver correlated with the preparation. The encoder gets no input recipe. A later independent choice $(b,j)$ accesses one signed observable $O_{bj}$, a Hermitian contraction independent of $h$. The output may have arbitrary finite dimension. No decomposition into wave and flag is assumed. Use trusted states $\rho_t=(I+R(t))/2$ at $t=0,\pi/2,\pi,3\pi/2$. The two histories have the same input ensemble after compensating the known turn.

Define $S_{hbj}=X^{hb}R(-\pi/12+j\pi/2)X^{hb}$, where $b,j$ are binary. The ideal mean is $c_{hbjt}=\operatorname{tr}(\rho_t S_{hbj})$. These are [54B's controls](tworeadings.md) with first edit $h$, initial tick $t/\delta-h$, second edit $b$ and final tick $-3j-b$, all modulo twelve with other settings zero. The extra physical premise is that these four inputs enter a common channel for each history, not four separately selected encodings.

Let $Y\in[-1,1]$ be the signed report. With all choices uniform and independent set

$$
g=2E[c_{hbjt}Y],\qquad \sigma_h=\mathcal E_h(I/2),\qquad
D=\tfrac12\|\sigma_0-\sigma_1\|_1 .
$$

**Claim.** $g\le1$ and $D\ge1-16(1-g)$. At $g=1$ the two output supports are orthogonal and each encoding can be reversed perfectly on arbitrary qubit states, even when entangled with a reference. The approximate bound addresses the history alone.

## Four operators

The four trusted directions have zero mean and planar second moment $I/2$. At fixed $h,b,j$ the score is therefore $g_{hbj}=\operatorname{tr}(S_{hbj}\mathcal E_h^*(O_{bj}))/2\le1$. Dilate each contraction on the same doubled receiver space to the reflection

$$
U_{bj}=\begin{pmatrix}O_{bj}&\sqrt{I-O_{bj}^2}\\\sqrt{I-O_{bj}^2}&-O_{bj}\end{pmatrix}.
$$

Place the receiver in the first block. Let $V_h$ be a Stinespring isometry of the channel including that placement. Tensor all receiver operators with the identity on the private environment when acting on the isometry. Write $\|L\|_*^2=\operatorname{tr}(L^\dagger L)/2$ for a map from the input qubit. Expanding the square gives

$$
\|U_{bj} V_h-V_h S_{hbj}\|_*^2=2(1-g_{hbj}).
$$

The target pair at $b=0$ consists of orthogonal Pauli directions. Their product is a signed $ZX$. The reversed pair at $b=1$ gives its inverse, conjugated by $X^h$. Conjugation changes the sign of $ZX$. Thus in order $(00,01,11,10)$ the target product equals $(-1)^h I$. With $W=U_{00}U_{01}U_{11}U_{10}$, telescope across the four factors. Left and right multiplication by unitaries preserves the norm, so Cauchy gives

$$
\|WV_h-(-1)^h V_h\|_*^2\le 8\sum_{b,j}(1-g_{hbj}).
$$

Expand the left side. Writing $M$ for the compression of $(W+W^\dagger)/2$ to the original receiver gives

$$
(-1)^h\operatorname{tr}(M\sigma_h)\ge1-4\sum_{b,j}(1-g_{hbj}).
$$

Since $\|M\|\le1$, subtract the two expectations and divide by two. This proves the bound. The product is an existence proof for a quantum measurement. It is not a prescription to multiply four incompatible single-shot responses or to measure all four sequentially.

## Exact recovery

At equality all four intertwining errors vanish. The two mixtures can be distinguished perfectly, so their supports are orthogonal. Every output for fixed $h$ lives in the corresponding support since $0\le\rho\le2(I/2)$. A support measurement reads $h$ without disturbing those outputs.

Fix $h$ and write the enlarged encoder in Kraus operators $K_i$. For the two $b=0$ questions the exact relations give $U_{0j}K_i=K_i S_{h0j}$. Taking adjoints shows each $K_i^\dagger K_k$ commutes with both nonparallel input Pauli directions. It is therefore a scalar multiple of $I$. Diagonalize the positive scalar coefficient matrix by mixing Kraus operators. Each nonzero new Kraus operator is a positive weight square root times an isometry and their ranges are mutually orthogonal. Measure the ranges and apply the corresponding inverse isometry. The resulting channel is exactly the identity, including on half of an entangled input. In particular the boundary must contain at least four orthogonal dimensions, achieved by [the explicit flag construction](paritymark-proof.md).

## Smallest exact comparison among these readers

In the noiseless trusted model keep just $(b,j)=(0,0)$ and $(1,1)$ and the four input directions for both histories. These **16 means** already suffice. The first input observable is at $-15^\circ$. The second is at $75^\circ$ for $h=0$ and $105^\circ$ for $h=1$. The same score argument gives exact intertwining for the two retained readers. The Hermitian receiver operator

$$
L=(U_{00}U_{11}+U_{11}U_{00})/2
$$

therefore acts as a scalar on each enlarged output support. The identity $\{R(a),R(b)\}/2=\cos(a-b)I$ gives eigenvalue 0 for history zero and $-1/2$ for history one. Distinct eigenspaces are orthogonal. In either history the two directions are nonparallel, so the scalar-commutant recovery proof still applies. Each reader alone can be simulated by measuring its requested input observable at the encoder and passing only the resulting sign. The average of that sign on the mixed input is zero for either history. Thus two reader choices are necessary within this class of binary questions. This reduction concerns exact identities. The quantitative four-reader test remains the prespecified noisy comparison.

## Removing assumptions

If $b=1$ is never requested, send the unchanged qubit for either $h$. If $b=0$ is never requested, send $X^h\rho X^h$. In both cases a maximally mixed input conceals the mark perfectly. If the **preparation label** is revealed, send one of two common letters for the two $X$ eigenstates, since conjugation by $X$ leaves them unchanged. For the two $Z$ eigenstates send their sign and $h$, four private letters. The reader can produce every target mean. Half of the maximally mixed test ensemble uses common letters, so $D=1/2$ for the two received distributions. This is impossible for a fixed channel on the trusted qubit because the two orthogonal bases are not a jointly readable label.

The proof uses standard quantum channels and recovery. A fixed record is required in a simulation of a specified transformation task. This does not require a permanent physical memory after the questions have been answered.
