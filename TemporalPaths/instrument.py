"""Example counts for the four-switch experiment. No observed values."""
import csv
import math
from pathlib import Path

N, alpha, eps = 2500, .01, .025
visibility, efficiency, dark = .94, .8, 1e-5
numbers = [.03, .96, .01]


def generating_function(x):
    return sum(p * x**n for n, p in enumerate(numbers))


def records(x, y):
    plus = (1 + (-1)**(x+y)*visibility) / 2
    a, b = plus*efficiency, (1-plus)*efficiency
    no_plus = (1-dark)*generating_function(1-a)
    no_minus = (1-dark)*generating_function(1-b)
    none = (1-dark)**2*generating_function(1-a-b)
    return none, no_minus-none, no_plus-none, 1-no_plus-no_minus+none


def main():
    radius = math.sqrt(math.log(1/alpha)/(2*N))
    print("sampling radius", radius, "threshold above null", eps + radius)
    with Path(__file__).with_name("counts.csv").open("w") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["x", "y", "none", "plus", "minus", "both", "hidden_excess", "first_excess"])
        for x in range(2):
            for y in range(2):
                r = records(x, y)
                assert min(r) >= 0 and abs(sum(r)-1) < 1e-14
                win = r[1+(x ^ y)]
                scores = [win + .5*r[0] - .75, win - .75*(1-r[0])]
                assert min(scores) - eps > eps + 2*radius
                w.writerow([x, y, *r, *scores])


if __name__ == "__main__":
    main()
