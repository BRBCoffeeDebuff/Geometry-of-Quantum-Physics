# 80J · The least disturbance of a hidden arrow

[Index](README.md) · [Prior work and test design](readturn-protocol.md) · [Program](readturn.py) · [Data](readturn-data.csv) · [Angles](readturn-angles.csv) · [Transport](readturn-grid.csv) · [Third reading](readturn-trials.csv) · [Risk](readturn-risk.csv) · [Replay](README.md#replay)

**In a model where a hidden arrow decides the next answer, the first measurement has to move that arrow by at least 12.30° on average.** The bound is about the assumed arrow. It is not a rotation measured on the qubit. For the first pair of readings a simple rule achieves the bound. It moves the arrow toward the pole picked by the first answer, keeping its longitude.

The rule fails a basic check. Read the same axis twice, turn by 60° and read again. The cheap rule predicts **84.375% agreement** with the first result. Quantum theory gives **75%**. The extra measurement reinforces the hidden arrow too much.

![Passive, minimum-turn and independent redraw models compared with the qubit projection law. Angular distance for the minimum-turn rule as a function of starting height.](readturn.png)

## A directly measured score

Take a **single** maximally mixed qubit. Make two projective measurements on independent uniformly chosen sphere axes $a,b$. Choose $b$ only after the first intervention is complete. Between them use the identity evolution, or compensate a known rotation in the axis definition. Record $Y,Z\in\{-1,+1\}$. Each first outcome selects a pole $s=Ya$. Score

$$
 D=\Pr\{Z\ne\operatorname{sgn}(s\cdot b)\}.
$$

The quantum calculation is short. After the first reading the state is the projector $(I+s\cdot\boldsymbol\sigma)/2$. The second answer has mean $s\cdot b$. Thus $D=E[(1-|s\cdot b|)/2]=1/4$. This score is independent of the initial quantum preparation under the same rank-one projection rule.

Now assume the device had a unit arrow $x$ before $a$ was chosen, and has a possibly changed arrow $x'$ before $b$ is chosen. Require only that the second answer be $\operatorname{sgn}(b\cdot x')$. The first answer and change can use additional variables, but neither can know $b$. For fixed $x',s$ a uniform $b$ gives differing signs on two spherical lunes whose total area fraction is $d(x',s)/\pi$, where $d$ is the unit sphere angle. Thus $\pi D=E\,d(x',s)$.

The initial angle to the chosen pole is at least the angle to the nearer of the two poles. Its mean is therefore at least $\int_0^1\arccos u\,du=1$, since $|a\cdot x|$ is uniform for **any** initial arrow distribution independent of $a$. The triangle inequality gives

$$
 \boxed{E\,d(x,x')\ \ge\ 1-\pi D.}
$$

With the ideal qubit table this is $1-\pi/4=.214602$ radians, about 12.30°. A passive nearest-hemisphere rule gives $D=1/\pi=.31831$. The motion lower bound requires neither hidden tomography nor an initial uniform ensemble. The measurement statistics alone do not establish that an arrow exists.

## Meeting the bound once

To achieve equality for the pair, take a uniform initial arrow and return $Y=\operatorname{sgn}(a\cdot x)$. In coordinates about the chosen pole $s$, the initial height $u=s\cdot x$ is uniform on $[0,1]$, independently of longitude given $a,Y$. Keep longitude and send

$$
 u\longmapsto u'=\sqrt{u}.
$$

Then $u'$ has density $2u'$ on $[0,1]$. This is the [known Kochen–Specker cosine law](../Receivers/hemisphere-proof.md). Its sign response gives the entire conditional second table. In normalized area $d\sigma$ the density is $4(s\cdot x')_+$. Only its odd part contributes to the sign mean. Integrating $x'\operatorname{sgn}(b\cdot x')$ gives $b/2$, proving the result. The displacement lies on the shortest meridian toward $s$, so the triangle bound is saturated. The first probability is fair as required.

The same coupling minimizes the **largest** angle for that table. By [32F](../Receivers/hemisphere-proof.md), the conditional sign table for every $b$ forces the cosine law. Briefly the hemisphere transform determines the odd part. Positivity then forces an even part dominating its absolute value, already of total mass one. The law of the final polar angle is thus fixed. Every displacement is at least the difference of polar angles. For a uniform initial arrow with sign readout, matching equal quantiles minimizes every convex power of the angular distance and also its essential supremum. For the last claim, if two scalar coordinates differ by at most $h$, their CDFs bound one another at shifts $\pm h$, so their quantiles differ by at most $h$. The proposed coupling attains that quantile comparison with no longitude penalty. The largest required angle is

$$
 \max_{0\le u\le1}\{\arccos u-\arccos\sqrt u\}
 =\arccos(1/3)-\arccos(1/\sqrt3)
 =.275643\ {\rm rad},
$$

about 15.79°, by differentiation. The mean cost alone need not identify a unique coupling.

The update changes the unconditional area density from uniform to $2|a\cdot x'|$ at fixed first setting, even when the first sign is forgotten. This is incompatible with a closed area-preserving motion on the one sphere. The update has unbounded derivative at zero height. No physical agent for that density change has been derived.

## Why the cheap rule fails on a third reading

At repeated setting $a$ the sign is unchanged. Applying the same rule again sends the original height to $u^{1/4}$, yielding density $4v^3$ at final height $v$. The sphere density is $8(s\cdot x')_+^3$ and its odd part is $4(s\cdot x')^3$. For $c=a\cdot b$ the mean product of the first and third signs is $(3c-c^3)/2$. Expand the cube about the last axis using $E|x_z|^3=1/4$ and $E|x_z|x_x^2=1/8$ for a uniform sphere. Agreement is then $1/2+3c/4-c^3/4$. At $c=.5$ this is $27/32$, versus $3/4$ for the projector, which is unchanged by the repeated reading. We therefore abandon unrestricted reuse of this particular minimum-motion rule.

The known [independent redraw after each rank-one reading](readturn-protocol.md) works but spends more motion in the chosen metric. Conversely if the first axis is fixed in advance, an equal mixture of its two cosine laws gives the exact pair table with **no** motion at all. Randomizing the first axis independently is essential to the distribution-free lower bound.

## Checks and possible rejection

Run `python3 -B LocalExchange/readturn.py` in the [replay environment](README.md#replay), seed 80010. Using 260,000 pairs per method, $D$ was .317585 passive, .249900 for the square root, .249412 for independent redraw and .250027 from direct complex spinor overlaps. Mean movement in the square-root simulation was .214529 radian. A dense assignment for squared distance on 512 scrambled angular quantiles gave the same matching, with mean .214609 and peak .275643. The small numerical self-angle from inverse cosine was eliminated using the cross-product and dot-product angle formula. The repeated test gave .843754 versus .749850 under redraw. The fixed-axis passive control achieved .251819 for $D$.

For an engineered sequential test use independently randomized qubit axes with a nondestructive first projective instrument or a calibrated outcome-dependent repreparation, and preassigned gates and signs. Repreparation is itself an intervention. It must not be interpreted as a passive probe of the same physical arrow. Keep all launches. Count unresolved records as disagreements and include preparation, timing, setting error, losses and detector bias within a total .01 allowance. At 6,000 independent pairs reject the passive independent-axis model at 1,703 or fewer disagreements. The worst binomial false rejection probability is below .000019 and the missed rejection probability at $D=.26$ below .000015. Calibration is assumed. For a quantitative movement certificate use an upper confidence bound on $D$ including systematic uncertainty in $1-\pi D$. A raw point estimate is not a certified limit.

**Decision.** Minimum angular disturbance explains one calibrated pair conditionally. It fails to supply a general measurement mechanism. The next question is whether the larger redraw cost is optional when one and the same arrow update must work for every incoming pure state.
