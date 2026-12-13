import inv
import sys
import time


# return base ^ (mid ^ exp) % mod
# assume that base, mid small
# want to use for 2 ** (5 ** (k - 1)) but not in the end
def double_pow(base: int, mid: int, exp: int, mod: int) -> int:
    prev_res = base
    for i in range(exp):
        res = prev_res**mid
        res %= mod
        prev_res = res


# (root ** 2 + 1) % 5 ** exp = 0
# return root2 s.t.
# (root2 ** 2 + 1) % 5 ** (2 * exp) = 0
# pow 5 is 5 ** exp
def root_minus_one_pow_5_k_to_double_k(exp, root, pow5):
    a = (-((root**2 + 1) // pow5) * inv.inv_euclid(2 * root, pow5)) % pow5
    # print(pow5, (root**2 + 1), ((root**2 + 1) // pow5), ((pow5 + 1) // 2), (((root**2 + 1) // pow5) * ((pow5 + 1) // 2)) % 5, a)
    return root + a * pow5
    a = (-((root**2 + 1) // pow5) * inv.inv_euclid(2 * root, pow5)) % pow5
    # a = -((root**2 + 1) // pow5) * inv.inv_euclid(2 * root, pow5)
    # a = -(root**2 + 1) * inv.inv_euclid(2 * root, pow5)
    return root + a * pow5
    # print(pow5, (root**2 + 1), ((root**2 + 1) // pow5), ((pow5 + 1) // 2), (((root**2 + 1) // pow5) * ((pow5 + 1) // 2)) % 5, a)
    return (root - (root**2 + 1) * inv.inv_euclid(2 * root, pow5)) % pow5


# find root of -1 mod 5 ** exp
def root_minus_one_pow_5(exp):
    # pow5 = 5 ** pow2
    # start = time.time()
    c = 0
    pow2, pow5, root = 1, 5, 2
    # move from pow2 to 2*pow2
    while pow2 < exp:
        # print(pow2, root, pow5)

        root = root_minus_one_pow_5_k_to_double_k(pow2, root, pow5)
        # now = time.time()
        c += 1
        print(c)
        # print(c, now - start, "secs")
        pow2 *= 2
        if pow2 < exp:
            pow5 **= 2
    pow5 = 5**exp
    return root % pow5


def check(k):
    r = root_minus_one_pow_5(k)
    p5 = 5**k
    print(r**2 % p5 - p5)


if __name__ == "__main__":
    sys.setrecursionlimit(1000000)
    # check(1)
    # check(2)
    # check(100)
    # check(1000)
    # for i in range(20):
    #    check(2**i)
    # check(4000)
    # check(100000)
    # check(1000000)
    check(2**19)
    # check(2**19 - 1)
