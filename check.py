"""Independent arithmetic checks for the fivefold period. Python 3.9+, no packages.

All interval endpoints are rational. No floating-point values or special-function
libraries enter these tests. See README.md for the geometry and Abel's theorem.
"""
from fractions import Fraction as F
from math import comb, isqrt, lcm


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def multiply(p, q):
    """Multiply polynomials with coefficients in ascending order."""
    result = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            result[i + j] += a * b
    return result


def polynomial_check():
    square = multiply([1, -2, 2], [1, -2, 2]) + [0]
    norm = [c - 5 * d for c, d in zip([1, 0, 0, 0, 0, 4], square)]
    power = [4]
    for _ in range(5):
        power = multiply(power, [-1, 1])
    require(norm == power, "Wrong norm for the divisor witness")


def reduce_zeta(c, exponent=1):
    """Coordinates in 1, zeta, zeta^2, zeta^3 after zeta -> zeta^exponent."""
    v = [0] * 5
    for j, coeff in enumerate(c):
        v[(exponent * j) % 5] += coeff
    return tuple(t - v[4] for t in v[:4])


def cycle_check():
    # X-D = -5s, with -10 < -5s < 0.
    sums = [s for s in range(3) if -10 < -5 * s < 0]
    # X+D = sqrt(5)d, with 5 < sqrt(5)d < 15/2.
    # The upper bound forces d < 4. Squaring preserves order for d >= 0.
    differences = [d for d in range(5) if 100 < 20 * d * d < 225]
    require((sums, differences) == ([1], [3]), "Integer bounds failed")
    u, v = (sums[0] + differences[0]) // 2, (sums[0] - differences[0]) // 2
    c = (-2 * (u + v), u, v, v, u)
    require(sum(c) == 0, "Open chain")
    f = tuple(sum(c[:j + 1]) for j in range(4))
    require(f == (-2, 0, -1, -2), "Homology basis")
    require(tuple(multiply(f, [1, -1])) == c, "Generator conversion")
    x, minus_d = reduce_zeta(c), reduce_zeta(c, 2)
    require(x == (-4, 0, -3, -3), "First embedding")
    require(minus_d == (-1, 0, 3, 3), "Second embedding")
    require(reduce_zeta(c, -1) == x, "Conjugation")
    # In this basis phi = -zeta^2-zeta^3.
    require((2 * x[0], -2 * x[2]) == (-8, 6), "Real coefficients")
    print("Cycle P to infinity:", c)
    print("Cycle infinity to P:", tuple(-z for z in c))
    print("Multiplier of 2B for 5J:", x)


def constants(digits=45):
    """Enclose rho and sqrt(5) strictly between consecutive grid points."""
    scale = 10**digits
    a, b = 0, scale
    while b - a > 1:
        m = (a + b) // 2
        if 4 * m**5 < scale**5:
            a = m
        else:
            b = m
    c = isqrt(5 * scale**2)
    require(4 * a**5 < scale**5 < 4 * b**5, "rho bounds")
    require(c**2 < 5 * scale**2 < (c + 1)**2, "sqrt(5) bounds")
    return (F(a, scale), F(b, scale)), (F(c, scale), F(c + 1, scale))


def tails(s, terms=44):
    # x = t^(-2) gives the integral of t^(4-2s) / sqrt(1+t^10/4).
    # The binomial expansion alternates with decreasing term magnitudes.
    def partial(n):
        return sum(F((-1)**k * comb(2*k, k), 16**k * (10*k + 5 - 2*s))
                   for k in range(n))
    require(terms % 2 == 0, "Need an even truncation")
    return partial(terms), partial(terms + 1)


def branch_integrals(rho, root, terms=205):
    # Set t = rho*(1-v^2), w = v^2. Then
    # B_s = 2*rho^s/sqrt(5) * integral_0^1 (1-w)^(s-1) / sqrt(1-z) dv,
    # z = 1 - sum((1-w)^j for j=0,...,4)/5 = (10w-10w^2+5w^3-w^4)/5.
    # On [0,1], 0 <= z <= 4/5. All binomial coefficients of (1-z)^(-1/2)
    # are between 0 and 1, so the omitted terms total at most 5*(4/5)^N.
    poly = [0, 10, -10, 5, -1]
    denom = lcm(*range(1, 8 * terms + 4, 2))
    weights = [denom // (2*j + 1) for j in range(4*terms + 2)]
    acc = [F(0), F(0)]
    power = [1]
    for k in range(terms):
        coeff = F(comb(2*k, k), denom * 20**k)
        i0 = sum(a * weights[j] for j, a in enumerate(power))
        i1 = sum(a * weights[j + 1] for j, a in enumerate(power))
        acc[0] += coeff * i0
        acc[1] += coeff * (i0 - i1)
        power = multiply(power, poly)
    error = 5 * F(4, 5)**terms
    return [(2 * rho[0]**s * t / root[1],
             2 * rho[1]**s * (t + error) / root[0])
            for s, t in enumerate(acc, 1)]


def grid_interval(bounds, places=16):
    lo, hi = bounds
    k = 10**places
    left = lo.numerator * k // lo.denominator
    right = -(-hi.numerator * k // hi.denominator)

    def fmt(n):
        return f"{n // k}.{n % k:0{places}d}"
    return f"({fmt(left)}, {fmt(right)})"


def integral_check():
    rho, root = constants()
    b1, b2 = branch_integrals(rho, root)
    j1, j2 = tails(1), tails(2)
    for s, (b, j) in enumerate(((b1, j1), (b2, j2)), 1):
        # Directly bound the two ratios from the integrals, with positive denominators.
        q = 5 * j[0] / (2 * b[1]), 5 * j[1] / (2 * b[0])
        predicted = tuple((3 * r + (-5 if s == 1 else 5)) / 2 for r in root)
        require(0 < q[1] - q[0] < F(1, 10**17), "Enclosure too wide")
        require(q[0] < predicted[0] < predicted[1] < q[1], "Disjoint predictions")
        print(f"B{s} in {grid_interval(b)}   J{s} in {grid_interval(j)}")
        print(f"5J{s}/(2B{s}) in {grid_interval(q)}")
    require(j1[1] < F(1, 3) and j2[1] < 1 and b2[0] > F(1, 4), "Coarse bounds")


if __name__ == "__main__":
    polynomial_check()
    cycle_check()
    integral_check()
    print("All arithmetic checks passed.")
