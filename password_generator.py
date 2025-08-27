#!/usr/bin/env python3
"""
Password Generator (Beginner-Friendly, Secure)
- Uses Python's `secrets` for cryptographic randomness.
- CLI flags let you customize length, character sets, ambiguous characters, and count.
"""
from __future__ import annotations

import argparse
import secrets
import string
import sys

AMBIGUOUS = set("O0oIl1|`~\"'")
DEFAULT_SYMBOLS = "!@#$%^&*()-_=+[]{};:,.?/"

def build_charset(use_lower: bool, use_upper: bool, use_digits: bool, use_symbols: bool, exclude_ambiguous: bool) -> list[str]:
    pools = []
    if use_lower:
        lower = set(string.ascii_lowercase)
        pools.append(sorted(lower - AMBIGUOUS if exclude_ambiguous else lower))
    if use_upper:
        upper = set(string.ascii_uppercase)
        pools.append(sorted(upper - AMBIGUOUS if exclude_ambiguous else upper))
    if use_digits:
        digits = set(string.digits)
        pools.append(sorted(digits - AMBIGUOUS if exclude_ambiguous else digits))
    if use_symbols:
        symbols = set(DEFAULT_SYMBOLS)
        pools.append(sorted(symbols - AMBIGUOUS if exclude_ambiguous else symbols))
    return pools

def generate_password(length: int = 12,
                      use_lower: bool = True,
                      use_upper: bool = True,
                      use_digits: bool = True,
                      use_symbols: bool = True,
                      exclude_ambiguous: bool = True) -> str:
    """
    Generate a password ensuring at least one character from each selected pool.
    """
    pools = build_charset(use_lower, use_upper, use_digits, use_symbols, exclude_ambiguous)
    if not pools:
        raise ValueError("No character sets selected. Enable at least one of: lower, upper, digits, symbols.")
    if length < len(pools):
        raise ValueError(f"Length {length} is too short for the selected character sets ({len(pools)}). Increase length.")

    # Ensure at least one char from each selected pool
    password_chars = [secrets.choice(pool) for pool in pools]

    # Build a combined pool for the remaining characters
    combined = [c for pool in pools for c in pool]
    while len(password_chars) < length:
        password_chars.append(secrets.choice(combined))

    # Shuffle securely
    for i in range(len(password_chars) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        password_chars[i], password_chars[j] = password_chars[j], password_chars[i]

    return "".join(password_chars)

def parse_args(argv: list[str]) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Secure Password Generator (uses secrets)")
    p.add_argument("-l", "--length", type=int, default=12, help="Password length (default: 12)")
    p.add_argument("-n", "--count", type=int, default=1, help="Number of passwords to generate (default: 1)")

    # Feature toggles (on by default)
    p.add_argument("--no-lower", action="store_true", help="Exclude lowercase letters")
    p.add_argument("--no-upper", action="store_true", help="Exclude uppercase letters")
    p.add_argument("--no-digits", action="store_true", help="Exclude digits")
    p.add_argument("--no-symbols", action="store_true", help="Exclude symbols")

    p.add_argument("--include-ambiguous", action="store_true",
                   help="Include ambiguous characters like O, 0, l, 1, |, ` (excluded by default)")

    return p.parse_args(argv)

def main(argv: list[str]) -> int:
    args = parse_args(argv)

    use_lower  = not args.no_lower
    use_upper  = not args.no_upper
    use_digits = not args.no_digits
    use_symbols= not args.no_symbols
    exclude_ambiguous = not args.include_ambiguous

    try:
        for _ in range(args.count):
            print(generate_password(length=args.length,
                                    use_lower=use_lower,
                                    use_upper=use_upper,
                                    use_digits=use_digits,
                                    use_symbols=use_symbols,
                                    exclude_ambiguous=exclude_ambiguous))
        return 0
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
