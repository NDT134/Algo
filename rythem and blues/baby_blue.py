import inv
import random
import fermat


# return root of x mod p
def root(x: int, p: int) -> int:
    assert fermat.probably_prime(p)
    assert pow(x, (p - 1) // 2), p == 1
    x %= p

    v2, pow2 = 1, 4
    # calculate v2(p-1)
    while (p - 1) % pow2 == 0:
        v2 += 1
        pow2 *= 2
    # print(v2, pow2)

    not_square = random.randint(1, p - 1)
    while pow(not_square, (p - 1) // 2, p) == 1:
        not_square = random.randint(1, p - 1)
    # print(not_square, pow(not_square, (p - 1) // 2, p))
    # x will be like base ^ pow2
    # x / a ^ 2 is the real x
    a = 1
    pow2 = 2
    # print(p, x)
    for i in range(v2 - 1):
        pow2 *= 2
        # print("pow", (x, (p - 1) // pow2, p))
        # print(pow(x, (p - 1) // pow2, p))
        if pow(x, (p - 1) // pow2, p) == p - 1:
            a *= pow(not_square, pow2 // 4, p)
            a %= p
            x *= pow(not_square, pow2 // 2, p)
            x %= p

    # print("!", x, a)

    # print(a, x, pow2)

    # inv2 is the inv of 2 mod (p-1)/pow2
    inv2 = inv.inv_euclid(2, (p - 1) // pow2)

    # print(inv2)
    # print(pow(x, inv2, p))
    # print(inv.inv_fermat(a, p))

    return (pow(x, inv2, p) * inv.inv_fermat(a, p)) % p


def check(p):
    for i in range(1, p):
        # x = random.randint(1, p - 1)
        x = i
        # print("!", p, x)
        y = root(x**2 % p, p)
        if not (x == y or x + y == p):
            print(x, y, x == y or x + y == p)
    print("good")


if __name__ == "__main__":
    check(997)
    check(257)
    check(103)
    check(13)
    # check(10**6 + 3)
