# Forty-two social golfers cannot play eight rounds in groups of six

Yitzchak Shmalo, December 2026.

DOI: https://doi.org/10.5281/zenodo.24849980

In the social golfer problem, W(g,p) is the largest number of rounds in which gp players can be split into g groups of
p players, with no two players in a common group twice. The tables of Witt-Doerring and of Miller, Valkov and Abel
record 7 <= W(7,6) <= 8. The paper proves W(7,6) = 7: forty-two players can play seven rounds in groups of six, but not
eight. It also proves W(6,5) = 6. The proof is a general equivalence. For q >= 6, there are q+1 rounds on q(q-1)
players in q groups of size q-1 if and only if there is a symmetric configuration ((q^2+q+2)_{q+1}), that is, one of
deficiency one. The forward direction uses the theorem of Cameron, Goethals, Seidel and Shult on graphs with least
eigenvalue -2. A classical determinant argument shows that such a configuration exists only if q-1 or q+1 is a perfect
square. Hence W(q,q-1) = q for every prime power q >= 6 for which neither q-1 nor q+1 is a square. This includes every
power of 7.

## Files

- `main.tex`, `main.pdf`: the paper.
- `code/determinant_condition.py`, `code/hasse_check.py`: the determinant condition and the list of excluded q; see
  `code/README.md`. Python 3.

## License

Text: CC BY 4.0. Code: MIT.
