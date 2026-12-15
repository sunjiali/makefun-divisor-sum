# Divisor Sum (sigma) for 62-bit integers

`main.py` reads N (1..128) and N integers X (2 <= X < 2^62) from the
`.in` file in `$MAKEFUN_INPUT_DIR` (default `/input`) and writes sigma(X),
the sum of all positive divisors of X, one per line to the matching
`.out` file in `$MAKEFUN_OUTPUT_DIR` (default `/output`).

Method: trial division by primes below 1000, deterministic Miller-Rabin
for 64-bit integers (known 7-base set), Pollard-Brent factorization with
batched gcd, sigma from the prime factorization. Repeated inputs are
cached. Standard library only.
