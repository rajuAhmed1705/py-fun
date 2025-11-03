"""Expressions exercise implementation.
This file implements the Expressions class using only one-line expressions
for attributes b..k as required by the exercise/tests.
"""

class Expressions:
    """
    One-line expressions implementation for the exercise. Each attribute
    from b..k is computed with a single expression (no helper functions).
    """

    default_numbers = [4, 12, 3, 8, 17, 12, 1, 8, 7]

    def __init__(self, _numbers=None):
        # avoid mutable default argument
        self.numbers = _numbers if _numbers is not None else self.default_numbers

        # a) number of numbers
        self.a = len(self.numbers)

        # b) first three numbers
        self.b = self.numbers[:3]

        # c) last three numbers
        self.c = self.numbers[-3:]

        # d) last three numbers reversed
        self.d = self.numbers[-1:-4:-1]

        # e) odd numbers (preserve order)
        self.e = [n for n in self.numbers if n % 2 == 1]

        # f) number of odd numbers
        self.f = len([n for n in self.numbers if n % 2 == 1])

        # g) sum of odd numbers
        self.g = sum(n for n in self.numbers if n % 2 == 1)

        # h) duplicate numbers removed (sorted unique list)
        self.h = sorted(set(self.numbers))

        # i) number of duplicate numbers
        self.i = len(self.numbers) - len(set(self.numbers))

        # j) ascending list of squared numbers without duplicates
        self.j = sorted({n * n for n in self.numbers})

        # k) classify list length as ODD_LIST / EVEN_LIST / EMPTY_LIST
        self.k = ("EMPTY_LIST" if len(self.numbers) == 0 else ("ODD_LIST" if len(self.numbers) % 2 == 1 else "EVEN_LIST"))

    def print_results(self):
        print(f'\nnumbers: {self.numbers}\n#')
        fmt = {
            'a': (self.a, 'number of numbers'),
            'b': (self.b, 'first three numbers'),
            'c': (self.c, 'last three numbers'),
            'd': (self.d, 'last three numbers reverse'),
            'e': (self.e, 'odd numbers'),
            'f': (self.f, 'number of odd numbers'),
            'g': (self.g, 'sum of odd numbers'),
            'h': (self.h, 'duplicate numbers removed'),
            'i': (self.i, 'number of duplicate numbers'),
            'j': (self.j, 'ascending, de-dup (n^2) numbers'),
            'k': (self.k, 'length'),
        }
        for k in sorted(fmt.keys()):
            print(f'{k}) {fmt[k][1]}: {fmt[k][0]}')
