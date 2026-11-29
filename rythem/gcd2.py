# 2 dim vector
class vector:
    def __init__(self, x: int, y: int):
        self.__x = x
        self.__y = y
        self.norm = self.__x**2 + self.__y**2

    # summing 2 vector by each coordinate
    def __add__(self, vec2: "vector"):
        return vector(vec2.__x + self.__x, vec2.__y + self.__y)

    def __str__(self):
        return f"({self.__x}, {self.__y})"

    # multiply each coordinate of the vector
    def __mul__(self, n: int):
        return vector(self.__x * n, self.__y * n)

    # inner product of the vector
    def inner_product(self, vec2: "vector"):
        return self.__x * vec2.__x + self.__y * vec2.__y


# gcd but for vectors
def gcd2(vec1: vector, vec2: vector):
    if vec2.norm > vec1.norm:
        vec1, vec2 = vec2, vec1
    if vec2.norm == 0:
        return vec2

    # n is the closest integer to x the solution of
    # <vec2,vec2>x^2+2x<vec2,vec1>+<vec1,vec1>
    # in order that vec1+n*vec2 is with minimal norm
    num = (-2 * vec1.inner_product(vec2) + vec2.norm) // (2 * vec2.norm)
    # check if vec1 is the closest
    if num == 0:
        return vec2
    vec3 = vec1 + vec2 * num
    return gcd2(vec2, vec3)


def gcd(vec1: tuple, vec2: tuple):
    vec1 = vector(vec1[0], vec1[1])
    vec2 = vector(vec2[0], vec2[1])
    return str(gcd2(vec1, vec2))


if __name__ == "__main__":
    print(gcd((11, 26), (16, 38)))
    print(gcd((1, 1), (0, -1)))
    print(gcd((1031418904525, 12595765798), (2060639468036, 25164685289)))
    print(gcd((0, 4), (3, 100000000000000000000000000000000000000000)))
    print(
        gcd(
            (-27426352262897603724148, -52190233063968499683323),
            (-20239108666647321090229, -38513462825614261236237),
        )
    )
    print(
        gcd(
            (3, 344534555525232431242167898769012345678901),
            (0, 123456789012342342343243243245557564567890),
        )
    )
