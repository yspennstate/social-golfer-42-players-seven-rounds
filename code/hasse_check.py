#!/usr/bin/env python3
"""Rational congruence test for a symmetric configuration ((q^2+q+2)_{q+1}).

If M is its (rational, invertible) incidence matrix, then MM^T = M I M^T is rationally
congruent to the identity form I_v.  In an orthogonal eigenbasis, MM^T = qI+J-P' is the
diagonal form
    v(q+1)^2 (once),   2(q+1) (s times),   2(q-1) i(i+1)  (i = 1, ..., s-1),
with v = q^2+q+2, s = v/2.  For each q not excluded by Theorem 1.3 we test whether this form
has square discriminant and trivial Hasse invariant at every prime, as I_v does.
"""
from math import isqrt


def factor(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def sqfree(n):
    r = 1
    for p, e in factor(n).items():
        if e % 2:
            r *= p
    return r


def split(a, p):
    k = 0
    while a % p == 0:
        a //= p
        k += 1
    return k, a


def legendre(u, p):
    return 1 if pow(u % p, (p - 1) // 2, p) == 1 else -1


def hilbert(a, b, p):
    """Hilbert symbol (a,b)_p for nonzero integers a, b and a prime p."""
    al, u = split(a, p)
    be, w = split(b, p)
    if p != 2:
        s = (-1) ** (al * be * ((p - 1) // 2))
        if be % 2:
            s *= legendre(u, p)
        if al % 2:
            s *= legendre(w, p)
        return s
    eps = lambda x: ((x - 1) // 2) % 2
    omg = lambda x: ((x * x - 1) // 8) % 2
    return (-1) ** ((eps(u) * eps(w) + al * omg(w) + be * omg(u)) % 2)


def primeset(n):
    """Primes dividing n to an odd power (the square-free part of n, as a set)."""
    return frozenset(p for p, e in factor(n).items() if e % 2)


def diagonal(q):
    v = q * q + q + 2
    s = v // 2
    return [primeset(v * (q + 1) ** 2)] + [primeset(2 * (q + 1))] * s + \
           [primeset(2 * (q - 1) * i * (i + 1)) for i in range(1, s)]


def congruent_to_identity(q):
    d = diagonal(q)
    count, pair = {}, {}
    for A in d:
        for r in A:
            count[r] = count.get(r, 0) + 1
        for r in A:
            for t in A:
                if r < t:
                    pair[(r, t)] = pair.get((r, t), 0) + 1
    if any(c % 2 for c in count.values()):      # discriminant not a square
        return False
    primes = sorted(count)
    for p in set(primes) | {2}:
        # Hasse invariant prod_{i<j} (a_i, a_j)_p, expanded by bilinearity of the Hilbert symbol
        h = 1
        for a, r in enumerate(primes):
            if (count[r] * (count[r] - 1) // 2) % 2:
                h *= hilbert(r, -1, p)                  # (r, r)_p = (r, -1)_p
            for t in primes[a + 1:]:
                if (count[r] * count[t] - pair.get((r, t), 0)) % 2:
                    h *= hilbert(r, t, p)
        if h != 1:
            return False
    return True


if __name__ == "__main__":
    sq = lambda n: isqrt(n) ** 2 == n
    cand = [q for q in range(2, 61) if sq(q - 1) or sq(q + 1)]
    print("q <= 60 passing Theorem 1.3:", cand)
    print("of these, failing rational congruence:", [q for q in cand if not congruent_to_identity(q)])
    print("q <= 60 failing Theorem 1.3 also fail the discriminant here:",
          all(not congruent_to_identity(q) for q in range(2, 61) if q not in cand))
