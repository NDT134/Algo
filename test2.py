import random

import Field
import sparse_poly

random.seed(0)


def test_linear_dependent(p, matrix):
    matrix = [sparse_poly.array([Field.mod_p(p, x) for x in row]) for row in matrix]
    matrix_copy = matrix.copy()
    dep = sparse_poly.find_linear_dependent_mod_p(p, matrix)
    zero = sparse_poly.array([Field.mod_p(p, 0) for _ in range(len(matrix) - 1)])
    s = zero.copy()
    for i in range(len(matrix)):
        s += matrix_copy[i] * dep[i]
    assert s == zero
    print("V")


def test_lin_dep():
    # test_linear_dependent(3, [[1, 0], [0, 1], [1, 1]])
    # test_linear_dependent(3, [[0, 1], [1, 0], [1, 1]])
    # test_linear_dependent(3, [[1, 1], [2, 0], [1, 2]])

    n = 3
    p = 5
    for _ in range(10):
        matrix = [[random.randint(0, p - 1) for _ in range(n)] for _ in range(n + 1)]
        test_linear_dependent(p, matrix)


def calculate(p, poly, x):
    res = Field.mod_p(p, 0)
    for index, coeff in poly.items():
        res += coeff * x.pw(index)
    return res


def test_sparse_polynomial(p, poly):
    k = len(poly)
    poly = {key: Field.mod_p(p, val) for key, val in poly.items()}
    two = Field.mod_p(p, 2)
    poly_val = []
    for i in range(2 * k):
        poly_val.append(calculate(p, poly, two.pw(i)))
    res = sparse_poly.sparse_poly_interpolation(p, poly_val)
    assert res == poly
    print("V")


def test_sparse_poly():
    # test_sparse_polynomial(101, {0: 1, 2: 1})
    # test_sparse_polynomial(101, {0: 1, 1: 2, 2: 1})
    p = 101
    n = 20
    k = 5
    max = p - 1
    for _ in range(10):
        poly = {}
        for __ in range(k):
            deg = random.randint(0, n - 1)
            coeff = random.randint(1, max)
            poly[deg] = coeff
        test_sparse_polynomial(p, poly)


def run_test():
    test_sparse_poly()


if __name__ == "__main__":
    run_test()
