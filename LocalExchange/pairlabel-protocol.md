# 83R · Can the same records certify entanglement with lower efficiency and an uncalibrated signal counter?

2 January 2027 UTC · [Source ae49e4f6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ae49e4f6fc231047589e1a4f6c6221800e138fd4) · [Plan](../RESEARCH_PLAN.md)

## Question

Keep [83Q](vacuumtap.md)'s two settings, but ask only about separability and the possibility of a common instrument for the two alternative jobs on $A$. A separable source would give a joint extension of the original signal detector label and the returned beam, preserving the reference correlations in the appropriate marginals. Test the existence of that extension by bounding the weighted dark probability using the two conditional reference-silence probabilities. Try the square-root beam splitter overlap and a tap matched to known reference loss. Seek a way around the need to reconstruct the true photon numbers. Distinguish lower sensitivity needed for power from detector properties needed for soundness.

## Prior work

* [Heinosaari et al., Eq. (4), pp. 1–2](https://arxiv.org/pdf/1710.00878#page=2), [published](https://doi.org/10.1103/PhysRevA.97.022112), define joint realization of a channel and observable by an instrument. See also [channel incompatibility via discrimination, Theorem 1](https://arxiv.org/pdf/1906.09859#page=3), [published](https://doi.org/10.1103/PhysRevA.101.032331), and [quantum channel marginal problems](https://doi.org/10.1103/PhysRevResearch.4.013249), published. These are established notions. The proposed comparison uses two conditional reference frequencies in a particular optical test.
* [83Q literature](vacuumtap-protocol.md) includes the phase conjugation apparatus, joint vacuum and steering searches. The dark-port sector overlap is already in [83Q](vacuumtap.md). This step changes the null hypothesis and allows an arbitrary local binary measurement on the incoming signal. Searched by joint channel, conditional click statistics, steering, compatibility, and optical inequality. Incomplete citation coverage and limited access to some papers. No priority claim.

## Prospective checks

Use $x=1/4$ and 100,000 attempts per setting for a lower-efficiency design with reference and nominal signal efficiency 0.90, $10^{-5}$ vacuum false rate and the same 90% minimum dark sensitivity. Use a calibrated upper bound on reference efficiency or fall back to perfect efficiency as its upper bound. Count every launch. Bound size by 1% for the primary comparison. Compute power, including a sensitivity grid down to zero incoming signal efficiency. Compare the noiseless thermal formulas to independent sums and check random compatible extensions and compatible products. Use $x=0.1,1/2,2/3$ only as additional mathematical checks. Require agreement below $10^{-8}$ for converged identities. Retain cases where the bound cannot certify incompatibility.

## Search log

~~~text
"entanglement" "no-click" Jensen classical correlations beam splitter two-mode squeezed entangled measurement attenuated vacuum no-click inequality optical on off
"separability" "no-click probabilities" detector click correlation photon number beam splitter entanglement Jensen attenuation inequalities optical witness two mode no clicks
"steering" "phase conjugation" vacuum probabilities optical channel conditional state untrusted click coherent benchmark conjugator entanglement of input
"steering" "no-click" correlated photon number untrusted arm beam splitter vacuum signal mode conditional state threshold detection two-mode squeezed entangled
"joint measurability" "phase conjugation" compatibility quantum channel measurement heterodyne on-off detection incompatible instruments bosonic channels conjugate measurement
"measurement channel compatibility" Gaussian channels vacuum projection squeezed entanglement breaking heterodyne threshold detectors compatibility information disturbance
"quantum channel" "measurement incompatibility" beam splitter no click quantum optical channels compatibility witness state discrimination output witness
"quantum incompatibility" channel and observable compatibility witness information disturbance optical state channel test conjugate phase coherent states squeezed measurement
"conditional" "nonclassicality" no-click probabilities thermal photon state heralding beam splitter inequalities Jensen single mode optical correlations
"no-click probabilities" photon number optical HBT nonclassicality witness conditional click heat signal Chebyshev Holder thermal calibration Jensen
"joint measurability" "entanglement-breaking channels" observable compatibility channel output conditional quantum steering one POVM channel joint extension witness
"instrument assemblage" "channel steering" "compatibility" entanglement breaking threshold efficiency joint measurement channel incompatibility witness bosonic
site:arxiv.org compatibility channels observables Heinosaari least disturbing joint non disturbance compatibility observable channel instrument proposition
site:arxiv.org "incompatibility" "channels" "observables" witness compatibility channel measure and prepare conjugate measurement instrument state discrimination tasks
site:arxiv.org "joint measurability" "channel" "phase conjugation" heterodyne detector on-off incompatible entanglement breaking conjugate optical Gaussian
site:arxiv.org "incompatibility" "heterodyne" "photodetection" photon number detector click threshold photon counting incompatibility measurements optical lossy
site:arxiv.org quantum optical two-mode squeezed state incompatible heterodyne threshold photodetection EPR quantum steering on-off non Gaussian
site:arxiv.org no-click probabilities nonclassicality criteria beam splitter optical source classical Jensen nonclassical correlations thermal source
site:arxiv.org "channel incompatibility" witness state discrimination theorem measurement channel compatibility Carmeli Heinosaari Toigo
site:arxiv.org "incompatibility" "phase-space" joint measurability photon number observable covariant heterodyne coherent state extremal rank one theorem
site:arxiv.org "channel steering" broadcast extension measurement channel incompatibility steering Bob conditioned hidden state theorem
~~~
