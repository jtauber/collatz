# Numerical checks for the interval bounds

Run these commands from this directory using Python 3.11 or later. They use the standard library, one process at a time. The matching .txt files record standard output. The second program imports the first, so keep them together.

```sh
python3 -B finite_cover.py
python3 -B finite_cover_check.py
python3 -B crossing_audit.py
python3 -B carry_spectrum_audit.py
python3 -B effective_boundary_audit.py
python3 -B four_piece_audit.py --full
python3 -B restart_clocks.py
```

| Parts | Scope |
|---|---|
| I | Integer cover profiles and halving counts. The second calculation checks all sizes through 512. |
| II–V | Atom, smoothing and ballot constants, crossing budgets, small instances and the switch in the window formula. |
| VI | Radical and digit inequalities, finite carry identities, changes of measure and linear clocks. |
| VIII | Sampling identities, two count tests and restart constants. |
| IX §§1–3 | Binary and ternary fourth moments for the local rows, finite cut identities, exponent budgets. The full option includes the longer local calculation. |
| IX §4 | Fraction arithmetic for the shortened deadlines, including both integer rounding costs. |

The Part IX computation uses the stated depth-25 ternary bound from 448 (26) only for the final row. It does not recompute that value. These tests do not establish the external estimates, the analytic arguments or the asymptotics. SHA256SUMS covers this file, the programs and all seven transcripts.
