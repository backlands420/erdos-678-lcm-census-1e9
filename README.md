# Erdős #678 — census of lcm-interval inversions, extended from m <= 20000 to m <= 10^9

M(n,k) = lcm(n+1,...,n+k). Problem #678 asks (in the form used here) whether there are infinitely many m >= n+k with M(n,k) > M(m,k+1). The answer is yes (Cambie, arXiv:2410.09138); this repository does not reprove that. It extends a finite census published on 26 Dec 2026 (David Balsa, m <= 20000, k = 3..30).

## Quantity
For each k = 3..30 and bound N: count(k,N) = number of n >= 0 for which some m with n+k <= m <= N has M(n,k) > M(m,k+1); plus the smallest such n, a witness m for it, and the largest such n. (`data/results_N1e9.csv`, N = 10^9; also N = 10^6.) The N = 20000 table of the earlier submission is reproduced exactly by the same program.

Examples at N = 10^9: k = 3,4,5,6: 0 (no n with any m <= 10^9); k = 7: 18 (unchanged since N = 300); k = 13: 9,762 (4,287 at 20000), largest n = 358176; k = 30: 324,948,122. The k = 3..6 zeros hold up to m <= 10^9 only; the known results do not say they are zero for all m.

## Method (src/c678.c, ~35 min on 1 core for N = 10^9)
Downward sweep over x = N..0 with a ring buffer of log lcm(x+1..x+j), j <= 31, from the primes <= 29 (the only primes that can divide two of 31 consecutive numbers more than once); running minimum over m of log M(m,k+1); comparison in long double with a tie margin of 1e-12 (no ties occurred at either N: `ties=0`, so no pair needed an exact recheck).

## Verification
- `src/verify_exact_python.py`: independent program, exact big-integer math.lcm, no logarithms. For N = 10^6 all 28 rows (count, first n, last n) are identical to the C output (`data/verify_exact_N1e6.csv`, 0 differences).
- `src/verify_top_window.py` and an equivalent scan of the top end at N = 10^9: for k = 23..30 the largest n found in exact arithmetic equals the last_n of the C table (8/8).
- The full counts at N = 10^9 were NOT recomputed independently (too slow in Python); they rest on the C program, which was exact-checked at N = 10^6 and at the top window. No Lean, no human referee.

## Second check before publishing
A second Claude session wrote review/check2_678.py (exact big-integer lcm, no logarithms, no shared code):
- `python check2_678.py top data/results_N1e9.csv 20000`: for k = 23..30 it scans the top 20000 values below 10^9 and finds, for each k, the largest n with a witness m <= 10^9. That n equals last_n of the table in all 8 cases, and the script prints the witness m (e.g. k = 23: n = 999996816, m = 999997150).
- `python check2_678.py census data/results_N1e6.csv 3 7 13 30`: the full exact census to N = 10^6 for k = 3, 7, 13 and 30 matches count, first n and last n.
The full counts at N = 10^9, the zeros for k = 3..6 up to 10^9, and last_n for k <= 22 at 10^9 still rest on the C program only. David Balsa's submission on this site (m24exx, m <= 20000) is the previous table.
