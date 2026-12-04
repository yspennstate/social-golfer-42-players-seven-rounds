#!/usr/bin/env python3
"""Recompute the determinant condition of Theorem 1.3 for every q used in the paper.

A symmetric configuration ((q^2+q+2)_{q+1}) has an incidence matrix M with
    (det M)^2 = (q+1)^2 (q-1)^(s-1) (q+1)^s,   s = (q^2+q+2)/2.
It can exist only if this number is a perfect square. A value of q is
"excluded" when it is not. For q >= 6, excluded q admit no schedule of q+1
rounds on q(q-1) players in q groups of size q-1 (Theorem 1.2).
"""
from math import isqrt


def is_square(n):
    return n >= 0 and isqrt(n) ** 2 == n


def det_squared(q):
    s = (q * q + q + 2) // 2
    return (q + 1) ** 2 * (q - 1) ** (s - 1) * (q + 1) ** s


def exponent_test(q):
    """Same test via exponents: odd s needs q+1 square, even s needs q-1 square."""
    s = (q * q + q + 2) // 2
    return is_square(q + 1) if s % 2 else is_square(q - 1)


def excluded(q, direct=True):
    ok = is_square(det_squared(q)) if direct else exponent_test(q)
    # Both forms must agree with the equivalent form of Theorem 1.3.
    assert ok == exponent_test(q) == (is_square(q - 1) or is_square(q + 1)), q
    return not ok


def is_prime_power(n):
    if n < 2:
        return False
    p = 2
    while p * p <= n:
        if n % p == 0:
            while n % p == 0:
                n //= p
            return n == 1
        p += 1
    return True


def main():
    print("Table 1 (6 <= q <= 20): q, s, required square, excluded")
    for q in range(6, 21):
        s = (q * q + q + 2) // 2
        need = ("q+1", q + 1) if s % 2 else ("q-1", q - 1)
        print(f"  q={q:2d}  s={s:3d}  {need[0]}={need[1]:2d}  excluded={excluded(q)}")

    small = range(6, 51)
    print("Excluded q, 6 <= q <= 50:", [q for q in small if excluded(q)])
    print("Not excluded q, 6 <= q <= 50:", [q for q in small if not excluded(q)])

    pp = [q for q in range(6, 1001) if is_prime_power(q)]
    # q up to 1000: the direct determinant has ~10^6 digits, so use the exponent test.
    print("Excluded prime powers, 6 <= q <= 50:",
          [q for q in pp if q <= 50 and excluded(q)])
    print("Prime powers 6 <= q <= 1000 NOT excluded:",
          [q for q in pp if not excluded(q, direct=False)])

    sevens = [7 ** e for e in range(1, 21)]
    print("Powers 7^e, 1 <= e <= 20, all excluded:",
          all(excluded(q, direct=(q <= 7 ** 2)) for q in sevens))
    print("q = 7 (42 players, groups of 6): excluded =", excluded(7),
          "; det(M)^2 for the (58_8) has square-free part",
          "2" if not is_square(det_squared(7)) and is_square(det_squared(7) // 2) else "?")


if __name__ == "__main__":
    main()
