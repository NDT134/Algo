import random


def pw(base: int, exp: int, mod: int) -> int:
    base %= mod
    res = 1
    while exp > 0:
        if exp % 2 == 1:
            res *= base
            res %= mod
        exp //= 2
        base *= base
        base %= mod
    return res


def probably_prime(num):
    for i in range(100):
        rnd_base = random.randint(1, num - 1)
        if pw(rnd_base, num - 1, num) != 1:
            return False

    return True


if __name__ == "__main__":
    file = open("numbers.txt", "r")
    numbers = file.read().split()
    for num in numbers:
        num = int(num)
        if probably_prime(num):
            print(num)
