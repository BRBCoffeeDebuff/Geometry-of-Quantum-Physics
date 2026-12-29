# 37D · A positive comparison with an explicit cost in resolution

[Explanation](blur.md) · [Literature and frozen choices](blur-protocol.md) · [Readout and data](blur-check.md)

## Device and data

Use the calibrated scan convention of [37C](calibrate-proof.md). Write $\gamma_H$ for the centered real Gaussian law of covariance $H/2$, allowing singular $H$. Thus $\gamma_I$ is the blank scan times the reference area measure. Let

$$
p(u,w)=Q_{F(D_u X)}(w),\qquad b(y,w)=Q_{F(D_y 0)}(w).
$$

Assume the output of the device averages under an independent random displacement mixture, and equal input scans substitute in those lotteries. Displacements translate input scans. All probabilities are measurable. For $Y$ with probability law $Q_X\,d\lambda$ the exchange in [37C](calibrate-proof.md) gives

$$
A(r,w)=\mathbb E_{e\sim\gamma_I}p(r+e,w)=\mathbb E_Y b(r+Y,w). \tag{1}
$$

This step needs no calibration of the device as Gaussian, reversible or covariant, just knowledge of its response to ordinary waves and the stated substitution. If (1) has a bounded residual, carry it as an error below.

Choose an intended real correction matrix $M$, which may be inexact as a model for $F$. Let $s>1$. For $U\sim\gamma_{sI}$ the **sharp** corrected quiet scan is $P_s(w)=\mathbb E p(U,w+MU)$. The **blurred** comparison additionally randomizes the setting by $Z\sim\gamma_H$ independent of $U$. These are observable readouts for a specific randomized procedure. They need not be the unmodified device's answer at zero input offset.

## 1. An exact recipe using ordinary waves

Put $\kappa=s/(s-1)$ and $H_*=\kappa MM^T$. For $H\succeq H_*$ take independent $Y$ as in (1), $r\sim\gamma_{(s-1)I}$ and $Z'\sim\gamma_{H-H_*}$. Then

$$
\boxed{(\gamma_H*P_s)(w)=\mathbb E b(r+Y,w+\kappa Mr+Z').} \tag{2}
$$

In particular there is **no** signed inverse kernel. To prove this, introduce the independent $e$ of (1) and replace $b$ averaged over $Y$ by $p$ averaged over $e$. The pair $(r+e,\kappa Mr+Z')$ is jointly Gaussian. Twice its covariance is

$$
\begin{pmatrix}sI&sM^T\\sM&sMM^T+H\end{pmatrix},
$$

exactly that of $(U,MU+Z)$. The correlations in the recipe matter. Randomly shuffling the second settings leaves both marginals fixed while changing the joint law.

Suppose the ordinary-wave table is approximated with an absolute error at most $\epsilon$ on the needed settings and (1) has residual at most $\delta$. Equation (2) predicts the blurred probability to within $\epsilon+\delta$. An estimated distribution of $Y$ with total variation error $\tau$ costs another $\tau$. If calibrated only for input waves in a ball of radius $R$, add at most $\Pr(|Y+r|>R)$ for extrapolation using a table clipped to $[0,1]$. An output setting cutoff similarly requires its own tail budget. Unknown command errors in the applied offsets are additional. A bound on variation of the actual joint setting distribution controls their effect for bounded readouts. A shared known change to $M$ changes both the target procedure and its threshold.

## 2. Why the required width has this size

Ask specifically for a universal positive representation of the target joint averaging of an **arbitrary bounded response** $p$, by averaging translates of $A$ in (1). A candidate distribution of the pair (center, output shift) must convolve with an independent blank in the input coordinate to give the target joint distribution. Gaussian Fourier transforms never vanish, so this candidate has the Gaussian transform with width matrix

$$
D=\begin{pmatrix}(s-1)I&sM^T\\sM&sMM^T+H\end{pmatrix}.
$$

It is a probability law exactly when $D$ is positive semidefinite. The Schur complement is $H-\kappa MM^T$. This is the exact threshold for this representation. At $s=1$ a nonzero off-diagonal block precludes positivity. For $s<1$ the first diagonal block already fails. With $M=0$ and $s\ge1$, no extra output width is needed.

An explicit failure below threshold uses a real output frequency $l$ with $l^T(H-H_*)l<0$. Set $k=-\kappa M^T l$ and compare the bounded functions $(1\pm\cos(k^T u+l^T w))/2$. In the input-smoothed observation their maximum difference is $e^{-|k|^2/4}$. In the target comparison at zero it is larger by the factor

$$
\exp[-l^T(H-H_*)l/4].
$$

Scaling both frequencies makes the ratio arbitrarily large. No universal finite Lipschitz constant relative to that observation norm survives for arbitrary bounded functions. These examples are **scalar test functions**. No claim that they are optical scans or that every physical estimator needs this blur follows.

## 3. What can still be said about a sharp probability?

Take a single output mode. Compare devices using the same procedure and input scan. Suppose their ordinary-wave tables differ by at most $\eta$ in **integrated absolute scan error**, uniformly over incident labels. This integral uses $d^2w/\pi$ and equals twice the total variation distance for the associated scan distributions. A single binary probability discrepancy is insufficient. With exact substitution, (2) gives

$$
\|\gamma_{H_*}*(P_s^{(1)}-P_s^{(2)})\|_1\le\eta
$$

by translating each output scan and averaging. Integrated residual errors add to this budget. An incident-label cutoff contributes at most twice the tail. The input dimension may exceed one.

Write $\Delta=P_s^{(1)}-P_s^{(2)}$. By [36M](silent-proof.md) applied to the measured single output, each corrected scan has a positive optical state. The normalized Fourier transform of a quiet scan is its Weyl characteristic function in real coordinates times $e^{-|l|^2/8}$. For example, in the coherent-state basis integrate $\exp(i l^T w)|w\rangle\langle w|$ in $d^2w/\pi$. Evaluating between coherent vectors by Gaussian integration gives $e^{-|l|^2/8}D(i(l_1+i l_2)/2)$, a scalar times a unitary displacement. This identity also holds for mixtures. Hence

$$
|\widehat\Delta(l)|\le\min\{\eta e^{l^T H_* l/4},\,2e^{-|l|^2/8}\}.
$$

For $0<\eta\le2$ put $h(\theta)=e_\theta^TH_* e_\theta$ with $e_\theta=(\cos\theta,\sin\theta)$ and $t_h=\log(2/\eta)/(h+1/2)$. Fourier inversion with $t=|l|^2/4$ gives

$$
\|\Delta\|_\infty\le \min\left\{1,\frac1{2\pi}\int_0^{2\pi}
\left[\eta\,\frac{e^{h t_h}-1}{h}+4e^{-t_h/2}\right]d\theta\right\}. \tag{3}
$$

Indeed the inverse transform has prefactor $1/(4\pi)$ in ordinary $d^2l$. Split the radial integral at the crossing $t_h$, interpreting the quotient as $t_h$ at $h=0$. At zero discrepancy use the limit, zero. Replacing $h$ by its maximum gives a simpler bound of order $\eta^{1/(1+2\|H_*\|)}$ for fixed nonzero width. The angular bound retains the anisotropy. Neither is claimed optimal.

**Scope.** The positive recipe is stable for one deliberately smoothed readout with a known input scan. The unsmoothed bound uses additional one-mode regularity and substantially stronger error information. It can be vacuous at realistic precision. These are deterministic comparisons, not guarantees that a finite calibration campaign measured the specified norm. Neither result bounds the response of a device at a single exceptional unrandomized offset.
