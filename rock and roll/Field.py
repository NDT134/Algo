from typing import Self


class mod_p:
    def __init__(self, p, n):
        self.prime = p
        self.num = n % p

    def __eq__(self, other):
        return self.num == other.num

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

    def __repr__(self):
        return str(self.num)

    def zero(self) -> bool:
        return self.num == 0

    def create_num(self, n: int) -> Self:
        return mod_p(self.prime, n)


class Polynomial:
    # get the polynomial that is the modulo, as a list of coefficients mod prime
    # coefficients[0] is the free coefficient, len(poly)=len(f)-1
    # removing extra zeros, deg(0) = -1
    def __init__(self, p: int, coefficients: list):
        self.prime = p
        self.coefficients = coefficients
        self.get_deg()

    def __eq__(self, other: Self) -> Self:
        return self.coefficients == other.coefficients

    def __add__(self, other: Self) -> Self:
        new_coefficients = []
        for i in range(self.get_deg() + 1):
            new_coefficients.append(self.coefficients[i])
        for i in range(min(self.get_deg(), other.get_deg()) + 1):
            new_coefficients[i] += other.coefficients[i]
        for i in range(self.get_deg() + 1, other.get_deg() + 1):
            new_coefficients.append(other.coefficients[i])
        return Polynomial(self.prime, new_coefficients)

    def __mul__(self, other: Self) -> Self:
        if self.get_deg() == -1:
            return self
        res = [
            self.coefficients[0].create_num(0)
            for i in range(self.get_deg() + other.get_deg() + 1)
        ]

        for i in range(self.get_deg() + 1):
            for j in range(other.get_deg() + 1):
                res[i + j] += self.coefficients[i] * other.coefficients[j]
        poly_res = Polynomial(self.prime, res)

        return poly_res

    # return self % other
    def __mod__(self, other: Self) -> Self:
        if self.get_deg() < other.get_deg():
            return self

        inverse = other.coefficients[other.get_deg()].inv()

        poly = self
        # print(self, end="")
        for k in range(poly.get_deg() - other.get_deg(), -1, -1):
            # if poly.coefficients[k + other.get_deg()].num == 0:
            if (
                k + other.get_deg() > poly.get_deg()
                or poly.coefficients[k + other.get_deg()].zero()
            ):
                continue
            g = [poly.coefficients[0].create_num(0) for i in range(k + 1)]
            g[k] = (
                poly.coefficients[0].create_num(-1)
                * (poly.coefficients[k + other.get_deg()])
                * inverse
            )
            g = Polynomial(self.prime, g)
            g *= other
            poly += g
        return poly

        # return self % other

    def __truediv__(self, other: Self) -> Self:
        if self.get_deg() < other.get_deg():
            return self
        poly = self
        # print(self, end="")
        inverse = other.coefficients[other.get_deg()].inv()

        res = [
            poly.coefficients[0].create_num(0)
            for i in range(self.get_deg() - other.get_deg() + 1)
        ]
        for k in range(poly.get_deg() - other.get_deg(), -1, -1):
            # if poly.coefficients[k + other.get_deg()].num == 0:
            if (
                k + other.get_deg() > poly.get_deg()
                or poly.coefficients[k + other.get_deg()].zero()
            ):
                continue
            g = [poly.coefficients[0].create_num(0) for i in range(k + 1)]
            res[k] = poly.coefficients[k + other.get_deg()] * inverse
            g[k] = poly.coefficients[0].create_num(-1) * res[k]
            g = Polynomial(self.prime, g)
            g *= other
            poly += g
        return Polynomial(self.prime, res)

    def __str__(self):
        return self.__repr__()

    def __repr__(self):
        return ",".join([str(x) for x in self.coefficients])

    # compute the deg and update the coefficient to be with the right size (delete extra zeros)
    def get_deg(self) -> int:
        # last non zero coefficient
        last = -1
        for i in range(len(self.coefficients)):
            if not (self.coefficients[i].zero()):
                last = i
        self.coefficients = self.coefficients[: last + 1]
        return last

    def zero(self) -> bool:
        return self.get_deg() == -1

    def create_num(self, n: int) -> Self:
        return Polynomial(self.prime, [mod_p(self.prime, n)])


# keeps the modulo and the monomial with corresponding length, the deg keeps real length
# assume f is fixed
class Polynomial_mod_f:
    # get the polynomial that is the modulo, as a Polynomial
    def __init__(self, p: int, f: Polynomial, poly: Polynomial):
        self.prime = p
        self.poly = poly
        self.f = f

        self.f = f
        poly %= f
        self.poly = poly

    # print(len(f.coefficients), len(poly.coefficients))

    # check equality, assuming that f and p are the same
    def __eq__(self, other: Self) -> Self:
        return self.poly == other.poly

    # summing the polynomials, assuming that f and p are the same
    def __add__(self, other: Self) -> Self:
        return Polynomial_mod_f(self.prime, self.f, self.poly + other.poly)

    # multiplying the polynomials, assuming that f and p are the same
    def __mul__(self, other: Self) -> Self:
        # poly_res is before mod
        poly_res = self.poly * other.poly

        a = Polynomial_mod_f(self.prime, self.f, poly_res)
        return a

    def pw(self, n: int) -> Self:
        if self.poly.get_deg() == -1:
            return self
        res = Polynomial_mod_f(
            self.prime,
            self.f,
            Polynomial(self.prime, [self.poly.coefficients[0].create_num(1)]),
        )
        poly = self
        while n > 0:
            if n % 2 == 1:
                res *= poly
            poly *= poly
            n //= 2
        return res

    def create_constant(self, a) -> Self:
        return Polynomial_mod_f(self.prime, self.f, Polynomial(self.prime, [a]))

    def __str__(self):
        return self.poly.__str__()


class Fq(Polynomial_mod_f):
    def __init__(self, p: int, f: Polynomial, poly: Polynomial):
        super().__init__(p, f, poly)
        self.n = f.get_deg()
        self.q = p**self.n

    def __add__(self, other: Self) -> Self:
        return Fq(self.prime, self.f, self.poly + other.poly)

    # multiplying the polynomials, assuming that f and p are the same
    def __mul__(self, other: Self) -> Self:
        # poly_res is before mod
        # print(
        #    "Fq: ",
        #    self,
        #    "*",
        #    other,
        #    "=",
        #    Fq(self.prime, self.f, self.poly * other.poly),
        # )
        return Fq(self.prime, self.f, self.poly * other.poly)

    def pw(self, n: int) -> Self:
        res = Fq(
            self.prime,
            self.f,
            Polynomial(self.prime, [self.poly.coefficients[0].create_num(1)]),
        )
        poly = self
        while n > 0:
            if n % 2 == 1:
                res *= poly
            poly *= poly
            n //= 2
        return res

    def inv(self) -> Self:
        return self.pw(self.q - 2)

    def zero(self) -> bool:
        return self.poly.zero()

    def create_num(self, n: int) -> Self:
        return Fq(self.prime, self.f, self.poly.create_num(n))

    def __repr__(self):
        return "Fq: " + ", ".join([str(x) for x in self.poly.coefficients])
