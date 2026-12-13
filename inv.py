import random
import fermat
import gcd
import sys


# inverse of a mod p with little fermat
# a, p are good names of variable because those the name in the statement
def inv_fermat(a: int, p: int) -> int:
    a %= p
    assert a != 0
    assert fermat.probably_prime(p)
    return pow(a, p - 2, p)


# return a, b s.t. a*num1+b*num2=gcd
# using euclidean algorithm
def euclid(num1: int, num2: int) -> int:
    # edge cases
    # print(num1, num2)
    if num2 > num1:
        prev_euclid = euclid(num2, num1)
        return (prev_euclid[0], prev_euclid[1])
    if num2 == 0:
        return (1, 0)
    # print(num1, num2)
    # using recursion
    prev_euclid = euclid(num2, num1 % num2)
    # print("?", num1, num2, num1 % num2)
    # print(prev_euclid)
    return (prev_euclid[1], prev_euclid[0] - (num1 // num2) * prev_euclid[1])


# inverse of a mod n with euclidean algorithm
# assume gcd(a, n) == 1
# a, p are good names of variable because those the name in the statement
def inv_euclid(a: int, n: int) -> int:
    a %= n
    # assert a != 0
    # assert fermat.probably_prime(p)
    # print("n:", n)
    # print("a:", a)
    gcd.gcd(n, a)
    return euclid(n, a)[1] % n


def check(n):
    for i in range(100):
        a = random.randint(1, n - 1)
        # print(euclid(n, a))
        # if (inv_fermat(a, p) * a) % p != 1 or not (0 < inv_fermat(a, p) < p):
        #    print("!", a, p, inv_fermat(a, p))
        if (
            gcd.gcd(a, n) == 1
            and (inv_euclid(a, n) * a) % n != 1
            or not (0 < inv_euclid(a, n) < n)
        ):
            print("!!", a, n, inv_euclid(a, n))


if __name__ == "__main__":
    """
    for i in range(2, 1000):
        # n = random.randint(1, 1000000)
        n = i
        # print(n)
        check(n)
    """
    # check(593)
    # check(45481)
    # check(141138120372135417663787778298607183189)
    # check(800196537487129722524027547022089022504243017663721)
