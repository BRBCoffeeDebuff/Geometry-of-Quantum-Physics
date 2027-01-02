# 62Z · Keeping the input choice private delays complete imitation

[Index](README.md) · [Prior work and test design](private-protocol.md) · [Program](private.py) · [Data](private-data.csv) · [Speed tests](private-tests.csv) · [Refinement](private-steps.csv) · [Time curves](private-series.csv) · [Replay](README.md#replay)

Instead of sending the same bit each time, choose at random among four directions around its equator. Set the final analyzer relative to the direction you sent. Each device must act on whatever arrives, with no independent warning of the choice.

In the original units, two candidate frequencies 0.25 and 1.25 can imitate one another perfectly at a wait of 0.5 if a single input is announced. With the private choices they give opposite signed signals of magnitude at least **0.0666**. Their first possible complete agreement moves from $2\pi/17$ to $4\pi/17$. At that later time we can make the **entire bit channels equal**, so even an entangled reference at the final read cannot distinguish this pair.

![Known input and private input guarantees have different first zeros. A pair of allowed channel responses meet after twice the time](private.png)

## What changes

Keep [62W](disk.md) with interaction bound $g$. Under each hypothesis, the initial environment is independent of the input and the same dynamical map acts on every state at the chosen time. The two hypotheses may have different environments or drives. They receive the prepared bit and no classical copy of the choice. This does not require hiding the input from the laws of physics. It excludes a preparation-dependent adjustment of the apparatus. There is one intervention at preparation and one final local read, with no intermediate pulses.

Prepare $(|0\rangle+f|1\rangle)/\sqrt2$ for uniform $f\in\{1,i,-1,-i\}$. Use $w=\langle X\rangle+i\langle Y\rangle$ as a convenient notation for two possible projections. The useful complex response is
$$
c_{\rm lab}=\mathbb E_f[\overline f\,w_{\rm out}(f)].
$$
To read one component of it, rotate the measurement axis with the input. Only **one signed outcome per trial** is needed. Multiplying by a known reference phase is also just a change of analyzer. These are standard [phase averaging and channel measurements](private-protocol.md). The unknown device need not itself respect rotations.

## A square root obeys the same disk geometry

Follow the bare frequency and the hidden-only Hamiltonian in a rotating frame. Purify the initial environment with an idle reference. Write the two evolved columns as
$$
|0\rangle A+|1\rangle B_0,\qquad |0\rangle C+|1\rangle D .
$$
The letters denote vectors in the same hidden space. Expanding the output for input $f$ and averaging eliminates the constant and conjugate harmonics, leaving $c=\langle A,D\rangle=e^{i\omega T}c_{\rm lab}$ at time $T$. At the start $c=1$. With $h=\|A\|,\,k=\|D\|$, the generator is off-diagonal in the bit basis with block norm at most $g$. Thus
$$
|\dot c|\le g\big(k\sqrt{1-h^2}+h\sqrt{1-k^2}\big).
$$
Put $h=\cos\alpha,k=\cos\beta$ with both angles between zero and $\pi/2$. Since
$$
|c|\le hk\le\cos^2((\alpha+\beta)/2),
$$
when $|c|\ge1/2$ the sum of angles is at most $\pi/2$. The sine of that sum is then bounded by $2\sqrt{|c|(1-|c|)}$. For the continuous root $u=\sqrt c$ starting at 1 we obtain
$$
\boxed{|\dot u|\le g\sqrt{1-|u|^2}.}
$$
This is the [62W disk](disk.md) at **half speed**. The radial bound $|u|\ge\cos(gt)$ follows by integrating the inverse cosine as in 62W. A first-hit argument keeps $|c|\ge1/2$ throughout $gT\le\pi/4$. We make no extrapolation of that differential inequality beyond the proved range.

## A sharp test for existence of identical channels

Write $a=|\operatorname{Arg} e^{i\Delta T}|/2$ for half the shorter angular separation of the nominal answers. Up to $gT=\pi/4$, [62X](meridian.md) gives a maximum angular displacement of the coherence of
$$
\Psi=2\Phi(gT)=\pi-\sqrt{\pi^2-4g^2T^2}.
$$
If $a>\Psi$, the signed analyzer perpendicular to the shorter-arc midpoint gives opposite means of magnitude at least
$$
M=\cos^2(gT)\sin(a-\Psi)>0.
$$
Indeed the radius is at least $\cos^2(gT)$ and the angle stays on the correct side. The same lower bound holds at either edge of the allowed angular range since $a\le\pi/2$. Thus identical channels are impossible. $M$ is a conservative numerical guarantee and has not been shown optimal.

Conversely for $a\le\Psi$ we can match whole channels. Take $\gamma=a/2$, $L=\sqrt{\gamma(\pi-\gamma)}\le gT$, $v=L/T$ and $p=\pm(\pi/2-\gamma)/L$. For zero angle use zero drive. Otherwise use a bare bit and a scalar transverse laboratory field
$$
u_x+i u_y=v f_0\,e^{-i(\omega+2pv)t}
$$
with $f_0$ chosen uniformly from the same four phases **independently of the input**. This mixture is an allowed hidden interaction, by making the field conditional on a fixed classical register in the environment. The entire operator remains bounded by $v$ in its transverse part.

For $f_0=1$, in the bare rotating frame set $s=vt$, $m=\sqrt{1+p^2}$. The column starting in level one has components
$$
-i e^{ips}\sin(ms)/m,\qquad
u(s)=e^{-ips}\big(\cos(ms)+i(p/m)\sin(ms)\big).
$$
Substitution verifies the two equations and initial conditions. The propagator has determinant one in this frame, so the other diagonal entry is $\overline u$. Varying $f_0$ conjugates the matrix by a diagonal phase. The phase average removes linear and second harmonics. For **any** input with transverse component $w$ and vertical component $z$, the channel is
$$
w\mapsto e^{-i\omega T}u(L)^2 w,\qquad z\mapsto(2|u(L)|^2-1)z .
$$
The two signs of $p$ give identical modulus and opposite arguments $\pm\gamma$ for $u(L)$. Choose signs toward the common midpoint, taking account of wrapping. The two displayed maps then agree on every input. Their linear extensions therefore agree on joint states with a reference. We have established the exact overlap criterion
$$
gT\ge\sqrt{(a/2)(\pi-a/2)}\quad\text{within }gT\le\pi/4 .
$$
In the example $g=\Delta=1$ the first positive equality is $4\pi/17=0.739198\ldots$, within the proved window. The factor of two compared with [62Y](frame.md) is established for this case. The formula for $a$ must be used for other gaps and times. The upper witness does not depend on the lower-bound proof continuing to hold at later times.

## Experimental comparison

At $T=0.5$ randomly prepare each of the four directions with equal probability and independently choose a fresh device initialization. Analyze the $Y$ direction after removing the initial phase and the nominal midpoint rotation $-0.75T$. Score the signed result and vote for the lower frequency on positive majority. The bound $M=0.066608$ gives **2,355** independent trials for the first odd majority with worst binomial error below 0.001 per hypothesis, using correct-vote probability at least $(1+M-0.003)/2$. A one-sided Hoeffding guarantee takes 3,415. Use one primary time and no selection by observed results. The 0.003 signed bias budget must cover state and analyzer error, timing, losses and residual fields. Calibrate the interaction norm independently. If the apparatus receives a separate input tag or the preparation creates different initial bath states, this bound need not apply. A longitudinal coupling also voids it.

Run **python3 -B private.py** here. [Numerical checks](private-tests.csv) at seed 621238 propagate two basis columns through 32 noncommuting hidden systems, verify the derivative inequality and recover the same coherence by averaging over prepared directions. The [coincident pair](private-data.csv) uses actual Schrödinger evolution with four field phases, compares both linear channel matrices and the output on half of a maximally entangled pair. At first contact their trace distance is below $2\times10^{-13}$. The [midpoint integration](private-steps.csv) reaches error below $10^{-8}$. A deliberately disclosed-input control chooses a different drive per preparation and already produces matching outputs at time 0.5. The [time curves](private-series.csv) show analytic guarantees, not independent experimental observations.

This is a conditional statement about what channel responses a boundary observer can distinguish. It assumes the bit, a calibrated clock, a preparation convention, the transverse coupling constraint and ordinary quantum probabilities. It supplies no choice of a unique measurement outcome and no absolute action scale.
