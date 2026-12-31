# Third-order recovery and the sharp fourth-order ambiguity

[Reader](parityfour.md) · [Related work](parityfour-protocol.md) · [Verified mixtures and test](parityfour-check.md)

## Recovering triples

Use the [48P](paritytime-proof.md) signs $s,t$, effects $(I+sA)/4,(I+tB)/4$, and counts $E,O$. Write $(k)_r=k(k-1)\cdots(k-r+1)$. At known positive independent efficiencies,

$$
\langle(n)_3\rangle=32\left(
\frac{3\langle (E)_2 O\rangle}{\eta_E^2\eta_O}-
\frac{\langle (E)_3\rangle}{\eta_E^3}
\right).
$$

To see this, take any normalized three-particle marginal and let $c$ be the expectation of $A\otimes A\otimes I$, including label identities. Each placement of the pair has the same expectation by exchange symmetry. Average the product of three effects over the four sign choices. With two even and one odd one gets $(1+c)/64$. With three even one gets $(1+3c)/64$. There are $(n)_3$ ordered triples, which proves the formula after efficiency correction and averaging. This is valid for arbitrary labels and finite third factorial moment. At low efficiency the signed subtraction can be noisy.

For support through three, set $F_j=\langle(n)_j\rangle$. Then $P_3=F_3/6$, $P_2=(F_2-F_3)/2$, $P_1=F_1-F_2+F_3/2$, and normalization gives $P_0$. The earlier two moments are [48P's](paritytime-proof.md). The four sign settings suffice.

## How much can be hidden at four?

Now require one internal state, at most four incident photons, $M\ge3$ input times, all exit times, balanced one-step links and access to **arbitrary phases at each delayed link**. Two preparations agree if their complete odd/even count laws agree at every setting. Then the largest possible absolute difference of incident $P_1$ is

$$
\frac{12}{51+r_x+r_y},\qquad
r_x=4-\mathbf1_{M\ge4}-\mathbf1_{M\ge6},\quad
r_y=4-\mathbf1_{M\ge5}-\mathbf1_{M\ge7}.
$$

The lower examples agree even at each setting. The upper bound uses a richer phase scan than the four settings for triples. Known positive uniform efficiencies within each class merely make an invertible affine substitution in a finite polynomial.

### What a single occupation pattern contributes

Use the generating function $\langle z^E w^O\rangle$, first at unit efficiency. Set $x=(z-1)/4$, $y=(w-1)/4$, $a=1+x+y$. Its one-particle input operator is $I+(z-1)T_E+(w-1)T_O$. This is tridiagonal with diagonal $a$ and successive links $x,y,x,y,\ldots$ times conjugate phases in the two directions. The [standard symmetric tensor rule](collectone-proof.md) gives the number-sector operator. Averaging over independent uniform phase angles erases all elements between different occupations by the cut argument of [48N](slotphase-proof.md). Thus identical data imply identical averages for two mixtures of occupation patterns with unchanged total weights. Conversely a single occupation has phase-independent statistics. This reduces the extremum exactly to mixtures of patterns.

For such a pattern with multiplicities $m_i$ and total $n$, take the sum over distinct permutations of a fixed input list, multiplying the indicated matrix elements. Symmetric normalization cancels the number of possible initial orderings. Every crossing on the line must be paired with an opposite crossing at the same link. The form through four is

$$
a^n+a^{n-2}(c_x x^2+c_y y^2)
+a^{n-4}(d_x x^4+d_y y^4+e x^2y^2),
$$

omitting negative powers. The first pair coefficient on edge $i$ is $m_i m_{i+1}$. A double exchange at that edge contributes $\binom{m_i}2\binom{m_{i+1}}2$. Two disjoint exchanges on disjoint edges multiply their pair coefficients. Two consecutive edges require the middle slot twice, giving coefficient 2 for $(1,2,1)$ at four. All are nonnegative. Here $x$ links have odd starting index in one-based time.

### The only polynomial identity needed

Use formal variables $a,x,y$ before substitution. A difference of mixtures vanishes at $a=1+x+y$. Evenness in $x,y$ forces it to vanish also at $1\pm x\pm y$ independently. Hence all four distinct linear factors divide it. At total degree at most four the difference is a constant times

$$H=(a-1)^4-2(a-1)^2(x^2+y^2)+(x^2-y^2)^2.$$

The zero polynomial leaves identical incident number laws, by comparing pure powers of $a$. Otherwise orient and scale the signed mixture difference to give $H$. Its single weight is $-4$. We seek the smallest possible positive mass before normalizing.

### Lower bound on required mass

Let $c=c_x+c_y$. Read the homogeneous parts separately.

* At zero the positive weight is 1. At one only a negative weight is needed.
* At two, net weight 6 and signed $c$ equal to $-4$ with $0\le c\le1$ force positive mass at least 10.
* At three, signed $c$ equals 8 with $0\le c\le2$, forcing at least 4 positive mass. The bound on $c$ follows from the product of total occupations on the two sides of the odd/even bipartition.
* At four, every pattern satisfies $0\le L=c-r_xd_x-r_yd_y-e/2\le3$. To check it, two pairs on one edge give $c=4,d=1$. Two distinct same-color edges use four singly occupied sites. The least $c$ for such edges is 3 if joined by a middle edge and 2 if separated further. These layouts first fit at lengths 4 and 6 for $x$, 5 and 7 for $y$. With mixed colors the overlapping $(1,2,1)$ gives $c=4,e=2$ and disjoint pairs give $c=2,e=1$. With no double exchange the occupied edges can only form a star with center occupied once, a single edge with at most three pair choices, or no edges. This exhausts the cases. In the degree-four part of $H$ the signed $L$ is $-4-r_x-r_y+1$. Negative mass is therefore at least $(3+r_x+r_y)/3$. The net weight is 1, forcing positive mass at least $2+(r_x+r_y)/3$.

The total is at least $(51+r_x+r_y)/3$. The positive part of a difference of probabilities has mass at most one. Rescaling the single weight gives the asserted upper bound.

### Attainment

Here are integer weights for $3H$. Separate positive and negative parts, divide each by $51+r_x+r_y$. The [input list](parityfour-input.csv) uses one-based **time lists**. Below strings such as 120 instead mean **occupations** of times 1, 2, 3.

| Occupation | Signed weight |
|---|---:|
|000, 100|3, −12|
|020, 110, 011|30, −6, −6|
|030, 120, 021|−24, 6, 6|
|121, 130, 031, 040|$-3,-u,-v,u+v$|
|$D_x,D_y$|3 each|

For each color take $D$ attaining its least $c=r$ with a unit same-color double exchange. Start at $i=1$ or 2 according to color. Use two pairs at $(i,i+1)$ if $r=4$, four consecutive singles starting at $i$ if $r=3$, and singles at $i,i+1,i+4,i+5$ if $r=2$. Let $u,v$ be the sums of the two patterns' $c_x,c_y$ respectively. Then $u+v=r_x+r_y$. Substitution of the pair and double-exchange coefficients gives $3H$. The two normalized laws consequently agree at every phase and meet the bound. For $M=3$ the denominator is 59. Summing by number gives $(3,0,30,12,14)/59$ and $(0,12,12,24,11)/59$.

### If the entire clock record is retained

With the same single internal state, finite cap $D$, and independent uniform $(D+1)$st roots per link, phase averaging diagonalizes the input occupation as above. On the highest sector, entries for exactly $D$ counts and their time list form a triangular map. Every delayed step increases the time sum, while the all-early way to the same list has probability $4^{-D}$ before loss. Order by increasing time sum. This gives an invertible block with known positive efficiencies. Subtract the recovered top sector from lower-count probabilities and continue downward. Thus full times restore uniqueness in this restricted problem. This proof gives no favorable noise bound. An unbounded source, unresolved internal symmetries or a truncated aperture require separate work.
