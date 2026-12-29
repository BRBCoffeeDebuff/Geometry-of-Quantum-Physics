# 37C · Transport of unknown inputs from ordinary-wave calibration

[Reader's account](calibrate.md) · [Search and frozen tests](calibrate-protocol.md) · [Numerics and instrument](calibrate-check.md)

## What is assumed

Take a finite set of measured modes. The all-quiet scan $Q_X$ is a continuous probability density in $d\lambda=d^{2m}z/\pi^m$. The blank scan $G=e^{-|z|^2}$ has characteristic function $\widehat G(k)=e^{-|k|^2/4}$ in real coordinates. The ordinary wave at $x$ is the displaced blank $D_x0$. Displacements translate input and output scans. We do **not** require a device to commute with displacing an arbitrary input.

1. For device $F$, calibrate the ordinary waves by
   $$Q_{F(D_x0)}(w)=f(w-Mx),\qquad f=Q_{F(0)} .$$
   This is equality of full observed scans for every ordinary input, not just a fit of mean gains. The first step needs only a real linear $M$.
2. The scans of randomized preparations average. Equal input scans substitute in $F$, including the two displacement lotteries in step 1 below at every center $r$. Assume measurable probabilities, independent controls and access to output displacements conditioned on the chosen classical offset. The apparatus has no advance knowledge of the randomizer. No probability of a quantum state or quantum channel representation is assumed at this stage.
3. On joint systems use the same conditions including displacement of the spectator coordinates, ordinary-wave calibration with $M\oplus I$ and blank response $f\otimes G_{\rm spare}$. Include product independence and the [calibrated optical rules](pairing-proof.md#hypotheses-and-conclusion) for the phase-pairing application. The input domain includes the displaced, randomized and compensated preparations used.

## 1. An exact rule with a random reference

Define a physical procedure $\widetilde F$: draw $u$ independently from **any** probability law with a density with respect to volume in the displacement coordinates. Send $D_uX$ into $F$ and apply $D_{-Mu}$ to the output. Keep every trial. Then for each available $X$,

$$
\boxed{\widehat Q_{\widetilde F(X)}(k)=
\widehat f(k)\frac{\widehat Q_X(M^Tk)}{\widehat G(M^Tk)}}. \tag{1}
$$

Moreover for this fixed $X$ the individual corrected **scans** agree for almost every offset $u$. A single draw does not reveal an entire scan. The exceptional set may depend on $X$. No uniform offset chosen in advance for all unknown inputs is asserted.

**Proof.** For each real $k$ let $H_k(u)=\widehat Q_{F(D_u X)}(k)$. It is bounded by one. Compare two preparations.

* Draw an offset from the density $G$ and add that offset and $r$ to $X$.
* Draw an offset from the density $Q_X$ and add that offset and $r$ to blank.

The two input scans are the same translate of $G*Q_X$. By substitution and the calibrated action on the second recipe,

$$
(G*H_k)(r)=e^{ik^TM r}\widehat f(k)\widehat Q_X(M^Tk).
$$

A bounded solution is $H_k(u)=e^{ik^TM u}\widehat f(k)\widehat Q_X(M^Tk)/\widehat G(M^Tk)$. Boundedness here is for each fixed $k$. If there were two solutions their difference would annihilate all translates of $G$. Those translates span a dense subspace of $L^1$ by [Wiener's approximation theorem](calibrate-protocol.md). Their annihilator in $L^\infty$ vanishes almost everywhere. Take the union of exceptional sets for a countable dense set of $k$. Off this null set continuity of the characteristic functions in $k$ gives equality at all $k$. Characteristic functions determine the distributions and continuity of each scan in **output settings** fixes their point values. Compensating the phase and averaging gives (1).

Consequently $\widetilde F$ carries *every* displaced input through by $M$, treats equal scans equally and acts affinely on the indicated mixtures. These follow by direct substitution in (1). On joints the same calculation gives the product rule on independent inputs with the spectator unchanged. One may use an arbitrarily small ball with a density, but a finite grid need not work. A mathematical probability density $Q_X$ in a substitution argument need not be obtained by sampling a single binary measurement. Access to the equal-ensemble rule for those distributions is a real assumption.

## 2. An inverse verified on ordinary waves is sufficient for the modified devices

Add a second device $R$ with calibrated matrix $M^{-1}$ and blank scan $g$. Require $F R(D_x0)$ to have the scan of $D_x0$ for every ordinary input $x$, in this one order. Include substitution for $R$ as for $F$. Then $F(D_u R(0))$ has the scan of $D_{Mu}0$ for **every** $u$, by the calibration of $R$ and substitution into $F$. Apply (1) to $X=R(0)$. This gives

$$
\widehat f(k)\widehat g(M^Tk)=\widehat G(k)\widehat G(M^Tk).
$$

Hence $f$ and $g$ are Gaussian by normal decomposition. Their offsets cancel and can be calibrated away. Substituting in (1) proves $\widetilde F\widetilde R$ and $\widetilde R\widetilde F$ restore the scan of every available input, including joints under item 3. No inverse on unknown inputs had to be supplied. One direction of return on the entire ordinary-wave orbit is stronger than one return at its origin.

If the centered blank changes, [37B](pairing-proof.md) now gives the symplectic form and common positive transmission for the compensated pair. The proof works with a fresh independent offset at each use. Equality (1) is pointwise in the **input scan** for this physical procedure, so it composes even on states prepared by conditioning. No selection of an unusually favorable launch is involved.

## 3. When can we remove the random reference?

Two distinct answers are useful.

* **Local regularity.** Continuity of $H_k(u)$ at zero for each input $X$ and a countable dense set of $k$ suffices. Approach zero from the full-measure set above. An alternative is convergence of the average over shrinking balls to its value at the center. Mere continuity in the detector setting $w$ is about a different argument and cannot fix an exceptional preparation.
* **A stronger optical domain.** Use the joint premises of [36V](latent-proof.md) for $\widetilde F,\widetilde R$, including arbitrary finite networks, any needed spectator modes, positive transmission, passive access and threshold conditioning. These follow for the drive law from step 2 with [36Z's synthesis](multi-proof.md#4-why-the-scalar-must-be-common). Preparation, locality and observation premises still have to be supplied. Include the raw devices' inputs and outputs as available preparations. The representation of all available scans before loss follows first, using only the compensated drives. With the [conditional dense preparation](prepare-proof.md) resources, impose [36X's countable-mixture rule](mixing-proof.md#statement-and-assumptions) on the raw device itself. Its positive trace-contracting extension is continuous on the finite-mean domain, even before asking for complete positivity. A physical displacement is a strongly continuous unitary displacement in those coordinates with rescaled amplitude. Conjugation is trace-norm continuous by approximation with finite-rank matrices. Finite displacements preserve finite mean occupation. Each output characteristic function is a bounded functional of the state, so $H_k$ is continuous at zero on this domain. The raw device therefore agrees with (1) there. This route uses exact substitution of countably many preparations and may have arbitrarily large preparation costs. The finite-mean version makes no assertion about direct access to infinite-mean inputs.

The second argument is ordered to avoid assuming the conclusion. Dense preparation and the instrument theorem are applied **after** inferring the compensated drives, and only when their stronger hypotheses hold.

## 4. A device that reads an atom

On a restricted one-mode domain take all mixtures of ordinary wave labels and displaced single excitations. With positive finite Borel measures $\mu_0,\mu_1$ of combined mass one the scan is

$$
Q=G*\mu_0+(1+\Delta/4)G*\mu_1,\qquad (1+\Delta/4)G(z)=|z|^2G(z).
$$

A recipe may not be unique, but **every point mass of $\mu_1$ is identifiable from the scan**. Indeed if two recipes agree, their signed differences $\nu_i$ satisfy $\nu_0+\nu_1+\Delta\nu_1/4=0$ as distributions. To cancel $G$ on Fourier transformation it suffices to divide on compactly supported test functions. The result makes $\Delta\nu_1$ a finite measure. For any point $p$, take a smooth compactly supported $\psi$ with $\Delta\psi(0)=1$ and test using $\epsilon^2\psi((x-p)/\epsilon)$. Pairing with $\Delta\nu_1$ tends to zero, while moving the Laplacian onto the test function gives $\nu_1(\{p\})$ in the limit by dominated convergence. Thus this mass difference vanishes.

Define a machine that exchanges the point masses of $\mu_1$ at zero and at the real displacement 2. It leaves the rest untouched. The definition is independent of the recipe, preserves arbitrary classical mixtures of these recipes by integration of measures, and is its own inverse. It leaves every ordinary wave alone. For a single excitation at zero, silence at zero changes from zero to $4e^{-4}$. On that excitation displaced by a generic small $u$, the machine does nothing. The corrected randomized response is identity, but the raw machine differs at fixed labels.

This mathematical device meets the single-system calibration and averaging premises on the stated restricted domain. It is discontinuous, does not change blank and has no supplied extension to the network and source assumptions in step 3. It shows why a null set cannot simply be discarded for the **unmodified** device under calibration and mixture exchange alone. It is not an example of a possible physical optical channel.

## 5. Stability

A bounded signal $\cos(\omega u_1)$ is multiplied by $e^{-\omega^2/4}$ under convolution by the blank density. A uniform inverse bound on arbitrary bounded functions is therefore impossible. This limits the direct deconvolution argument, not the separate [channel tomography bounds](calibrate-protocol.md) on stronger domains. Small nonzero calibration errors need a quantitative hypothesis. The exact statement by itself does not turn a finite set of ordinary probes into a universal certificate.
