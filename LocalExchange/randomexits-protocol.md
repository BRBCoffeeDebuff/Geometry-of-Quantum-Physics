# 83Z · Can four randomized energy totals test one action across colors without a model of detector silence?

2 January 2027 UTC · [Source 78304011](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/78304011b6113e30ac94e78a2d9caec2d9c406eb) · [Plan](../RESEARCH_PLAN.md)

## Prior work and what remains

[35Q](../OutcomeGeometry/quiet-proof.md) already derives a rule for quiet filters from serial and parallel composition and gives failures. Conservation alone is insufficient. [83Y](shiftedcolors.md) still assumes a power response at each frequency. Replace this input by an intervention. Randomly direct each resolved frequency and path cell as a whole to one of a few additive meters, independently of its contents. Can the resulting sums reveal a positive loss for variation of action across occupied cells, without independently observing the cell energies? Separate finite-cell statements from claims about elementary excitations.

* [73T](threeenergies.md) and its [screen](threeenergies-protocol.md) give a triangle of three readings for **one frequency**, via [Kallenberg 1973](https://doi.org/10.1007/BF00736005) and equal-cell refinement. [35K](../OutcomeGeometry/refine-proof.md) uses exact silence and exchangeability. [35J](../OutcomeGeometry/portion-proof.md) uses independent packet routing. Here randomize the routing of already resolved cells, without assuming exchangeability or a distribution for the cell contents.
* Ganguly [§2.1](https://www.cse.iitk.ac.in/users/sganguly/Random04.pdf#page=3) uses independent roots of unity to estimate a power sum. [Böhm and Zech, Eq. 19 and appendix](https://arxiv.org/pdf/1309.1287#page=6), [NIM A](https://doi.org/10.1016/j.nima.2014.02.021), give the weight inequality underlying the equality case. [Charge fluctuations and third cumulants](https://arxiv.org/pdf/cond-mat/0202149#page=2), [EPJ B](https://doi.org/10.1140/epjb/e2002-00170-5), concern counting statistics. These moment methods are existing work. Check a real routing law with frequency-dependent second and third moments in **one** setting, a finite test for a calibrated common action and the best fit if unknown.
* Searches covered bolometry, charge, random projections, weighted event statistics and later applications. Used prior screens for citation links and checked selected full texts, with some reports available only as abstracts or course notes. No priority claim.

## Before computing

Index frequency by $x\ge1$ and assign the whole energy of each known input cell to one of four meters with coefficients $-1,0,1,2$. Seek mean zero, second moment $1/x$ and third $1/x^2$ in the routing coefficient. Use the real signed sum $Z$, total $H$, and weight $1/\max(1,H)^3$. Compare single units at $x=1,2$ with equal probability to two equal halves in separately routed spatial cells at the same color. Read energies in units making the reference action 1. Preselect a two-sided 1% test for that action with 300,000 independent launches and .005 score bias allowance. Compute the fitted action separately. Hold out a broadband unequal case with changing totals and include empty launches.

Check exhaustive allocations against the conditional polynomial to $10^{-10}$, sampled data within six standard errors and band and subdivision errors separately. Try common switch choices, merged cells, more than one quantum per cell, a continuous wave with the same energy histogram, and a color calibration error. Derive the effect of finite collisions. Compare with ordinary optical measurements for the same routing, including unresolved paths.

## Search log

~~~text
photon energy measurement wavelength independent quantum efficiency spectral filter beam splitter third cumulant shot noise Planck constant broadband excess noise partition energy action
real random projections unbiased third moment sketch frequency dependent probability weighted moment estimator F3 AGMS roots of unity mixed power sums
compound Poisson random measure cumulant inequality energy weighted third second moments event weights Planck energy frequency photon shot noise
exchangeable random measure Kallenberg interchangeable increments marked iid independent allocation symmetric random measures random split frequencies spectral energy diffuse jumps
four port beam splitter spectral shaping frequency dependent photon number partition shot noise third cumulant broadband calorimeter spectroscopy energy per photon
frequency dependent splitting probability third moment "action" photon shot noise broadband energy quantization four detectors power moments cubic
site:arxiv.org broadband bolometric noise photon counting absorber thermal third cumulants frequency shot noise
site:arxiv.org "interchangeable" symmetric random measures representation Kallenberg uniforms random masses
site:arxiv.org "weighted Poisson events" moments weighted distribution cumulants Bohm Zech compound
site:arxiv.org "frequency moments" third unbiased estimator F3 real valued random sketch cube roots Unity
site:arxiv.org conditional moments two weight detectors photon quantum shot noise beam splitter frequency resolving optical energy photon calorimeter spectral measurement independence unknown photon energy Planck constant
"third moment" shot noise "beam splitter" effective charge fractional cumulants quantum Hall conditional partitioning electron charge
"third frequency moment" "unbiased" cube roots estimator AMS Ganguly sketches weighted composite randomized sums
"third moment" CountSketch random coefficients asymmetric random variables unbiased F3 signed projections third real moments statistics one projection
"frequency moments" "third" unbiased estimate signed random projections weighted inner product linear sketch F2 F3 randomized hashes
~~~
