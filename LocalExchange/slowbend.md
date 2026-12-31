# 69S · The least angular change a receiver can make

[Index](README.md) · [Prior work and test design](slowbend-protocol.md) · [Program](slowbend.py) · [Data](slowbend-data.csv) · [Derivatives](slowbend-steps.csv) · [Checks](slowbend-checks.csv) · [Trials](slowbend-trials.csv) · [Replay](README.md#replay)

**Suppose a detector works for every arrival direction. How gently could its internal response change as we turn the beam?** A circularly polarized input comes with two turns of phase across the sky. Those turns have to go somewhere. Spreading the change as evenly as possible gives precisely the familiar response of three perpendicular electric sensors, up to a fixed change of output basis.

A different goal sounds almost the same. Minimize the **average squared** change. That fails to select a unique answer. Even two outputs can do equally well on average by changing rapidly near the equator and slowly near the poles.

![The four receivers have identical integrated twist and mean squared change. Only the ordinary response has constant minimal speed. For an equatorial right angle the ordinary match is one quarter and the two-output match is zero](slowbend.png)

The difference can be large. Illuminate from one direction and ask what fraction of its normalized success signal passes a filter matched to another. When the two directions differ by angle $\alpha$, minimum **peak** change predicts

$$
p(\alpha)=\cos^4(\alpha/2).
$$

For a right angle this is **one quarter**. For opposite directions the outputs are orthogonal. A two-output rival with the same average cost gives zero and one respectively on the equator.

## What was minimized?

Use the direction sphere of radius one and the [nonvanishing response of 69R](skyport.md) to a single helicity. Write v for the local unit success vector, giving a smooth ray in a fixed finite complex output space. All success channels, including hidden ones, count. The angle between rays v and u is $\arccos|\langle u,v\rangle|$. The speed for a unit tangent X is $\|D_Xv\|$, where $D_Xv=(I-vv^\dagger)\partial_X v$. Let L be its supremum over directions and unit tangents. Gains have been divided out. The topology fixes a signed integral. **Assuming minimization of L is a further physical choice.**

The shortest conventional calculation simply forms the overlap of two circular vectors. Rotate one direction about y by $\alpha$. The absolute overlap is $(1+\cos\alpha)/2$ and squaring gives the displayed answer. What the longer argument removes is the fixed three-component coupling. It uses [established geometry](slowbend-protocol.md) and the usual overlap rule for reading the output.

## Why a peak limit fixes the whole surface

The success line is isomorphic to the input line because the response never vanishes. Its Berry curvature F therefore integrates to $-4\pi$ for positive helicity. At a positively oriented orthonormal pair of tangents X,Y,

$$
F(X,Y)=-2\,\operatorname{Im}\langle D_Xv,D_Yv\rangle ,
\qquad
|F(X,Y)|\le \|D_Xv\|^2+\|D_Yv\|^2\le 2L^2.
$$

The sphere has area $4\pi$, so $L\ge1/\sqrt2$. The ordinary circular vector attains the bound by its small-angle overlap. At equality every inequality must be saturated pointwise by continuity. Both speeds are $1/\sqrt2$ and $D_Yv=iD_Xv$. The map of rays is holomorphic in a positively oriented complex chart. One can check this directly by taking ratios to any nonzero component, which cancels the parallel derivatives. Opposite helicity conjugates the map.

**Direct degree-two rigidity argument.** Use $z=e^{i\phi}\tan(\theta/2)$. The unit sphere metric is $4|dz|^2/(1+|z|^2)^2$. For a local holomorphic representative f of the output ray, projecting its derivative off its own line gives
$$
\partial_z\partial_{\bar z}\log\|f\|^2=\frac{2}{(1+|z|^2)^2}
=\partial_z\partial_{\bar z}\log(1+|z|^2)^2 .
$$
The difference of the logarithms is harmonic, so on a disk around zero it can be removed by multiplying f by a nonvanishing holomorphic scalar. Now $\|f(z)\|^2=1+2|z|^2+|z|^4$. Expand f in powers of z and compare every mixed coefficient. Its coefficients are orthogonal with norms $1,\sqrt2,1$ and all higher ones vanish. A single isometry thus gives the representative
$$
(1,\sqrt2\,z,z^2).
$$
Holomorphic continuation fixes the ray on the whole sphere, including infinity. The overlap of two normalized representatives has modulus $|1+\bar z z'|^2/[(1+|z|^2)(1+|z'|^2)]$. This is the spin-one coherent sphere. The three-dimensional span is forced even when arbitrarily many success amplitudes are allowed.

## A failure of average minimization

The spherical mean of $\|D_Xv\|^2+\|D_Yv\|^2$ is at least one. Holomorphic maps of degree two attain one without needing constant speed. For example replace the representative by $(1,0,z^2)$. It has no common zero in homogeneous coordinates. Its polar and azimuthal speeds agree and range from zero to one. The two poles are regular as rays and the derivative there vanishes. Equatorial longitudes 0 and $\pi$ give the same ray. This response is also obtained by projecting the circular field into two Cartesian components and normalizing as in [69R](skyport.md), up to fixed basis and phase conventions.

In fact any receiver using only two success amplitudes requires $L\ge1$. Its Bloch sphere map has degree of magnitude two, hence hits the same value at some antipodal inputs. Otherwise the normalized difference of the two Bloch vectors at opposite inputs is an odd map homotopic to the original by positive interpolation. Odd sphere maps have odd degree. The opposite output must also be hit by surjectivity, within $\pi/2$ of one of those two inputs. Its ray distance is $\pi/2$. The lower bound follows. This is the even-degree case of the [Olivier–Gromov bound](slowbend-protocol.md) after accounting for Bloch angles.

## Computation and proposed check

[Four cases](slowbend-data.csv) use normalized vectors with components proportional to $a\cos^2(\theta/2), b e^{i\phi}\cos(\theta/2)\sin(\theta/2), d e^{2i\phi}\sin^2(\theta/2)$ for triples $(1,\sqrt2,1),(1,0,1),(1,2.4,1),(1,2\sqrt2,4)$. Their peaks are approximately .7071, 1, 1.2 and 1.4142. The speed squared from the azimuthal derivative is the variance of the component indices 0,1,2 divided by $\sin^2\theta$. [Polar finite differences](slowbend-steps.csv) independently converge to the same speeds. Plaquette phases and Gauss integration check total twist and mean separately. [One thousand held-out comparisons](slowbend-checks.csv) match the three-vector frame to squared overlap and verify invariance to a nonzero gain and conjugation. Seed 69019, $10^{-9}$ algebra tolerance. The plots show smooth model evaluations. A mesh alone cannot bound an arbitrary peak.

One [registered test](slowbend-trials.csv) uses a programmable coherent analyzer with access to the output modes. Calibrate the y matched direction and use an x input with total efficiency .8. The minimum model predicts .20 unconditional matches. Reject at 65 or fewer matches on 600 independent launches. Include absence as nonmatch. Keep the aggregate absolute bias below .01, including loss, alignment, analyzer leakage and drift. Near a right angle the predicted rate changes by .4 per radian, so even .025 radians can consume the entire allowance to first order. The false rejection risk is below $3.70\times10^{-8}$. At .01 true acceptance plus adverse bias, the miss probability is below $1.86\times10^{-28}$. Binomial tails, 50,000 simulated batches and five standard errors on sample means. An intensity comparison gives the optical fraction, while trial statistics additionally assume calibrated individual readout. An unexplained loss can falsely reject the rule. One successful comparison cannot verify the global optimum.

**Decision.** Geometry now supplies the ordinary angular overlap conditional on minimizing worst stretch. It explains why the number three appears without postulating three fixed dipoles. It leaves the gain, the action, the accessibility of the internal state and individual outcomes open. A useful next test is whether a more physical condition of rotational symmetry can select or bound this response without postulating the minimum.
