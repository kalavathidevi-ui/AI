#!/usr/bin/env python3
"""Print Fibonacci series up to a given number of terms.

The script prompts the user for the number of terms (positive integer) and
prints the series on a single line separated by spaces.
"""

def fibonacci_series(n: int):
    """Return a list containing the first ``n`` Fibonacci numbers.

    The sequence starts with 0, 1, 1, 2, 3, ...
    """
    if n <= 0:
        return []
    series = [0]
    if n == 1:
        return series
    series.append(1)
    while len(series) < n:
        series.append(series[-1] + series[-2])
    return series

def main():
    try:
        terms = int(input("Enter the number of terms to display: "))
        if terms < 0:
            raise ValueError
    except ValueError:
        print("Please enter a non‑negative integer.")
        return
    series = fibonacci_series(terms)
    print("Fibonacci series:", " ".join(map(str, series)))

if __name__ == "__main__":
    main()
