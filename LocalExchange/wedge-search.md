# 80R · Design search record

[Reader note](wedge.md) · [Pre-computation screen](wedge-protocol.md) · [Final search and exact checker](wedge.py)

Every number below is an exploratory margin **before** conversion to a binary reward or multiplication by the branch rate. Groups differ in normalization. Positive floating point margins require an independent certificate. Zero only records a failure to separate within the family searched. This was an offline design exercise, with no measured data and no selection among laboratory trials.

| Family | Solved designs | Positive preliminary margins |
|---|---:|---:|
| 1 | 15 | 0 |
| 2 | 8 | 3 |
| 3 | 30 | 5 |
| 4 | 36 | 2 |
| 5 | 4 | 4 |

Parameters are listed in outer-to-inner iteration order. The score uses half the sum of indicators $X>t\pm sY$ at each pair and vertical indicators $Y>y$. Values of $r$ denote the slopes in $X>D+rY$ used on the right. Results in group 1 came from printed output at six decimal places.

1. Single cutoff $D=.1$, $r=1,1.5,2,3,4$. For each use three designs. First $s=0,1,r$ without duplicates, $t=-1,0,.2,.5,1,2$. Second $s=0,.5,1,1.5,2,3$, $t=-2,-1,-.5,0,.2,.5,1,2$. Third add $s=5$ and $t=-3,3,5$. All use $y=.2,.5,1,2$. Margin is the largest inferred wedge mass minus its tail ceiling.
2. Multiple cutoffs with $D=0,.1$ and $N=4,6,8,10,12$. Use $s=\tan(j\pi/(2N))$ rounded to three decimals for $0\le j<N$, positive slopes also as $r$, $2N+1$ equally spaced $t$ from $-2$ to 2 and $y=.25,.5,\ldots,2$. No branch exists at $D=0$. Stopped this expensive exploratory scan after $N=8$ at $.1$ when a rational design had succeeded. Unfinished configurations are not results.
3. $D=.12,0$, $N=3,4,5,6,7$, three slope lists of consecutive integers 0 through 3, half steps 0 through 3 and integers 0 through 6. Use $t=D+.36i$ for $-N\le i\le N$, $y=.36j$ for $1\le j\le N$. This and the later families use $r=1,1.5,2,2.5,3,4,6,8$.
4. $D=.10,.04,.15$, three slope lists $(0,1,2,4,8)$, $(0,1,2,3,4,6)$, $(0,.5,1,2,3,4,6,8)$, then $N=3,5$ and $h=.4,.8$. Use $t=D+hi$ for $-N\le i\le N$, $y=hj/2$ for $1\le j\le2N$.
5. Final four comparisons in the optional discovery routine. Use the last slope list in group 4 and $(D,N,h)=(.04,5,.4),(.07,5,.4),(.08,6,.4),(.10,6,.3)$. Chose the last for its higher branch probability and largest approximate normalized margin times $D$. The exact coefficient check replaces the fitted intercept. No global optimality claim.

## Preliminary margins in iteration order

~~~text
Group 1
-0.183278 -0.151198 -0.145198 -0.081413 -0.081413 -0.069232 -0.041029 -0.041029 -0.039706 -0.014038 -0.014038 -0.014038 -0.006254 -0.006254 -0.006254

Group 2
0 0 0.0028813401 0.005488297 0.0081628521 0 0 0

Group 3
0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.0015292855 0 0 0.0022144549 0 0 0.0025160405 0 0.00024321037 0.0030002764

Group 4
0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.00046615699 0 0 0 0.0019508813 0 0 0 0 0 0 0 0 0 0 0 0 0

Group 5
0.0019508813 0.00069248072 0.00067469515 0.0010476645
~~~
