# A trinary record from three aligned phase measurements

[Reader](unanimous.md) · [Protocol](unanimous-protocol.md) · [Verification](unanimous-check.md)

**Visibility convention.** For compatibility, visibility loss acts inside the target device after the trusted qubit is supplied. The earlier classical measurement has access to that qubit before the loss. If instead both devices receive the same already depolarized state, the common input attenuation multiplies both predictions. It cannot restore exact compatibility at any nonzero attenuation factor when all equatorial inputs are tested. See [the distinction in 49Z](onebound-proof.md).

Put $x=u\cdot n$ for the projection of the incident equatorial Bloch vector on the common analyzer. With the [49C channel](phaseprice-proof.md) and all three axes equal, the first, pair and triple sign moments are $5x/8,1/2,9x/16$. Thus for majority sign $s$ the probabilities are

| Record | Probability |
|---|---:|
| All three $s$ | $\tfrac5{16}(1+s\tfrac{39}{40}x)$ |
| One particular placement of the minority | $\tfrac1{16}(1+s\tfrac18 x)$ |

These follow by the inverse sign transform. The second row occurs three ways per sign. The majority contrast is $21/32$, also given by the identity $\mathrm{maj}(a,b,c)=(a+b+c-abc)/2$. It lies below $1/\sqrt2$. A four-outcome parent with effects $(I+(sX+tY)/\sqrt2)/4$ and independent output randomization therefore works for the two majority marginals. The same holds for one reader. This is a test of the selected summaries only.

For agreement use the three outputs $+,-,\varnothing$, the last collecting everything else, including incomplete launches. Let $r$ be the probability of a directional record and $v$ its contrast. A parent for the perpendicular choices exists exactly when

$$rv\le r-(2r-1)_+(1-1/\sqrt2).$$

This is [49U's two-choice argument](sixrays-proof.md) with two antipodal directions per choice and perpendicular axes. A parent returning directions at both choices has average projection at most $1/\sqrt2$ since the two signed unit vectors are orthogonal. At least $(2r-1)_+$ of the weight must do so. Equality uses this much mass split equally on four unit bisectors, mass $r-(2r-1)_+$ for each choice alone on its axis, and any remaining mass on two nulls. This is also the two-setting specialization of [the known loss bound](unanimous-protocol.md).

For $r=5/8$ the limit on $rv$ is $3/8+1/(4\sqrt2)\simeq.55178$. The ideal $rv=39/64=.609375$ exceeds it by .0575983. For equal independent registration probability $\eta$ and incident transverse visibility $V$, replace $r$ by $(5/8)\eta^3$ and $v$ by $(39/40)V$. A contrast of one at $r=1/2$ is perfectly compatible. A claim based only on high contrast in a selected sample fails.

The analytic ceiling applies to the aggregate score even if readout losses under the classical hypothesis depend on the outcome. Sufficiency concerns the three **coarse** outputs. Agreement of this summary alone would not imply a parent for the eight separate patterns.
