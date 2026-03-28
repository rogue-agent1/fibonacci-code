#!/usr/bin/env python3
"""fibonacci_code - Fibonacci coding for positive integers."""
import argparse

def fibonacci_numbers(limit: int) -> list:
    fibs = [1, 2]
    while fibs[-1] < limit:
        fibs.append(fibs[-1] + fibs[-2])
    return fibs

def fib_encode(n: int) -> str:
    if n < 1: raise ValueError("Fibonacci coding requires positive integers")
    fibs = fibonacci_numbers(n + 1)
    bits = []
    remaining = n
    for f in reversed(fibs):
        if f <= remaining:
            bits.append("1")
            remaining -= f
        else:
            bits.append("0")
    code = "".join(reversed(bits)).lstrip("0")
    return code + "1"  # append terminating 1

def fib_decode(bits: str) -> int:
    fibs = fibonacci_numbers(10**9)
    total = 0
    for i, b in enumerate(bits[:-1]):  # skip terminating 1
        if b == "1":
            total += fibs[i]
    return total

def main():
    p = argparse.ArgumentParser(description="Fibonacci coding")
    p.add_argument("cmd", choices=["encode", "decode"])
    p.add_argument("values", nargs="+")
    args = p.parse_args()
    if args.cmd == "encode":
        for v in args.values:
            n = int(v)
            code = fib_encode(n)
            print(f"{n} -> {code} ({len(code)} bits)")
    else:
        for v in args.values:
            n = fib_decode(v)
            print(f"{v} -> {n}")

if __name__ == "__main__":
    main()
