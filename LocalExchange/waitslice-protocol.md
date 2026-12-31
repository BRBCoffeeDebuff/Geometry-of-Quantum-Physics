# 63Y · How much waiting does a causal approximation to geometric depth require?

31 December 2026 UTC · [Source 0e9a4071](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0e9a4071a1ea1d7b283f83d311b0481de2778d33) · [Plan](../RESEARCH_PLAN.md)

## Prior and intended comparison

[63X](depthfilter.md) rules out exact undistorted phase for a passive causal stationary channel. Measure distance by the largest complex amplitude discrepancy over the specified band, with absolute phase, gain and physical delay fixed. Target $M=e^{-y|\omega|-iD\omega}$ for depth $y>0$ and added delay $D\ge0$. Seek matching orders for long waits over the entire frequency axis and a lower bound from one finite-band weighted observation. Do not fit the delay or allow arbitrary phase compensation after measuring.

* [Nehari, Annals of Mathematics 65, 153–162](https://doi.org/10.2307/1969670), [lecture notes, Theorem 1.1.2](https://users.fmf.uni-lj.si/kostenko/teach/HankelNotes.pdf#page=9), connect bounded extension with the norm of a Hankel matrix. Testing a causal approximation by the output it would require before a probe starts is the elementary lower-bound direction. Use one explicit probe and no assertion that an unconstrained optimal approximant is passive.
* [Macke, Ségard and Wielonsky, Eq. 1 and the minimization following it](https://arxiv.org/pdf/physics/0503055#page=2), [Physical Review E](https://doi.org/10.1103/PhysRevE.72.035601), optimize out-of-band gain for prescribed pulse advance and in-band distortion. Our target is delayed smoothing, with gain everywhere at most one. Compare also [31R](../Retention/colors-proof.md) for isolated probes and [63X](depthfilter-protocol.md) on causal smoothing.
* Public and citation searches covered temporal scale space, shifted kernels, approximation, gain limits and optical advances. The original Nehari article was identified bibliographically. No priority inferred for the estimates.

## Fixed test

Use Fourier convention $e^{-i\omega t}$. Let a formal unit input $f(t)=2t e^{-t/L}/L^{3/2}$ on $t\ge0$ be compared with $f(-t)$. Project both to the same two-sided band for a physical measurement. Account for the omitted norm by passivity. Compare the exact delayed Poisson kernel to truncating its negative-time part and to zero delay. Check the full-axis lower witness independently by time and frequency integrals, and band projection by mesh refinement with tolerance $10^{-8}$. A known failure case is to use the noncausal target as if it were an actual passive device.

Set $y=1$, $L=(D+y)/2$, $D=0,1,4,16,64$, holding out $D=16,64$. Use $0.001\le|\omega|\le12$ as primary at $D=1$, plus a reduced range $1\le|\omega|\le2.125$. Log all nonpositive bounds. For the broad range compare the calibrated **unnormalized** real signed overlap of output with projected reference. Allow 0.005 total absolute error in overlap, including phase and spectral tails. Require predictions separated by more than 0.01 to call them resolved. For a 1% full-axis amplitude goal give a necessary and a sufficient waiting time if available.

## Search log

~~~text
"Poisson kernel" Hankel operator Nehari causal approximation exp(-|x|) delayed signal exponential response causal filter approximation noncausal smoothing
site:arxiv.org Nehari Hankel operator distance causal approximation delayed noncausal smoothing transfer functions worst case delay lower bound
site:arxiv.org finite band causal approximation passive bound prediction delay negative time advance transfer function causality largest gain Macke
site:arxiv.org causal approximation Poisson kernel exponential low pass absolute frequency non causal Lorentzian Cauchy impulse response delay truncate
site:arxiv.org Hankel operator integral kernel (1+x+y) Hilbert matrix power 2 norm Wiener Hopf positive shifted Hankel 2026
site:arxiv.org approximation noncausal filters latency constraints lower bounds delay finite bandwidth causality Schur Nehari 2026
"On bounded bilinear forms" Nehari 1957 theorem doi distance analytic functions
site:arxiv.org Nehari theorem continuous-time distance H infinity Hankel operator on L2 half line formula distance Hardy transfer function approximation
"optimal superluminal systems" passive causality bounds frequency band causal distortion 2025 2026
"causal" "Poisson" time causal scale-space semigroup exponential attenuation optical frequency temporal smoothing Lindeberg Poisson kernel scale space
"Zeev Nehari" "On bounded bilinear forms" doi 153 162 1957
"Nehari" theorem Hankel operator distance Hardy norm causal system approximation continuous time ||H||  control H infinity theorem lectures pdf
~~~
