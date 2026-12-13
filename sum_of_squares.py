import random
import gcd2
import root_minus_one


def sum_of_squares(prime):
    vec = gcd2.gcd((0, prime), (1, root_minus_one.root_minus_one(prime))).split()
    return int(vec[0][1:-1]), int(vec[1][:-1])


def check(prime):
    tpl = sum_of_squares(prime)
    print(tpl)
    vec = gcd2.vector(tpl[0], tpl[1])
    print(vec.norm)


if __name__ == "__main__":
    check(593)
    check(45481)
    check(141138120372135417663787778298607183189)
    check(800196537487129722524027547022089022504243017663721)
