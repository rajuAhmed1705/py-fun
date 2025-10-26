"""Calculator component used by `src.main`.

Enhanced to support:
- multilingual single-digit words (English, German, Spanish, Russian Cyrillic)
- Chinese single-character numerals
- Roman numerals (I, V, X, etc.)
- basic arithmetic (add, sub, mul, div)
- factorization of integers

This module provides a single exported class: `Calculator`.
"""
from typing import List, Union
import re
import math

Number = Union[int, float]


# Multilingual single-digit maps (words -> integer value)
_WORD_MAP = {
    # English
    'zero': 0, 'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9,
    # German
    'null': 0, 'eins': 1, 'zwei': 2, 'drei': 3, 'vier': 4, 'fünf': 5, 'funf': 5, 'sechs': 6, 'sieben': 7, 'acht': 8, 'neun': 9,
    # Spanish
    'cero': 0, 'uno': 1, 'dos': 2, 'tres': 3, 'cuatro': 4, 'cinco': 5, 'seis': 6, 'siete': 7, 'ocho': 8, 'nueve': 9,
    # Russian (Cyrillic)
    'ноль': 0, 'один': 1, 'два': 2, 'три': 3, 'четыре': 4, 'пять': 5, 'шесть': 6, 'семь': 7, 'восемь': 8, 'девять': 9,
}

# Chinese numerals (single characters)
_CHINESE_MAP = {
    '零': 0, '一': 1, '二': 2, '三': 3, '四': 4, '五': 5, '六': 6, '七': 7, '八': 8, '九': 9, '十': 10,
}


def _roman_to_int(s: str) -> int:
    """Convert a Roman numeral string to an integer. Returns 0 on invalid input."""
    if not s:
        return 0
    s = s.upper()
    roman_map = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
    total = 0
    prev_value = 0
    for ch in reversed(s):
        val = roman_map.get(ch, None)
        if val is None:
            return 0
        if val < prev_value:
            total -= val
        else:
            total += val
            prev_value = val
    return total


def _try_parse_word_number(s: str):
    """Try to parse multilingual number words or roman numerals. Return int or None."""
    if not isinstance(s, str):
        return None
    s_stripped = s.strip()
    if s_stripped == '':
        return None

    # Chinese single-character check (no lowercasing)
    if s_stripped in _CHINESE_MAP:
        return _CHINESE_MAP[s_stripped]

    key = s_stripped.lower()
    # direct word lookup (english/german/spanish/russian)
    if key in _WORD_MAP:
        return _WORD_MAP[key]

    # roman numerals
    if re.fullmatch(r'[mdclxviMDCLXVI]+', s_stripped):
        val = _roman_to_int(s_stripped)
        if val > 0:
            return val

    return None


def _to_number(x: object) -> Number:
    """Try to convert x to int or float, with extended multilingual support.

    Raises ValueError if conversion isn't possible.
    """
    if isinstance(x, (int, float)):
        return x
    if isinstance(x, str):
        s = x.strip()
        # try int then float
        try:
            return int(s)
        except ValueError:
            try:
                return float(s)
            except ValueError:
                # try multilingual/roman parsing
                parsed = _try_parse_word_number(s)
                if parsed is not None:
                    return parsed
                raise ValueError(f"Cannot convert {x!r} to number")
    raise ValueError(f"Unsupported operand type: {type(x)}")


class Calculator:
    """Enhanced Calculator with multilingual single-digit parsing and factorization."""

    def add(self, a, b) -> Number:
        a_n = _to_number(a)
        b_n = _to_number(b)
        res = a_n + b_n
        if isinstance(a_n, int) and isinstance(b_n, int):
            return int(res)
        return res

    def sub(self, a, b) -> Number:
        a_n = _to_number(a)
        b_n = _to_number(b)
        res = a_n - b_n
        if isinstance(a_n, int) and isinstance(b_n, int):
            return int(res)
        return res

    def mul(self, a, b) -> Number:
        a_n = _to_number(a)
        b_n = _to_number(b)
        res = a_n * b_n
        if isinstance(a_n, int) and isinstance(b_n, int):
            return int(res)
        return res

    def div(self, a, b) -> float:
        a_n = _to_number(a)
        b_n = _to_number(b)
        if b_n == 0:
            raise ZeroDivisionError("division by zero")
        return a_n / b_n

    def factorize(self, n) -> List[int]:
        """Return prime factors of integer n.

        Accepts numeric values or strings (including multilingual words and roman numerals).
        Returns a list of prime factors; if the number is prime, returns [n].
        """
        # attempt to coerce via _to_number, but ensure integer
        try:
            num_val = _to_number(n)
        except Exception:
            # try direct int conversion for non-string objects
            try:
                num_val = int(n)
            except Exception:
                raise ValueError(f"Cannot factorize non-integer {n!r}")

        if not isinstance(num_val, int):
            # if it is a float that represents integer, convert
            if isinstance(num_val, float) and num_val.is_integer():
                num = int(num_val)
            else:
                raise ValueError(f"Cannot factorize non-integer {n!r}")
        else:
            num = num_val

        if num < 2:
            return [num]

        factors: List[int] = []
        # factor out 2s
        while num % 2 == 0:
            factors.append(2)
            num //= 2

        # factor odd factors
        f = 3
        max_f = int(math.isqrt(num)) + 1
        while f <= max_f and num > 1:
            while num % f == 0:
                factors.append(f)
                num //= f
                max_f = int(math.isqrt(num)) + 1
            f += 2

        if num > 1:
            factors.append(num)

        return factors


__all__ = ["Calculator"]
