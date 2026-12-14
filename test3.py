import AKS
import miller_rabin


def test_prime(p):
    assert miller_rabin.is_prime(p) == AKS.is_prime(p)


def test_primes():
    # test_prime(10**9 + 7)
    # test_prime(10**9 + 9)
    # test_prime((10**9 + 7) * (10**9 + 7))
    for n in range(10**6, 10**6 + 1000):
        test_prime(n)


def run_test():
    test_primes()


if __name__ == "__main__":
    run_test()
