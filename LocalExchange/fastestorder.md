# 91Q · The best order of the same eight slots

[Index](README.md) · [Prior work and test design](fastestorder-protocol.md) · [Program](fastestorder.py) · [Data](fastestorder-data.csv) · [Orders](fastestorder-all.csv) · [Continuous](fastestorder-cover.csv) · [Finite](fastestorder-integer.csv) · [Power](fastestorder-power.csv) · [Replay](README.md#replay)

**A different order ties the best sign pattern.** Send the seven nonconstant Fourier patterns in eight slots, numbered from zero. In the usual order an ideal reader needs 7.875 slots on average. Send exactly the same rows in order $1,3,5,7,2,6,0,4$ and recalibrate the reader. The best mean drops to **7.6897753 slots**, equal to the best possible with any seven orthogonal phase patterns in eight equally bright slots.

![Mean waits across all permutations and a continuous bound for arbitrary phases](fastestorder.png)

The last four positions now all have even indices. The alternating pattern therefore ends in a constant stretch of four entries. The last two indices also agree modulo four, so two more patterns have a common ending with the unused reference after overall phase alignment. This is the [early reading rule](unusedwave.md). Only 384 of the 40320 Fourier orders attain this optimum. For the Sylvester sign array 8064 orders do.

This comparison counts received slots. It charges no time or work for changing phases, reordering the source or controlling the memory. The [continuous speed problem](phaseecho.md) has different constraints.

## How far the proof goes

Take $n\ge4$ slots and $n-1$ equally likely, orthogonal one-excitation signals with the same uniform brightness. Take the unused column as constant by removing each row's common phase. Align the last entry of every column to $+1$ and use unit-modulus entries, with normalized row averages as inner products. Write $b_i$ for the length of the constant ending of column $i$ divided by $n$, sorted decreasingly. The normalized saving is
$$
 V=\frac{n-1}{n}(n-\mathbb E K)=\sum_i b_i p_i
$$
for the [optimal schedule](unusedwave.md), where $K$ is the final answer slot and $p_i$ the early answer probability given label $i$. The largest possible $V$ under the following restrictions is bounded by
$$
 V_*=1-\frac{(1+1/\sqrt2)^2}{4}=.2714466094\ldots
$$
* For signs and for finite abelian character tables the bound holds for every order and every size.
* For arbitrary complex phases an integer proof gives the same bound through $n=239$. For every size the upper bound is .271738. This small remaining interval is unresolved.
* For every $n$ divisible by four, a cyclic Fourier table in a suitable order attains $V_*$. Thus, for example, the unrestricted optimum is exact at 8, 12 and 16. An upper bound alone need not be attainable for every other size.

### Allocating the single unused dimension

The resource constraint is $\sum p_i/(1-p_i)\le1$. For any $a>0$, maximizing each term after subtracting its cost multiplied by $a^2$ gives
$$
 V\le a^2+\sum_i(\sqrt{b_i}-a)_+^2 .
$$
Use $a_0=(1+1/\sqrt2)/4$. A list starting with $1/2,1/4,1/4$ and remaining entries at most $a_0^2=.182138\ldots$ reaches equality at $V_*$ by choosing $p_i=(1-a_0/\sqrt{b_i})_+$. To realize this in a cyclic table, put odd time indices first, then indices equal to two modulo four, then multiples of four. The order-two frequency and both order-four frequencies supply those three lengths. The sign array in natural Sylvester order does the same for powers of two.

Let $r,t,s,v$ be the first four lengths as fractions, padding with zero. The first $j$ used columns and the constant column all equal one on at least $b_j$ of the rows. Their sum has mean square $j+1$ by orthogonality, so $b_j\le1/(j+1)$. Hence terms from the fifth on never help in this bound. This is the familiar [constant rectangle estimate](fastestorder-protocol.md).

For **signs**, any two used columns are balanced and pairwise independent. Accordingly $r\le1/2$ and $t,s\le1/4$. If four are available let $Z$ be their sum. Then $Z(Z+2)\ge0$ by parity, with mean 4 and value 24 where all four agree at $+1$. Hence $v\le1/6$. Substitution proves the result.

For a **character table**, normalize by the unused character and translate the last time index to the identity. Matching the first $j$ characters means lying in their common kernel. Its fraction is the reciprocal of the order of the subgroup they generate in the dual group. This follows by averaging the sum of the characters in that subgroup. If $r\le1/3$, the list $(1/3,1/3,1/4,1/5)$ already gives an upper bound below .234. Otherwise the first character has order two. Every subsequent subgroup has even order. It has at least four elements with two or three used characters, and at least six with four. The same bounds as for signs follow.

### General phases

Let $A,B,C,D$ denote the first four used columns when present. Write $R,T,S$ for the nested endings of lengths $r,t,s$ in units of the full train. The following restrictions use no model for the angles outside those sets.

1. Put $X=(1+A)/2$ and $d=.5-r$. Then $X=1$ on $R$ and its mean square outside $R$, counted over the whole train, is $d$. Orthogonality to $B$ gives
$$
 2t-r\le \sqrt{d(1-r)} .
$$
Indeed the real part of the integral of $B$ over $R$ is at least $2t-r$, and the remainder is bounded by Cauchy–Schwarz.

2. Put $Y=(B+C)/2$. The mean square of $X+uY$ is $(1+u^2)/2$. On $S,T\setminus S,R\setminus T$ its squared modulus is respectively at least $(1+u)^2,1,(1-u)^2$ for $0\le u\le1$. Thus
$$
 2u(s+t-r)\le d+(d+t-s)u^2,\qquad
 s+t-r\le\sqrt{d(d+t-s)} .
$$
Choose $u=\sqrt{d/(d+t-s)}$ for $d>0$, or take the small positive $u$ limit at zero.

3. Apply the first argument to $(1+A+B+C)/4$ and $D$. This gives $2v-s\le\sqrt{(.25-s)(1-s)}$. For $s\ge.23$ the upper bound on $v$ is below .178, since $s+\sqrt{(.25-s)(1-s)}$ decreases. Thus the fourth term vanishes there.

If $t\le.25$ and $s\ge.23$, the desired bound follows immediately. If $t\le.25$ and $s<.23$, substitute $(.5,.25,.23,.2)$. For $r\le.435$ substitute $(.435,1/3,.25,.2)$. Both give strictly less than $V_*$. Only $r>.435,t>.25$ needs a computation.

## Auditing the remaining inequalities

The [program](fastestorder.py) uses integer upper bounds for this last case. Choose $a=426776695/10^9$ in the allocation bound. To enclose $\sqrt{j/n}$ multiply by $10^9$, take the integer square root of the floored squared quantity and add one, then divide by $10^9$. All comparisons of costs use integers.

[Finite-size calculation](fastestorder-integer.csv). Write $j=nr,k=nt,l=ns,D_0=n-2j$. Enumerate triples obeying
$$
 2(2k-j)^2\le D_0(n-j),\qquad
 4(k+l-j)_+^2\le D_0(D_0+2k-2l).
$$
Use $v\le\min(s,\lfloor n/5\rfloor/n)$ below .23 and omit the term otherwise. At fixed $j,k$ smaller $l$ below .23 cannot improve this upper bound. The first inconclusive size is 240 with counts 119,65,57. That list is **not a constructed waveform**. It exposes a weakness of the relaxation.

[Continuous calculation](fastestorder-cover.csv). Cover $r,t$ by cells $[j,j+1]/M,[k,k+1]/M$. In grid units put $d_0=M/2-j$. Retain only $2k\le j+1+\sqrt{d_0(M-j)}$. For $l=Ms$ the second inequality implies
$$
 (l+k-j-1)_+^2\le d_0(d_0+k+1-l).
$$
Use the upper root $j+1-k-d_0/2+\sqrt{5d_0^2+4d_0(2k-j)}/2$ rounded up and capped at $M/4$. For the small-$s$ case also cap at $.23M$ and allow $v=.2$. Otherwise omit the fourth term. Tests at $M=1000$ through 20000 use upper endpoints for every reward. The final 1201415 boxes give $V\le .271737022$. The coarse grids give weaker proofs, not statistical estimates.

## Independent check and experimental meaning

Run **python3 -B LocalExchange/fastestorder.py** in the [pinned environment](README.md#replay), seed 91017. Direct allocation and [trial orders](fastestorder-data.csv) include size 64. [Enumeration](fastestorder-all.csv) checks every order of three eight-slot arrays. One is made from the four-sign array $H$ as $\left(\begin{smallmatrix}H&A\\H&-A\end{smallmatrix}\right)$ in block notation, where $A$ multiplies row $j$ of $H$ by $\exp(2\pi\mathrm i\sqrt2\,j)$. It is orthogonal by blocks. Its cross ratios include phases of infinite order, excluding a character table even up to row and column phases and permutations.

Use a randomized balanced comparison of the two Fourier orders with 50000 independent launches in each arm. Record $8-K$ on each correct permanent answer and zero on wrong, missing or ambiguous gates. At uniform efficiency $\eta$ and clean single excitation, each routed single rate is multiplied by $\eta$ with losses going to silence, no doubles. The expected difference is $.1852247\eta$ slots. Independent timing, waveform, recovery, control latency, dark gate and source calibrations must limit upward differential bias to .01. For a positive improvement require a difference above $.01+14\sqrt{\log(400)/(2\cdot50000)}=.1183664$ slots, one-sided risk at most .005. [Simulated power](fastestorder-power.csv) was all 25000 trials at .75 efficiency and none at .5. A null result at calibrated sensitivity challenges the particular claimed advantage in the implemented apparatus. Linear waves reproduce the same weighted fractions.

**Decision.** The gain comes from ordering and cancelable endings. A cyclic clock can perform as well as signs under this accounting. The benefit is less than a third of a slot at eight slots, and no universal detector action or new spacetime geometry follows.
