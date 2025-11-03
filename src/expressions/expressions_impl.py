class Expressions:
    """
    Fill in one-line expressions (no own functions) to initialize attributes
    self.b .. self.k with specified values.
    """

    default_numbers = [4, 12, 3, 8, 17, 12, 1, 8, 7]

    def __init__(self, _numbers=None):
        # avoid mutable default argument
        self.numbers = _numbers if _numbers is not None else self.default_numbers

        # a) initialize with number of numbers: 9
        self.a = len(self.numbers)

        # b) initialize with first three numbers: [4, 12, 3]
        self.b = self.numbers[:3]

        # c) initialize with last three numbers: [1, 8, 7]
        self.c = self.numbers[-3:]

        # d) initialize with last three numbers reverse: [7, 8, 1]
        self.d = self.numbers[-1:-4:-1]

        # e) initialize with odd numbers: [3, 17, 1, 7]
        self.e = [n for n in self.numbers if n % 2 == 1]

        # f) initialize with number of odd numbers: 4
        self.f = len([n for n in self.numbers if n % 2 == 1])

        # g) initialize with sum_ of odd numbers: 28
        self.g = sum(n for n in self.numbers if n % 2 == 1)

        # h) duplicate numbers removed: sorted unique list
        self.h = sorted(set(self.numbers))

        # i) number of duplicate numbers: 2
        self.i = len(self.numbers) - len(set(self.numbers))

        # j) ascending list of squared numbers with no duplicates
        self.j = sorted({n * n for n in self.numbers})

        # k) initialize with "ODD_LIST", "EVEN_LIST" or "EMPTY_LIST" depending on numbers length
        self.k = ("EMPTY_LIST" if len(self.numbers) == 0 else ("ODD_LIST" if len(self.numbers) % 2 == 1 else "EVEN_LIST"))

    def print_results(self):
        print(f'\nnumbers: {self.numbers}\n#')
        fmt = {
            # key: (value, output string)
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


# export with the name expected by src.expressions.__init__
Expressions_sol = Expressions
