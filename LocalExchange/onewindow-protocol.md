# 71L · Can one pair of positive finite averages characterize the wave equation?

1 January 2027 UTC · [Source c0bca421](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c0bca42180e2ac5ed3eacc19ef634e1a693413e8) · [Plan](../RESEARCH_PLAN.md)

## Minimal claim and precedents

At **one fixed scale**, match a time-only and a space-only average at every spacetime center. Seek positive normalized weights of finite support, built from the [71K ball](pointwindow.md), whose match is equivalent to the scalar wave equation on tempered fields. Distinguish this from one sample or an inference from a finite observation region.

* [Asgeirsson and John as reviewed in (1.2) and refs. 2, 15](https://arxiv.org/pdf/2011.11330#page=2), [Differential Geometry and its Applications (2021)](https://doi.org/10.1016/j.difgeo.2021.101795), give equivalences with mean-value properties, here for ultrahyperbolic equations with two circular means for all centers and radii. This is established surrounding theory.
* [Tlas, theorem on p. 1](https://arxiv.org/pdf/2003.12364#page=1), [J. Approx. Theory (2022)](https://doi.org/10.1016/j.jat.2022.105742), constructs smooth compact nonnegative even bumps with monotone Fourier transform. [Grafakos and Teschl, Theorem 1.1](https://arxiv.org/pdf/1112.5469#page=1), [JFAA](https://doi.org/10.1007/s00041-012-9242-5), give the radial Fourier derivative recurrence relating dimensions n and n+2. Together with positive autocorrelation these offer conventional routes to such weights.
* Searches include single-radius mean-value theorems, spherical convolution, positive radial transforms, optical encircled energy and later dimension walks. No exhaustive citation search or priority claim. The useful target here is a specific positive pair made of simple ball projections, an exact converse even at multiple characteristic roots, and a finite alias control.

## Before computing

Draw two points in a four-ball with relative weight $1+x\cdot y$ and use their difference. Test both uniform and radial density proportional to $1-|x|^2$, mixing the two equally. Try bounding the derivative in squared frequency. Drop one component and look for flat derivatives that let polynomially growing waves pass. Compare direct sampled projections in time and space with the derived compact response at 0, 1, 3, 5, 8 and a held-out 12. Verify a factorized quadrature to $10^{-9}$, two random sample sizes within five standard errors plus $10^{-10}$, seed 71012. Include nearly invisible high-frequency failures.

One predeclared analogue uses the first two positive zeros of $J_2$ as dimensionless wave number and frequency. These are a broken control for the original chord response. Compare the new in-phase time-minus-space reading to zero. Reject equality below −.002 for 10,000 independent launches with Gaussian RMS difference noise .02 and absolute mean bias at most .0005 including losses. Require both risks below .001. Measure phase, amplitude, timing, masks and transfer losses independently. Keep all trials. This tests a deliberate alias in an engineered wave, not universal propagation by a single reading.

## Search log

~~~text
compactly supported positive radial kernels with strictly decreasing Fourier transform Euclidean ball Wendland Buhmann monotone Fourier dimension walks constructions
site:arxiv.org radial positive definite compact support monotone Fourier transform derivative dimension walk strict monotonicity Wendland kernel
"monotone Fourier transform" compactly supported positive kernel radial higher dimensions autocorrelation Euclidean positivity Wendland Askey
"strictly decreasing" "Fourier transform" "Wendland" compactly supported radial nonnegative kernel monotone spectral density theorem dimension 3
site:arxiv.org "strictly decreasing" "Fourier transform" compact support radial bumps positivity monotonicity convolution
"Bessel functions" Jν(x)^2+Jν+1(x)^2 monotone decreasing Sonin envelope normalized Bessel function positive characteristic function
"J_0^2" "J_1^2" decreasing Bessel energy function Fourier transform radial kernel disk autocorrelation optics encircled energy
"one radius" characterization wave equation equality of time and space mean value properties Asgeirsson Fourier cone single radius converse
"single radius" wave equation Asgeirsson mean value theorem converse fixed radius space time spherical mean wave operator two radii
"single radius theorem" "wave equation" means fixed radius Bessel functions Fourier spectrum Asgeirsson characterization PDE solutions
site:arxiv.org Asgeirsson wave equation fixed radii spectral synthesis one radius theorem compactly supported mean ultrahyperbolic equations
"bump functions with monotone Fourier transforms" positive radial dimension 3 Tlas theorem convolution derivative compact support
"strictly positive" "strictly decreasing" "radial Fourier transform" Wendland dimension higher d arxiv monotonic decreasing spectra
"dimension walk" radial derivative Fourier transform "monotone" dimension d+2 Wendland profile
site:arxiv.org "Bessel" "monotone" normalized Bessel energy Sonin Pólya positive definite autocorrelation Schoenberg
"Asgeirsson" theorem space time mean equality wave equation spherical means equal averages converse fixed radii distribution
"wave equation" "mean value" "spherical means" Asgeirsson converse single radius weighted means spectral characterization ultrahyperbolic
"wave equation" "two-radius" "spherical means" convolution Volchkov Asgeirsson one radius PDE
"monotone Fourier" "wave equation" mean value characterization compact support test function radial single scale Fourier multiplier
site:arxiv.org "Bump functions with monotone Fourier transforms" Tlas
"dimension" "derivative" radial Fourier transforms identity Grafakos Teschl theorem two dimensions Bessel distribution radial
"positive definite" "monotone" radial function Wendland derivative Fourier strictly monotonic dimension walk Tlas extension 2025
"encircled energy" Airy disk "1" "J_0" "J_1" Bessel DLMF encircled power optics formula
site:arxiv.org "On Fourier transforms of radial functions and distributions" Grafakos Teschl
site:arxiv.org "slicing of radial functions" dimension walk Fourier monotonicity 2025
site:arxiv.org "monotone Fourier transforms" radial compact support positive Tlas 2026
~~~
