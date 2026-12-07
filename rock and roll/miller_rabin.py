import math
import random

import Field

random.seed(0)


def is_prime(p: int) -> bool:
    odd = p - 1
    v2 = 0
    while odd % 2 == 0:
        odd //= 2
        v2 += 1

    for _ in range(10):
        x = random.randint(1, p - 1)
        x = Field.mod_p(p, x)
        x = x.pw(odd)
        one = Field.mod_p(p, 1)
        minus_one = Field.mod_p(p, -1)
        i = 0
        while i < v2 and x != one:
            x2 = x * x  # x2 = x^2
            if x2 == one and x != minus_one:
                return False
            x = x2
            i += 1
        if x != one:
            return False

    return True


def deterministic_is_prime(p: int) -> bool:
    odd = p - 1
    v2 = 0
    while odd % 2 == 0:
        odd /= 2
        v2 += 1

    for x in range(min(p, int(math.log(p) ** 2))):
        x = Field.mod_p(p, x)
        x = x.pw(odd)
        one = Field.mod_p(p, 1)
        minus_one = Field.mod_p(p, -1)
        i = 0
        while i < v2 and x != one:
            x2 = x * x  # x2 = x^2
            if x2 == one and x != minus_one:
                return False
            x = x2
            i += 1
        if x != one:
            return False

    return True
