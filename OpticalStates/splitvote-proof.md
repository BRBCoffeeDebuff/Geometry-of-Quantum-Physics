# Exact two-axis boundary including the weak sign

[Reader](splitvote.md) · [Checks](splitvote-check.md) · [Prior work](splitvote-protocol.md)

**Visibility convention.** For compatibility, visibility loss acts inside the target device after the trusted qubit is supplied. The earlier classical measurement has access to that qubit before the loss. If instead both devices receive the same already depolarized state, the common input attenuation multiplies both predictions. It cannot restore exact compatibility at any nonzero attenuation factor when all equatorial inputs are tested. See [the distinction in 49Z](onebound-proof.md).

Keep [49V's two common perpendicular axes](unanimous-proof.md) and let the transverse visibility be $V$. All signs register. In either basis the measurement reports a sign and a flag, strong with probability $H=5/8$ and weak with probability $L=3/8$. The minority position in a weak result is an independent uniform draw, so keeping both flags and signs is equivalent to keeping all eight outcomes. Write
$$A=39/64,\quad B=3/64,\quad D=(2H-1)/\sqrt2.$$
The signed contrasts **per launch** are $AV,BV$. Define
$$V_*=\frac{AD+\sqrt{L^2(A^2+B^2)-D^2B^2}}{A^2+B^2}=.90155948\ldots.$$
The complete measurements are compatible with one earlier record exactly for $0\le V\le V_*$. This is the positive crossing of
$$(AV-D)^2+(BV)^2=L^2.$$

## Upper bound

In any joint measurement assign reward weights $a,b\ge0$ to the signed strong and weak outcomes on each axis. The mean of the two weighted projections of the parent's normalized Bloch vector on those signed axes is $aAV+bBV$. Given a flag pair, the largest possible mean is $a/\sqrt2$ for two strong, $b/\sqrt2$ for two weak and $\sqrt{a^2+b^2}/2$ for one of each. This uses orthogonality and the unit disk, and holds regardless of sign correlation.

The mixed pair is worth at least the average of the two equal pairs, since $2(a^2+b^2)\ge(a+b)^2$. Hence the best coupling for the upper bound uses the largest possible mixed probability $2L$, leaving $2H-1$ for two strong. It follows that
$$a(AV-D)+bBV\le L\sqrt{a^2+b^2}.$$
Choosing $(a,b)=(AV_*-D,BV_*)/L$ gives a unit vector with two positive components. Equality holds at $V_*$, and any larger $V$ violates the bound.

## Attainment

At the boundary use the same $a,b$. With mass $2H-1$ take two strong flags and the bisector of the two signed axes as the parent Bloch vector. With mass $L$ each take strong–weak and weak–strong, using component lengths $(a,b)$ and $(b,a)$, respectively. In every flag pair split the mass uniformly over all four sign choices with corresponding signs of the vector. Use effects equal to their mass times $I+h\cdot\sigma$. They are positive and sum to identity. The sign marginals give exactly $D+La=AV_*$ and $Lb=BV_*$. Scaling all vectors by $V/V_*$ covers smaller visibilities.

Treating a split sign as fair amounts to replacing $B$ by zero, giving $V_0=(L+D)/A=.90547971\ldots$. At $V=.903$ the trinary record is compatible, while the full record is not. The conclusion concerns a single prior quantum measurement of an unknown input, with unrestricted subsequent classical processing. It leaves intact [49T's fixed-source result](allangles.md).
