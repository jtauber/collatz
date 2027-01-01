# Checks for Approximating Collatz survivor histories by choosing the terminal height

Run from the supplement directory with Python 3.9 or later, the standard library and assertions enabled. Keep windows.py with constants.py. No external data or compilation is needed.

~~~sh
shasum -a 256 -c SHA256SUMS
python3 -B bridges.py | diff -u bridges.txt -
python3 -B constants.py | diff -u constants.txt -
python3 -B windows.py | diff -u windows.txt -
python3 -B wide.py | diff -u wide.txt -
~~~

| Program | Scope |
|---|---|
| bridges.py | Counts surviving paths and enumerates possible sets of terminal heights for a uniform target. The minimum band counts through horizon ten use exact rational elimination. The pinned bridge probabilities are rational. Weighted comparisons and displayed distances use floating point. |
| constants.py | Solves the equations for optimal roots in Part V. Checks the integral on the radius scale. Uses the monic Laguerre recurrence and interlacing for the simultaneous constants. |
| windows.py | Solves the one-band endpoint equation by bisection and checks the result by numerical integration. |
| wide.py | Uses decimal arithmetic at 78 digits of working precision to compare the second and third difference quotients with the predicted coefficients in Part VI (6) and (7). |

These are finite examples and numerical checks. The analytic proofs use no numerically estimated coefficients. The prefix comparison uses the same prefix length at horizons r and 2r and reports the total variation multiplied by 2r/j. The last column uses the cutoff at one rescaled unit of terminal height.
