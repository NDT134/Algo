from typing import Self

import Field
import poly_factor


class array:
    def __init__(self, list):
        self.arr = list

    def __add__(self, other: Self):
        new_arr = self.arr.copy()
        for i in range(min(len(self.arr), len(other.arr))):
            new_arr[i] += other.arr[i]
        for i in range(len(self.arr), len(other.arr)):
            new_arr.append(other.arr[i])
        return array(new_arr)

    def __mul__(self, x):
        new_arr = self.arr.copy()
        for i in range(len(self.arr)):
            new_arr[i] *= x
        return array(new_arr)

    def __getitem__(self, key):
        return self.arr[key]

    def __eq__(self, value):
        return self.arr == value.arr

    def __repr__(self):
        return str(self.arr)

    def copy(self):
        return array(self.arr.copy())

    def __len__(self):
        return len(self.arr)


# return dependent of the n+1 rows with len n
def find_linear_dependent_mod_p(p, matrix):
    n = len(matrix) - 1
    row_coefficients = [
        array([Field.mod_p(p, i == j) for j in range(n + 1)]) for i in range(n + 1)
    ]
    for i in range(n):
        j = i
        x = matrix[j][i]
        while j <= n and matrix[j][i].zero():
            j += 1
        if j > n:
            continue
        if i != j:
            matrix[i], matrix[j] = matrix[j], matrix[i]
            row_coefficients[i], row_coefficients[j] = (
                row_coefficients[j],
                row_coefficients[i],
            )
        minus_inv = matrix[i][i].inv() * Field.mod_p(p, -1)
        for k in range(i + 1, n + 1):
            a = minus_inv * matrix[k][i]
            matrix[k] += matrix[i] * a
            row_coefficients[k] += row_coefficients[i] * a

    return row_coefficients[n]


# get n + 1 equations with n parameters as matrix of mod_p and return linear dependent
def find_linear_dependent(p, matrix):
    return find_linear_dependent_mod_p(p, [array([x for x in row]) for row in matrix])


def calculate(p, poly, x):
    res = Field.mod_p(p, 0)
    for index, coeff in poly.items():
        res += coeff * x.pw(index)
    return res


# solve discrete log
# assume g,val and mod_p
def DLP(p, g, val):
    pw_g = Field.mod_p(p, 1)
    res = 0
    while pw_g != val:
        pw_g *= g
        res += 1
    return res


def sparse_poly_interpolation(p: int, f_val: list):
    k = len(f_val) // 2
    matrix = [[f_val[i + j] for j in range(k)] for i in range(k + 1)]
    dep = find_linear_dependent(p, matrix)
    poly = Field.Polynomial(p, dep)
    factorization = poly_factor.poly_factor(p, poly)
    b = [
        factor.coefficients[1].inv() * factor.coefficients[0] * Field.mod_p(p, -1)
        for factor in factorization
    ]

    two = Field.mod_p(p, 2)
    b.sort(key=lambda x: x.num)
    e = [DLP(p, two, x) for x in b]

    pow_b = [[b[i].pw(j) for j in range(k)] for i in range(k)]
    a = find_linear_dependent(p, pow_b + [f_val[0:k]])
    a = [x * Field.mod_p(p, -1) for x in a[:k]]

    poly = {}
    for i in range(k):
        poly[e[i]] = a[i]

    return poly
