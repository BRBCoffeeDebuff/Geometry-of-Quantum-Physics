# 75N · How pure can the middle signal be?

[Index](README.md) · [Prior work and test design](middlepurity-protocol.md) · [Program](middlepurity.py) · [Data](middlepurity-data.csv) · [Mixtures](middlepurity-mixtures.csv) · [Averaged states](middlepurity-twirl.csv) · [Loss](middlepurity-loss.csv) · [Trials](middlepurity-trials.csv) · [Replay](README.md#replay)

Send a signal from one arm to the other. On each launch interrupt it just once, choosing one of three times. At the middle stop the two exits of a mixer may look perfectly balanced. This can happen even when each launch has a definite phase and the phases vary. The readings **on either side** of the middle make the difference. If the signal cannot turn fast enough, it cannot visit all three desired settings as a pure two-component wave.

For example, suppose the three positive fractions are .65, .50 and .65. With the speed and phase settings in [75M](thirdclock.md), these exact probabilities force complete mixing of the visible signal at the middle on almost every launch. With finite data the conclusion weakens considerably. Even ideal probabilities do not tell us whether the collection of all launches is entangled.

![Direct search on the sharp curve and two joint preparations giving the same visible data](middlepurity.png)

## What the readings constrain

Use the same fixed two-component subsystem at every stop. Assume pure global paths or their mixtures, one common preparation and drive law independent of interruption, and the speed limit on every path. Use scaled time $\Omega t$ for a maximum ray speed $\Omega$. The visible endpoints are pure opposite arms $Z,-Z$. The four consecutive intervals last $\pi/4,\gamma/2,\gamma/2,\pi/4$ with $a=\sin\gamma$, $k=\cos\gamma$, $0<\gamma\le\arcsin(1/3)$. Sum over all unobserved partner channels. The signed means $u,v,w$ equal twice the positive probabilities minus one at the respective $X,(X+Y)/\sqrt2,Y$ analyzers.

Let $\rho_B$ be the visible state on **one particular path** at the middle, with Bloch vector $b$. Set

$$
 P=\mathrm{tr}(\rho_B^2),\qquad q=1-|b|^2=2(1-P),\qquad S=u-\sqrt2 k v+w .
$$

Here $q$ measures mixing. The sharp inequality for those means is

$$
 S\le\sqrt2 a\sqrt{1+\mathbb E q}=\sqrt2 a\sqrt{3-2\mathbb E P}.
$$

At $a=.30$, mean conditional purity at least .75 implies $S\le.5196153$. Any score above the pure ceiling .4242641 forces some loss of purity within this model. It would be incorrect to substitute the purity of the average for the unknown conditional purity when interpreting the result. That substitution can conceal the entire effect.

## Proof for a single path

Lift each Bloch vector $r$ to $(r,\sqrt{1-|r|^2})$. The [qubit fidelity formula](mixedturn.md) makes the angle between lifts twice the Bures angle, at most twice the global ray length. Call the three lifted unit vectors $A,B,C$. Then

$$
 A_z\ge0,\quad C_z\le0,\quad A\cdot B,C\cdot B\ge k,\quad B_4^2=q .
$$

The individual contribution is $A_x-k B_x+C_y-k B_y$. As in [75M](thirdclock.md), each difference is at most $a$ since $|A-kB|,|C-kB|\le a$. If $B_x$ or $B_y$ is at least $k$, the corresponding difference is at most $1-k^2=a^2$. Then the sum is at most $\sqrt2 a$ in this range.

Otherwise exchange $A,C$ and $x,y$ and reverse the polar axis if necessary to take $B_z\ge0$. Write $z=B_z^2$, $d=\sqrt{1-z}$, $T=|B_x|$. Since $C_z\le0$, the remaining three coordinates of $C$ have dot product at least $k$ with $(B_x,B_y,B_4)$. Hence $d\ge k$ and $z\le a^2$.

Maximizing $A_x$ on the cap about $B$ gives $A_x-kB_x\le a\sqrt{1-T^2}$. For $C$ maximize its $y$ coordinate in the three-dimensional unit ball subject to the remaining dot product constraint. Dropping any restriction on the fourth coordinate only enlarges the ball. The pole $Y$ fails the constraint since $B_y<k$. Thus the maximum is on the plane of equality, on a disk of center $k(B_x,B_y,B_4)/d^2$ and radius $\sqrt{a^2-z}/d$. Project the $y$ axis onto this disk to obtain

$$
 C_y-k B_y\le\frac{kz}{d^2}B_y+\frac{\sqrt{a^2-z}}{d^2}\sqrt{T^2+q}.
$$

Now $B_y/d\le\sqrt{1-T^2}$. The two positive factors $\sqrt{1-T^2},\sqrt{T^2+q}$ have combined squared norm $1+q$. Their coefficients have squared norm bounded by

$$
 (a+kz/d)^2+\frac{a^2-z}{(1-z)^2}
 \le 2a^2+z(2a+3a^2-1)\le 2a^2 .
$$

Use $k/d\le1$, $z^2\le a^2 z$ and $(a^2-z)/(1-z)^2-a^2=-z(1-2a^2+a^2z)/(1-z)^2$. Cauchy–Schwarz proves the pointwise result. Take the mean and use concavity of the square root. The [larger-angle counterexample](thirdclock.md) already fails at $q=0$.

## Equality and a misleading average

Let $M=(X+Y)/\sqrt2$, $e_4$ the fourth unit vector. For either sign choose

$$
 B=\pm\sqrt{1-q}M+\sqrt q\,e_4,\qquad
 A=kB+a\frac{X-B_x B}{\sqrt{1-B_x^2}},\qquad
 C=kB+a\frac{Y-B_y B}{\sqrt{1-B_y^2}} .
$$

These vectors have zero polar coordinate, unit norm and nonnegative fourth coordinate since $|B_x|,|B_y|\le1/\sqrt2$ and $k\ge a$. Both inner dots equal $k$. Each residual in the score equals $a\sqrt{(1+q)/2}$. Any fixed $q$ realizes equality in the mean too. Randomize the sign equally and the middle visible state after averaging is $I/2$ for **every** $q$, while $u=w=a\sqrt{(1+q)/2}$ and $v=0$.

All four distances are realizable on one pure four-component wave. Use coefficient matrices $W$ with $WW^\dagger=\rho$. Starting with a purification of the first pole, take a singular value decomposition $W^\dagger\sqrt{\rho_{\rm next}}=L\Sigma R^\dagger$. Choose $W_{\rm next}=\sqrt{\rho_{\rm next}}R L^\dagger$. Its overlap with the preceding wave is $\mathrm{tr}\,\Sigma$, the root fidelity. Repeat along the open chain and use the [plane rotation generator](thirdclock.md) on each leg. This needs no choice of a closing phase.

For pure joint quantum states $q$ equals squared generalized concurrence across the partition by [Rungta and Caves, Eq. (1.3)](middlepurity-protocol.md). To see why the readings cannot certify entanglement of the averaged joint state, independently choose a uniform Pauli operation including identity on the partner for each launch. Rotate the initial partner and conjugate all four generators by this choice. Every visible state and every speed stays the same. Averaging the four joint states gives $\rho_B\otimes I/2$ for each original path, a product even at $q=1$. This counterexample permits preparation and drive fluctuations. A known fixed coherent preparation and known common unitary would be additional information.

Four classical amplitudes with an unresolved mode label give exactly the same visible coherency matrices and intensities. In that account $|b|$ is the degree of polarization for the chosen two components. The bound does not distinguish the two wave theories.

## What survives calibration errors

Take $a=.30$. Allow .001 extra ray radian per interval and .001 lifted angular error at each endpoint on every path. Move an offending $A$ or $C$ onto the equator by at most $\eta=.003$ angular radian. This leaves $B$ and its purity unchanged. Apply the result with $\gamma'=\gamma+.002+\eta$, $a'=\sin\gamma'=.304766$ approximately, $k'=\cos\gamma'$. Changing two readings and restoring the original middle coefficient costs at most $r=2\eta+\sqrt2|k-k'|=.0081382$ approximately.

Use $n=65536$ independent launches per setting, $c=(1,-\sqrt2 k,1)$ and a calibrated absolute probability bias at most .003 per setting. Keep all launches, including losses, using the positive count over the total. Verify the bias after this coding, independently of the three readings. Record stop time, control errors and missing events. The one-sided Hoeffding lower bound with risk .001 is

$$
 D=r+.006\|c\|_1+\sqrt{2\|c\|_2^2\log(1000)/n},\qquad
 \mathbb E q\ge \max\left(0,\frac{\max(0,\hat S-D)^2}{2a'^2}-1\right).
$$

A lower bound above one challenges the assumptions. The registered rejection of $\mathbb E P\ge .75$ requires $\hat S>.58448025475$ approximately. For $\hat S=.6000$ the lower limit on mean $q$ is about .5895, or mean conditional purity at most .7053. In the zero-error, infinite-sample limit this becomes .50.

The program independently searches the middle directions with both polar constraints. All 13 optima matched within $10^{-8}$. Matrix exponentials and the fidelity construction agreed within $10^{-8}$, and 80 random mixtures satisfied the bound. In 20,000 synthetic runs per case with seed 75014, the ideal full signal rejected 19,618 times. Adverse bias lowered this to 5,408. Neither boundary ensemble rejected. Dropping only a tenth of negative outer results and renormalizing caused 19,999 false rejections on the boundary. These checks share one registered test. They are simulations, with no experimental data.

**Decision.** Three signs and independently enforced speed and endpoint limits constrain mixing along a path. They cannot by themselves certify the assumed speed or entanglement after averaging. The saturating example uses four successive drives. Could one unchanging generator accomplish the same task?
