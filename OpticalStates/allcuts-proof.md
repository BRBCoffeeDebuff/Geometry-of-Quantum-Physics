# A continuum lower bound and a failed saturation argument

[Reader](allcuts.md) · [Screen](allcuts-protocol.md) · [Reproduction](allcuts-check.md)

## Rotations of one arrangement

For $m\ge2$ distinct rotations modulo $60^\circ$ of the [49U hexagon](sixrays-proof.md), use perfect visibility and directional rate $r$. The [50A cost](qubitshare-proof.md) is exactly
$$q_m=\max(0,(mr-1)/(m-1)).$$

On a classical branch sample a hypothetical answer for each choice conditional on its message. Every refined input effect contributing to a directional answer must be supported on that rank-one effect. If only the equator is tested the same conclusion holds because a positive effect with a zero on the opposite equatorial state annihilates it. Two different rotations have disjoint sets of lines. A classical branch can therefore report direction for at most one choice. Averaging on the mixed state and over choices gives $r\le(1-q)/m+q$. A retained input can always supply a sharp direction. Otherwise measure a uniformly guessed setting, using a blank for a wrong guess. Thin correct guesses if $r\le1/m$. This attains equality.

All rotations require at least $r$ by taking finite subsets of unbounded size. Keep the input with that probability and use only scalar records otherwise. This attains $r$ for all rotations. In particular every procedure for three independent angles needs at least $15/16$ for the ideal source.

## The full family

Write $z_i=e^{i\theta_i}$, $B=\sum_i s_i z_i$ and $P=\prod_i s_i z_i$. The input effect of a sign pattern has form $E_s=a_s I+b_{s,x} X+b_{s,y}Y$ with
$$a_s=(1+|B|^2)/32,\qquad b_{s,x}+i b_{s,y}=(4B+3P\bar B^2)/128.$$
Indeed the [49T moments](allangles-proof.md) give pair sum $(|B|^2-3)/4$ and triple direction $P\sum z_i^{-2}=P\bar B^2-2B$. Computational basis inputs give the same weights, so there is no $Z$ component.

For a given setting the largest fraction independent of the input is the [known noise content](allcuts-protocol.md) $\sum_s (a_s-|b_s|)$. A scalar contribution to each effect cannot exceed its smaller eigenvalue, and taking them all achieves this fraction.

For directions $(1,1,i)$ the four equal-first-sign patterns have $a=24/128$ and $|b|=\sqrt{569}/128$. The four opposite-first-sign patterns have $a=8/128$ and $|b|=7/128$. Their total scalar share is
$$(25-\sqrt{569})/32\simeq .0358212 < 1/16.$$
Thus simply discarding a sixteenth cannot reach the rotational lower bound across all settings. A common earlier measurement could give genuinely input-dependent classical data, which is a separate question.
