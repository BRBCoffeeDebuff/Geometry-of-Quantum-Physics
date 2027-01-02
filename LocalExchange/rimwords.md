# 81E · Two balanced directions rule out a four-setting test

[Index](README.md) · [Prior work and test design](rimwords-protocol.md) · [Program](rimwords.py) · [Data](rimwords-data.csv) · [Certificate](rimwords-proof.csv) · [Failed table](rimwords-bad.csv) · [LP](rimwords-relaxation.csv) · [Trials](rimwords-trials.csv) · [Grid](rimwords-grid.csv) · [Replay](README.md#replay)

**A four-setting test cannot work if two settings split the energy equally.** This rules out every choice of the other two cuts, even if they have different biases or their rare answers overlap. Some fixed wiring always needs at most $1-1/1024$ spare pulses on average. This is an upper bound on the cheapest wiring. We do not assert it is sharp.

There are two ways the builder can save on the stores. If the balanced questions point in nearly the same direction, their answers usually agree. If they are far apart, at least one is correlated with a tilted question. The builder can use that correlation when choosing which sign feeds which pad. The proof quantifies the tradeoff.

![A tilted cut and two balanced directions. A grid of the proof margin illustrates where the exclusion is tightest.](rimwords.png)

## A shortcut that failed

The positive rare bits at the perimeter change one at a time, in cyclic order, with complementary answers on opposite rays. Moving inward can only remove these rare bits. Can we use just those two restrictions? No. The [integer table](rimwords-bad.csv) has 10,000 counts, paired opposite rim sectors, and only removes bits. The rim sequence can follow $1,3,11,10,14,12,4,5$ cyclically. Check the individual masses and complements in the table. The rare probabilities are $.30,.35,.35,.4501$. The cheapest wiring needs 1.02658354. Yet **no** sample in this construction loses all its positive bits. A real disk leaves a neighborhood of its center with none. The angular distribution of the removals matters.

## Setup and two wiring choices

Use [81B's menu and supply rules](allpreloads.md). Let $I,J$ be the indicators of the two tilted rare answers. Write their probabilities as $p\le q\le1/2$ and $t=P(IJ=1)$. The last two axes are balanced. Orient their signs $Y,Z$ so the separation is $\pi g$ with $0\le g\le1/2$. Each sign is fair and $P(Y\ne Z)=g$. The following products are about a single hypothetical point, not simultaneous measurements on a qubit.

Send the $I$ rare sign to A. In design 0 send the $J$ rare sign to A too. In design 1 send it to B. For the two balanced axes choose fixed wiring multipliers $u,v=\pm1$ so pad A is selected on positive $uY,vZ$. If the two balanced pad labels differ, the two pads already need at least .5 each. Let $M_s$ denote the total capacity in that case, for design $s$ and the given $I,J$. If both balanced labels name A or both name B, call the corresponding reductions $a_s,b_s'$ relative to $M_s$. Put $L_s=a_s-b_s'$ and $W_s=a_s+b_s'$.

Writing $d_p=.5-p,\ d_q=.5-q$, direct maxima give

| $IJ$ | $L_0$ | $W_0$ | $L_1$ | $W_1$ |
|---|---:|---:|---:|---:|
| 00 | $-q$ | $1-q$ | $q-p$ | $1-p-q$ |
| 01 | $d_p$ | $d_p$ | $-.5$ | $.5$ |
| 10 | $d_q$ | $d_q$ | $.5$ | $.5$ |
| 11 | $.5$ | $.5$ | 0 | 0 |

Here $M_1=1+d_p I+d_q J$ and $M_0=M_1-d_q IJ$. For example in row 00 of design 0, both common answers require B. If the balanced labels both request A, B needs $q$ instead of .5. If they both request B, A needs zero. This gives $L_0=-q$.

The mean cost of each wiring is exactly

$$
 C_s(u,v)=1+\tfrac14\left[B_s-u E(YL_s)-v E(ZL_s)-uv E(YZW_s)\right],
 \qquad B_s=4(E M_s-1)-E W_s .
$$

This identity is just the expansion of the two indicators for agreement at A or at B.

## Why no placement of the balanced directions helps

Suppose all eight costs exceed $1-e$ with $e=1/1024$. Averaging in $v$ and varying $u$ gives $|E(YL_s)|<B_s+4e$. The same holds for $Z$. Averaging with $uv=1$ gives $E(YZW_1)<B_1+4e$.

Let $D=\max(1,2(1-p-q))$. Since $0\le W_1\le D/2$, the last inequality requires

$$
 Dg>K-4e,\quad K=E W_1-B_1
 =2-5(p+q)+6p^2+4pq+6q^2-2(p+q)t .
$$

On the other hand, adding the two $L$ columns yields $-p+(1+p-q)I-(.5-q)IJ$. Hence for each $F=Y,Z$,

$$
 (1+p-q)|E(FI)|< B+8e,\qquad
 B=B_0+B_1+(.5-q)t
 =-9p^2-pq-10q^2+6p+7q-2+(4q-2)t .
$$

**The geometric step.** At least one of the two balanced directions, up to reversing its sign, is within angle $\pi(1-g)/2$ of the azimuth of the first rare cut. This follows by inspecting the larger of the two gaps on a circle of circumference $\pi$. Conditional on $I=1$, azimuth relative to that cut has a symmetric density decreasing away from zero on $[-\pi/2,\pi/2]$. In fact integrate the radial condition from [81C](smallmenu.md) with general polar height $2p-1$. Writing $h=1-2p$, the density is proportional to $(1-h^2)\cos^2 a/[h^2+(1-h^2)\cos^2 a]$. A balanced sign at angle $\delta\le\pi/2$ loses a tail of length $\delta$ on one side. Its conditional error is at most $\delta/\pi$ by comparison to a constant density. Thus $\max_F|E(FI)|\ge pg$. This is trivial when $p=0$ and holds at equality for the uniform half-circle when $p=.5$.

Combining the two necessities implies

$$
 p(1+p-q)(K-4e)-D(B+8e)<0 .
$$

It remains to check a polynomial, with no angles left.

## Exact last step

The left side is affine in $t$, so use $0,p$ in turn. The line $p+q=.5$ cuts the triangle $0\le p\le q\le.5$ into two triangles. Within each, $D$ is affine. Use barycentric coordinates on each triangle. The resulting homogeneous degree-four polynomial has a strictly positive lower sign certificate on **17 triangles** after at most three midpoint subdivisions. Here are the complete verification instructions.

1. The initial corners in units of $1/1024$ are $(0,0),(0,512),(256,256)$ and $(0,512),(256,256),(512,512)$.
2. Substitute the barycentric sums for $p,q,t$ in every factor, and replace a constant by that constant times the sum of the barycentric coordinates as needed to reach degree four. For example use $p(1+p-q)(K-4e)-D\cdot 1\cdot(B+8e)$. Expand by choosing one corner per factor. Sum the terms with the same sorted four corner indices. These are the ordinary monomial coefficients before dividing by $1024^4$.
3. If any coefficient at either endpoint is nonpositive, split at all three edge midpoints and repeat on the four subtriangles. The function `prove()` uses Python integers for all sign tests, checks exact divisibility at every midpoint and records [the accepted triangles](rimwords-proof.csv). Only the illustrative column converting an integer to a decimal uses floating point. All coefficients pass. Since barycentric coordinates are nonnegative with sum one, the polynomial is positive everywhere, contradicting the necessary inequality.

## What this eliminates

Run `python3 -B LocalExchange/rimwords.py` in the [replay environment](README.md#replay), seed 81005. The program compares the coefficient identity with all eight direct costs on 1,000 arbitrary joint laws and checks the azimuth bound against 360,000 sampled disk points. The held-out four-axis candidate from 81C with its two least biased axes changed to balanced ones costs about .94128. Independent random orientation choices for each simulated **trial** would be a different mechanism. The mathematical average over wirings only locates an inexpensive fixed choice.

The two-balanced exclusion is conditional mathematics. There is no observable excess here to use in a new experiment. The [five-setting test](smallmenu.md) still works. For four settings any remaining example must have at least three unequal splits. Next determine whether a useful part of the wiring argument survives without perfectly balanced axes.
