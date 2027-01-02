# 87N · Two mirrors and a reversal

[Index](README.md) · [Prior work and test design](twomirrors-protocol.md) · [Program](twomirrors.py) · [Data](twomirrors-data.csv) · [Checks](twomirrors-checks.csv) · [Trials](twomirrors-trials.csv) · [Replay](README.md#replay)

**Two mirrors predict the next reading.** Put the same half-turn on every branch and launch from the center once. Measure the first total detector gain $q$ in units of $N$. If it is one half, the next change will be **minus one half**. Resetting the controls can leave the wave ready to push the other way. Replacing the wave with a new central launch gives plus one half.

![Second reading as a cubic of the first, with 12 integrated readings at a tie](twomirrors.png)

In the prescribed sweep with $p=X=.70$ and $T=4$ the first total was .50538246. The next was −.51602899. We can predict the reversal without knowing the detunings, the sweep shape, the hidden shares or even how many branches there are. A pair of mirrors here means reflections of **amplitudes**. There is no proposed shortcut in physical space.

## Proof and conventional derivation

Keep the [87M](sweepagain.md) sign convention, with no disturbances between cycles. Require a single central mode $a$, a fixed unitary $U$ and reset $U^\dagger$. Set $D=2aa^\dagger-I$, so every branch has phase $\pi$. Denote the entry by $v_j$ with $v_0=a$. Define $b=U^\dagger a$ up to phase chosen so $\langle a,b\rangle=\cos\theta\ge0$. Thus $q=1-|U_{00}|^2=\sin^2\theta$.

The cycle $F=U^\dagger D U D$ is reflection about $a$ followed by reflection about $b$. In the orthonormal frame $a,(b-a\cos\theta)/\sin\theta$, the first flips the second coordinate and the other reflects across the line at angle $\theta$. Starting real, the two coordinates stay real. Entry is at angle $2j\theta$. At the turn $A v_j=U F v_j$ with $A=DUD$, so the central power is $|\langle b,v_{j+1}\rangle|^2=\cos^2((2j+1)\theta)$. The same expression follows directly from [standard amplitude amplification, Eq. (8)](twomirrors-protocol.md). The **meter** reads the loss of central power on the forward leg,

$$
 Y_j=\cos^2(2j\theta)-\cos^2((2j+1)\theta)
     =\sin\theta\,\sin((4j+1)\theta).
$$

At $q=0$ the plane collapses and the record vanishes. At $q=1$ the two lines are perpendicular and every gain is one. Otherwise the second total is

$$
 Y_1=f(q)=5q-20q^2+16q^3 .
$$

It is negative exactly between $(5-\sqrt5)/8$ and $(5+\sqrt5)/8$. No spectral gap or slow sweep was used. The two mirrors explain the conventional formula with a single measured angle. They leave the first transfer and scale $N$ as inputs.

## Test and error budget

Observe both detector changes with signed meters and check their sum against the source. Check the first turn and subsequent entry with noninvasive amplitude taps. Independently calibrate $N$, phase alignment, meter baseline, loss and reset fidelity. Budget .001 per **total** including all discrepancies except phase and .001 rad per offset. Reject the specified retained-wave model in one complete pair if

$$
 |\widehat Y_1-f(\operatorname{clip}_{[0,1]}(\widehat q))|>.020.
$$

Indeed $\sup_{[0,1]}|f'|=13$. The first total is invariant under phase errors. For offset error $\eta$, the diagonal changes by at most $\eta$ in operator norm and the forward unitary by at most $2\eta$. With the reset unchanged, second entry and turn vectors shift by at most $2\eta,4\eta$ respectively. A projector probability changes by at most the vector distance for unit inputs (bound by their pure-state trace distance). This costs $6\eta$, giving $.014+.006$. These are hard bounds. For statistical calibration require joint 95% coverage across all planned readings and commands, for example by Bonferroni. Keep incomplete runs as inconclusive. The nominal gap to recentering here is 1.02141. No independent sampling of the hidden shares is necessary.

## Checks and limits

The integrated canonical meters agree over 12 cycles to better than $1.1\times10^{-10}$ on all specified half-turn settings. Independent matrix tests in four dimensions of the parameter study (2, 3, 4 and 9 modes, 197 complex QR draws and three fixed checks each) have maximum error below $2.6\times10^{-13}$. Random bounded phase perturbations moved the second prediction by at most $1.02\times10^{-6}$ in that sample. The analytic bound governs rejection. These are deterministic identities checked numerically, with no estimated incidence in nature.

At offsets $(0,\pi)$ the same first reading led to **+.21983** on the second cycle. At $(0,0)$ the original deposit repeated. A literal inverse gives two zeros and passes the cubic by accident. A turn monitor distinguishes it. Threshold counters cannot perform this test. Conventional waves and undisturbed quantum expectation values obey it equally.

Run **python3 -B LocalExchange/twomirrors.py** with [the shared solver](sweepagain.py), seed 8714. Next, isolate the extra information needed for each individual meter.
