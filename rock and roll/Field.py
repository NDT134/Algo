class mod_p:
    def __init__(self, p, n):
        self.prime = p
        self.num = n % p

    def __add__(self, other):
        if self.prime != other.prime:
            print("can't add")
            return
        return mod_p(self.prime, (self.num + other.num) % self.prime)

    def __mul__(self, other):
        if self.prime != other.prime:
            print("can't add")
            return
        return mod_p(self.prime, (self.num * other.num) % self.prime)

    def inv(self):
        return mod_p(self.prime, pow(self.num, -1, self.prime))

    def __str__(self):
        return str(self.num)


class lists:
    def __init__(self, lst):
        self.lst = lst
        self.len = len(lst)

    def __add__(self, other):
        new_lst = self.lst
        for i in range(self.len):
            new_lst[i] += other.lst[i]
        return lists(new_lst)

    def __mul__(self, const):
        for i in range(self.len):
            self.lst[i] *= const

    def lst(self):
        return self.lst


class Polynomial_mod_f:
    # get the polynomial that is the modulo, as a list of coefficients mod prime
    # poly[0] is the free coefficient, len(poly)=len(f)-1
    def __init__(self, p, f, poly):
        self.prime = p
        self.f = f
        self.deg = len(f) - 1  # the max deg for poly
        self.poly = poly
        self.size = p**self.deg
        self.monoms_mod_f = []
        # make sure poly is mod p (assuming that if the first is good, then also everything)
        if type(self.poly[0]) == mod_p:
            return
        for i in range(self.deg):
            num = self.poly[i]
            if type(num) != mod_p:
                self.poly[i] = mod_p(self.prime, num)

        # make sure f is mod p assuming that if the first is good, then also everything)
        if self.monoms_mod_f != []:
            return
        for i in range(self.deg + 1):
            num = self.f[i]
            if type(num) != mod_p:
                self.f[i] = mod_p(self.prime, num)
        # make f be with starting coefficient 1
        inverse = (self.f[self.deg]).inv()
        for i in range(self.deg + 1):
            self.f[i] *= inverse

        # expressing the monoms mod f
        n = self.deg
        monoms_mod_f = [
            [mod_p(p, int(i == j)) for i in range(n)] for j in range(2 * n + 1)
        ]
        # we will substitute what x^d by lower degrees and then use what we already calculated
        """
        draft
        # monoms_mod_f = Sigma(-f[k-(d-n)]*monoms_mod_f[k])
        for d in range(n, 2 * n + 1):
            for k in range(d - n, d):
                # monoms_mod_f[d] += (mod_p(p,-1) * f[k-(d-n)])*monoms_mod_f[k]
                for i in range(n):
                    monoms_mod_f[d][i] += (
                        mod_p(p, -1) * f[k - (d - n)] * monoms_mod_f[k][i]
                    )
        """

        # x^d = x^(d-1)*x
        # almost everything just moved, and the last one represented with
        for d in range(n, 2 * n + 1):
            for i in range(n - 1):
                monoms_mod_f[d][i + 1] = monoms_mod_f[d - 1][i]
            for i in range(n):
                monoms_mod_f[d][i] += monoms_mod_f[d - 1][n - 1] * mod_p(p, -1) * f[i]

        self.monoms_mod_f = monoms_mod_f

    # check equality, assuming that f and p are the same
    def __eq__(self, other):
        return self.poly == other.poly

    # summing the polynomials, assuming that f and p are the same
    def __add__(self, other):
        new_poly = self.poly
        for i in range(self.deg):
            new_poly[i] += other.poly[i]
        return Polynomial_mod_f(self.prime, self.f, new_poly)

    # multiplying the polynomials, assuming that f and p are the same
    def __mul__(self, other):
        # poly_res is before mod
        poly_res = [mod_p(self.prime, 0) for i in range(2 * self.deg + 1)]
        for i in range(self.deg):
            for j in range(self.deg):
                poly_res[i + j] += self.poly[i] * other.poly[j]

        # using monoms_mod_f for calculation
        # res_mod_f = Sigma(poly_res[d]*monoms_mod_f[d])
        res_mod_f = [mod_p(self.prime, 0) for i in range(self.deg)]
        for d in range(2 * self.deg + 1):
            for i in range(self.deg):
                res_mod_f[i] += poly_res[d] * self.monoms_mod_f[d][i]

        return Polynomial_mod_f(self.prime, self.f, res_mod_f)

    def __str__(self):
        s = ""
        for i in range(self.deg):
            # s += str(self.poly[self.deg - 1 - i]) + "*x^" + str(self.deg - 1 - i) + " "
            # if i + 1 != self.deg:
            #    s += "+ "
            s += str(self.poly[self.deg - 1 - i]) + " "
        return s


p = 5
pw = 2
q = 25
f = [1, 1, 1]
elements = []
for x in range(q):
    lst = [0 for i in range(pw)]
    for i in range(pw):
        lst[i] = x % p
        x //= p
    elements.append(Polynomial_mod_f(p, f, lst))

print("*", end=" " * (2*pw+1))
for i in range(q):
    print(elements[i], end=" ")
print(" ")
for i in range(q):
    print(elements[i], end=": ")
    for j in range(q):
        print(elements[i] * elements[j], end=" ")
    print()
