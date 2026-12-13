class vector:
    def __init__(self, x, y):
        self.__x = x
        self.__y = y
        self.norm = self.__x**2 + self.__y**2

    def __add__(self, u):
        return vector(u.__x + self.__x, u.__y + self.__y)

    def __mul__(self, n: int):
        return vector(self.__x * n, self.__y * n)

    def __sub__(self, u):
        return self + (u * -1)

    def __str__(self):
        return f"({self.__x}, {self.__y})"


def gcd2(u, v):
    if u.norm > v.norm:
        w = u
        u = v
        v = w
    if v.norm == 0:
        return v

    plus = v + u
    minus = v - u
    if plus.norm >= v.norm and minus.norm >= v.norm:
        return u
    if minus.norm < v.norm:
        u *= -1
        plus = v + u
    mn = 0
    mx = v.norm
    while mn < mx:
        mid = (mn + mx) // 2
        if (v + (u * mid)).norm > (v + (u * (mid + 1))).norm:
            mn = mid + 1
        else:
            mx = mid

    return gcd2(v + (u * mn), u)


def rationalize(a, p):
    u = vector(a, 1)
    v = vector(p, 0)

    return str(gcd2(u, v))


if __name__ == "__main__":
    print(rationalize(44, 61))
    print(rationalize(500000000, 958939837))
    print(rationalize(123456789012345678, 271250026555335496038690096041366266493))
    print(
        rationalize(
            104322222222222222222222222222222222222,
            271250026555335496038690096041366266493,
        )
    )

    # rationalization
