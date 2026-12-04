# Code for "Forty-two social golfers cannot play eight rounds in groups of six"

Repository: https://github.com/yspennstate/social-golfer-42-players-seven-rounds

`determinant_condition.py` recomputes the determinant condition of Theorem 1.3 for every q that occurs
in the paper: Table 1 (6 <= q <= 20), all q with 6 <= q <= 50, the prime powers 6 <= q <= 1000, and the
powers 7^e for 1 <= e <= 20. For each q it checks whether (q+1)^2 (q-1)^(s-1) (q+1)^s, with
s = (q^2+q+2)/2, is a perfect square, and confirms that this is the same as "q-1 or q+1 is a perfect
square". It prints the excluded values of q.

Run it with Python 3 (no packages needed):

    python3 determinant_condition.py

`hasse_check.py` (Remark 6.2) computes, for each q <= 60 not excluded by Theorem 1.3, the discriminant and the
Hasse invariants at all primes of the diagonal form of MM^T. It confirms that rational congruence to the identity
excludes no further q in that range. It runs in about a minute with Python 3.
