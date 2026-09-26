# Írd meg a prímszitát úgy, hogy a páros számok (a 2 kivételével) be se kerüljenek a táblába!
def primes_up_to_n_without_even(n):
    if n < 3:
        return []
    
    partial_numbers = [i for i in range(3, n) if i % 2 != 0]
    numbers = [2] + partial_numbers
    p = 3
    
    while p * p <= n:
        for number in range(p * 2, n, p):
            if number in numbers: numbers.remove(number)
        p += 1
        while p not in numbers and p * p <= n:
            p += 1
    
    return numbers

assert primes_up_to_n_without_even(2) == [], 'primes_up_to_n_without_even(2) eredménye hibás'
assert primes_up_to_n_without_even(3) == [2], 'primes_up_to_n_without_even(3) eredménye hibás'
assert primes_up_to_n_without_even(6) == [2, 3, 5], 'primes_up_to_n_without_even(6) eredménye hibás'
assert primes_up_to_n_without_even(10) == [2, 3, 5, 7], 'primes_up_to_n_without_even(10) eredménye hibás'
assert primes_up_to_n_without_even(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29], 'primes_up_to_n_without_even(30) eredménye hibás'
assert primes_up_to_n_without_even(100) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97], 'primes_up_to_n_without_even(100) eredménye hibás'

import sympy
assert primes_up_to_n_without_even(5000) == list(sympy.primerange(2, 5000)), 'eltérés a sympy.primerange-től'
print("OK!")