# A sharp gap for two disjoint quarter turns

[Reader](disjoint.md) · [Checks](disjoint-check.md) · [Literature and protocol](disjoint-protocol.md)

### Statement and short proof at zero

Let $m\ge4$ and let $U$ be any strongly continuous unitary representation of $SU(m)$, with a unit source vector $v$ including any fixed spectators. Choose $A,B$ acting respectively on coordinates $1,2$ and $3,4$ by the determinant-one pair with eigenvalues $i,-i$, identity elsewhere. Opposite phase turns and real quarter rotations are conjugate. Define
$$P=\frac1{16}\int\|(U(A)-I)(U(B)-I)U(g)v\|^2\,dg$$
with normalized Haar measure. This is dimensionless. It is a probability only with the extra [controlled readout](whichbypass-proof.md). Write $\eta$ for the weight outside scalars and the two defining types. Then
$$\boxed{P\ \ge\ \frac{2}{m(m+1)}\eta.}$$
If the rephased and permuted examples for distinct labels have orthogonal spans, the same inequality holds with **all** weight $\delta$ outside the two defining types, including scalars. Both constants are sharp.

Here is the idea without the quantitative counting. On a finite irreducible type, Haar averaging computes the normalized trace. Restrict to the two commuting $SU(2)$ groups on the pairs. A quarter turn is nonidentity in every nontrivial spin. Therefore zero trace of the squared difference forbids a block with both spins nontrivial. By permutations no torus weight can have two disjoint unequal pairs. It must be constant or have one exceptional entry. If the highest weight has one entry separated by $d\ge2$, move one unit from its largest entry to a smallest one by a root operator. This produces a weight with two disjoint unequal pairs, including when the exceptional entry was low. Only the scalar and the two defining highest weights survive. They pass directly. The argument applies componentwise to infinite sums by positivity.

### 1. Convert to two unequal pairs

On spin degree $a$ the normalized character at the quarter turn is $c_a=\sin((a+1)\pi/2)/(a+1)$ by the [two-coordinate formula](sixthturn-protocol.md). The mean squared increment is $2(1-c_a)$. This is at least twice the fraction of nonzero magnetic frequencies. At odd $a$ all are nonzero and $c_a=0$. At even $a$ exactly one is zero and $c_a\le1/(a+1)$. The two increments factor on every product spin. Consequently $P$ on one type is at least $1/4$ times the fraction of torus weights with both $q_1\ne q_2$ and $q_3\ne q_4$, counting dimensions.

Represent weights by integer tuples modulo a common integer offset. Call a weight **multiple** here when no value occurs $m-1$ or more times. Let $F$ denote their dimension fraction. In any such weight one can group equal entries into two sets of sizes $r,m-r$ with $2\le r\le m-2$. Use a class of size at least two, or group two singletons. The chance that two ordered disjoint random pairs both cross the partition is
$$\frac{4r(r-1)(m-r)(m-r-1)}{m(m-1)(m-2)(m-3)}
\ \ge\ \frac8{m(m-1)}.$$
The product is smallest at the ends by symmetry and concavity of its logarithm. Permutations preserve multiplicities. Thus $P\ge 2F/[m(m-1)]$.

### 2. How many weights can escape?

We show $F\ge(m-1)/(m+1)$ in every nontrivial, nondefining type, and $F\ge m/(m+1)$ in the nontrivial types with trivial center character. The details below prevent double counting when $m=4$.

The escaping patterns are zero and permutations of $\pm(d,0,\ldots,0)$ with integer $d\ge1$. Patterns below omit trailing zeros. Count the dimensions of each full permutation orbit with multiplicity. We assign distinct multiple-weight orbits to the escaping ones.

* For zero of multiplicity $z$, the $m-1$ simple raising operators together are injective into simple-root spaces. Their joint kernel would be highest of weight zero. All root weights $(1,-1)$ have equal multiplicity, so their full orbit accounts for at least $mz$ dimensions.
* For a positive exception $d\ge2$ of multiplicity $s$ per coordinate, lowering toward any specified other coordinate is injective into $(d-1,1)$ by the positive weight of that two-coordinate spin. The target orbit has $m(m-1)$ entries or $m(m-1)/2$ when $d=2$. This gives at least $(m-1)/2$ times the original $ms$ dimensions. Reverse all signs for a negative exception, using the dual representation.
* A second available assignment for a positive exception that is **not highest** in dominant order uses all simple raising operators. The targets are $(d+1,-1)$ of multiplicity $a$ and $(d,1,-1)$ of multiplicity $b$. Thus $s\le a+(m-2)b$. Their orbits have sizes $m(m-1)$ and $m(m-1)(m-2)$, the latter halved when $d=1$. Hence the ratio is at least $(m-1)/2$, and at least $m-1$ if $d\ge2$. The same option holds in the dual. For $d=1$ use this raising assignment, since a highest exception of size one would already be a defining type.

For $m\ge5$ the lowering targets for $d\ge2$, their negatives, the raising targets for the two unit exceptions and the root orbit are all disjoint up to translation and permutation. The lowering targets have a repeated extreme of multiplicity $m-2$, and their range identifies $d$. The remaining patterns are distinguished by the ordered gaps and multiplicities of their entries. Thus multiple dimensions are at least $(m-1)/2$ times the escaping dimensions.

For $m=4$ the two lowered size-two exceptions can both point to the orbit $(1,1,0,0)$ modulo translation. If both occur, send one nonhighest sign to its raising targets instead. At most one sign can be highest. The other collision is between the raised positive unit target $(1,1,-1,0)$ and the negative lowered size-three target $-(2,1,0,0)$, or the reversed pair. Reassign that size-three exception to raising when possible. The new orbits have representatives $\pm(d+1,-1,0,0)$ and $\pm(d,1,-1,0)$ with $d=2$ or $3$. They are distinct from the retained targets. Only one sign is reassigned for a size-two collision. A type has one center character, given by the sum modulo four, so the size-two and size-three collisions cannot coexist. If the size-three exception is highest, the type is a symmetric cube or its dual. Its 20 monomials have four pure cubes, four products of three distinct coordinates and twelve with pattern $(2,1,0,0)$. Thus $F=12/20$ as required.

### 3. The stronger center-trivial count

Here every exceptional $d$ is a positive multiple of $m$. The root orbit covers zero at ratio $m$. For each exception use both the lowering and raising assignments when it is nonhighest. Each contributes at least $m-1$ times its dimensions. These orbits are distinct even across signs. Lowering has a repeated extreme of multiplicity $m-2$. The first raising pattern has just two nonzero entries of opposite signs with unequal magnitudes. The second has three nonzero entries, or four distinct values including zero when $m=4$. In four dimensions the consecutive gaps of the latter, in ascending order, are $1,1,d-1$ or their reverse, distinct for $d\ge4$. The root orbit is separate.

For an exceptional highest weight, use also the second lowering to $(d-2,2)$ or its negative. It is injective by the same spin string. This new orbit has at least $m(m-1)/2$ entries, sufficient together with the first lowering. It is distinct from the first targets since the smaller positive deviation from the repeated minimum is two. At $m=d=4$ it is also its own negative up to translation, but at most one highest assignment is used. These counts give at least $m$ multiple dimensions per escaping dimension. This proves the stronger fraction.

### 4. Remove a hidden scalar under calibration

Put $x$ for weight with trivial center character, $p$ for invariant weight. If the rephased examples for different labels span orthogonal spaces, the [center projection argument](rankread-proof.md) gives $p\le x/m$. Thus the first and second counts imply
$$P\ge\frac{2(\delta-x)}{m(m+1)}+\frac{2(x-p)}{(m-1)(m+1)}
\ge\frac{2\delta}{m(m+1)}.$$
With no calibration, the first count alone applies to weight $\eta$. In the symmetric square the only simultaneous nontrivial pair block is the product of the two defining doublets of total dimension four. Its conditional $P$ is $1/4$, giving $2/[m(m+1)]$ after division by the full dimension $m(m+1)/2$. The initial square of path one has orthogonal relabeled examples, so both versions are sharp. The opposing pair $e_1\otimes\bar e_1$ also attains the calibrated bound via its scalar and adjoint components.

At $P=0$ the [53E ranking](rankread-proof.md) supplies orthogonality, alignment along the first coordinate and exponent two by the same center, phase and normalization arguments. Neither a cost minimum nor a silent stabilizer is used. The additivity postulate is itself very restrictive. For three paths two disjoint pairs do not exist. Adding a fourth physical path requires a compatible extension premise.
