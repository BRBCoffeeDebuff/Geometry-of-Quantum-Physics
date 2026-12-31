# 59D · Does a third path change the cheapest measurement?

31 December 2026 UTC · [Source 7f4fef6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7f4fef69896277a0b1eb1fe72a0934b16069ca43) · [Plan](../RESEARCH_PLAN.md)

## Question

For a uniform pure input on $m$ paths and a common surviving fraction $C$ of every pair coherence, compare the minimum sum of expected squared changes in the path shares with a sudden whole-path reveal. Require positive diagonal observations with all outcomes included, a fair update, and matched recording height for each path. Can an optimal instrument operate at every point of a prescribed decay? Compare with the exact grouping premise of [34Y](../RayGeometry/jumps-proof.md) and the binary result in [59C](biasedjump-proof.md).

## Prior art

- [Sakai & Iwata, preprint, Theorem 1, Eqs. 244–246](https://arxiv.org/pdf/1605.00019#page=22) characterize the sharp range of one probability norm given another. Orders one half and two give the fixed-vector comparison behind this question. Their [ISIT 2017 paper](https://doi.org/10.1109/ISIT.2017.8007075) and [extended manuscript, Theorems 2–4](https://arxiv.org/pdf/1702.00014#page=22) treat related conditional entropy bounds. Our objective averages the **square** of the order-two norm. Treat norm extremality as prior mathematics.
- [Johnston, Lovitz, Russo & Sikora, preprint, Proposition 10, Lemma 11 and Eq. 23](https://arxiv.org/pdf/2609.17411#page=7) give the equal-overlap Gram matrix decomposition into subsets of size $k$ at $C=(k-1)/(m-1)$. This is precisely the list probe at the knots. It follows the [2025 Quantum paper](https://doi.org/10.22331/q-2025-02-04-1622) on excluding one state. [Sun, Bergou & Hillery, PRA 2002, §I](https://doi.org/10.1103/PhysRevA.66.032315) distinguish predetermined subsets. Treat the subset construction as known.
- Our comparison concerns the average physical cost between those knots, the equality law and consistency across time and regrouping. Searched indexed work and available manuscripts, including later extensions to list identification. This does not establish priority.

## Controls before proof

Use positive diagonal operators or ordinary conditioning on one of $m$ classical alternatives. Include the cost of a separate physical display only under [59A](jumpcost-proof.md). Test balanced two and three paths, hold out four and eight. Compare direct matrix evolution, an optimization over arbitrary posterior laws on finite grids and the claimed bound. Check each pair and the full record, a negative control under merging paths and the zero and full overlap limits. Tolerance $10^{-9}$ on finite identities. Test the standard curve at half visibility and at unspecialized noninteger settings.

## Queries

~~~text
1 site:arxiv.org q-ary symmetric channel Bhattacharyya parameter extremal posterior purity collision probability Renyi entropy sharp bounds Sakai Iwata joint range
2 site:arxiv.org maximum collision entropy given Renyi 1/2 optimal probability distributions Harremoes Topsoe Sakai lower bound conditional Renyi entropy norm convex hull
3 site:arxiv.org conditional Renyi entropy lower bound collision probability given conditional entropy half Sibson extremal subset channel list decoding probability uniform subset
4 site:arxiv.org equiangular quantum states optimal unambiguous state exclusion subset discrimination symmetric k exclusion antidistinguishability overlap three state
5 site:arxiv.org symmetric quantum channel unravelings purity weak measurement dephasing least purity monitored qutrit projective jump quantum trajectories minimizing variance
6 site:arxiv.org quantum list discrimination equidistant states unambiguous state elimination subsets equiangular simplex overlap optimum k paths
7 site:arxiv.org conditional guessing probability purity maximum fidelity Rényi entropy lower upper tight concave envelope 2025 2026 generalized errors
8 site:arxiv.org quantum state exclusion conclusive exclusion pure states k-antidistinguishability symmetric states equal overlap k-incoherent distinguishability 2025 2026
9 site:arxiv.org equiangular quantum states perfect state exclusion nonnegative K incoherent matrix symmetric antidistinguishability explicit conditions
10 site:arxiv.org quantum measurement purity collision coherence 'l1' pure states lower bound coherence sum of squares participation ratio sharp constants
~~~
