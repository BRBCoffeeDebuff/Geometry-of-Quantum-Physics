# 84M · Why can the mean be accurate while so many individual signals split?

2 January 2027 UTC · [Source 11e84555](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/11e84555b8d3a458d0c33e412eb866cf478ea172) · [Plan](../RESEARCH_PLAN.md)

## Prior and minimal question

Keep [84K](sharingpair.md). Ask for the leading error of the average of any Lipschitz statistic on the measured deposits, including the center. In particular test cancellation in linear functions and the size and shape of the covariance correction using all readings without a hard cut. Try to falsify it by changing the symmetry of the gate. Retain explicit comparisons to a classical one-port assignment and a one-excitation quantum measurement.

* [Shekhovtsov, preprint v2, Proposition 1](https://arxiv.org/pdf/2110.03549#page=5) gives order one in temperature for the bias of a binary Gumbel-softmax **gradient** in general, second order for linear objectives. See also [the published categorical result, Eq. (60)](twolow-protocol.md). Leading cancellation in a symmetric transition is familiar, including the [Sommerfeld expansion, §13.4 around Eq. (13.23)](https://itp.uni-frankfurt.de/~gros/Vorlesungen/TD/13_Ideal_Fermi_gas.pdf#page=11). Neither supplies the wave response or the tail bound. No second-order rate is assumed.
* [Counterdiabatic driving for random-gap Landau–Zener transitions](https://doi.org/10.1088/1751-8121/ae2c28), [discussion after Eq. (2)](https://arxiv.org/pdf/2601.10659#page=4), considers averaging transition error for random two-state gaps. Here the gaps and labels come from shared hidden input fractions and symmetry must be shown for two actual meter outputs. Prior literature on uniform adiabatic errors and power-law crossings is in [84K](sharingpair-protocol.md). Selected manuscripts and notes only. No priority claim.

## Fixed checks

Use equal links, over all outputs. Compare $E q_i-p_i$, $E q_i q_j$ for distinct leaves, and the covariance of linear contrasts with the hard categorical answer. Test the product coefficients from the two-state profile without fitting them. Use 60/30/10 sweeps at durations 128, 512, 2048, with 50/25/15/10 held back at 512. Compare raw quadrature and a paired difference using the known ideal expectation as a numerical control only. Use nested randomized quadrature and independent reduced-profile step and range checks. Test a broken last link. Flag norm discrepancy above $10^{-9}$ and retain finite-size and sampling failures. Distinguish asymptotic results from numerical extrapolation. Include a threshold-free instrument score with bounded calibration uncertainty and a predeclared error rule.

## Search log

~~~text
categorical softmax continuous relaxation first order bias cancellation low temperature second moment p_i p_j Gumbel softmax expansion competitor asymptotics
site:arxiv.org Gumbel softmax approximation bias low temperature categorical second order mean near ties Concrete relaxation
site:arxiv.org Gumbel Softmax "bias" "temperature" second order categorical entropy maximum probability gradient estimator softmax expectation
multiclass label smoothing decision boundary low noise second order bias integral symmetric kernel margin pair probability density
site:arxiv.org Somme​rfeld expansion Fermi Dirac smoothed step cancellation boundary layer mean error symmetric transition
site:arxiv.org adiabatic quantum Landau Zener many body disorder small avoided crossings mean probabilities variance gaps ensemble scaling populations
"Sommerfeld expansion" first derivative second order Fermi Dirac distribution temperature function lecture notes integral equation
"bias" "Gumbel-Softmax" low-temperature second order bias expected relaxed categorical distribution approximation
site:arxiv.org "bias" "Gumbel-Softmax" O(τ2) Shekhovtsov gradient unbiased quadratic
site:arxiv.org metallic smearing occupation errors cold smearing Sommerfeld expansion finite temperature leading quadratic Gaussian convolution
"probability vector" "categorical" conditional variance law multinomial covariance Laplacian p_i p_j categorical sample calibration
site:arxiv.org normalized categorical "softmax" expected squared gradient variance Rao limit Gumbel softmax zero temperature 2025
~~~
