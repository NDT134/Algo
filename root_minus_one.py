import random
import fermat


def root_minus_one(prime):
    assert fermat.probably_prime(prime) and prime % 4 == 1
    while True:
        rnd_base = random.randint(1, prime - 1)
        if pow(rnd_base, (prime - 1) // 2, prime) != 1:
            return pow(rnd_base, (prime - 1) // 4, prime)


def check(prime):
    oot = root_minus_one(prime)
    print(oot, (oot**4) % prime)


if __name__ == "__main__":
    check(593)
    check(45481)
    check(141138120372135417663787778298607183189)
    check(800196537487129722524027547022089022504243017663721)
