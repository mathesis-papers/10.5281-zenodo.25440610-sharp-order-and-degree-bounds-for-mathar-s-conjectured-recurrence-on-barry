from math import comb


def product(left, right, limit):
    return [sum(left[k] * right[index - k] for k in range(index + 1))
            for index in range(limit + 1)]


def check_claim(condition, label):
    if not condition:
        raise ArithmeticError(label)


def divide(numerator, denominator, degree):
    check_claim(denominator[0] == 1, 'unit constant coefficient')
    coefficients = [numerator[0]] + [0] * degree
    for index in range(1, degree + 1):
        coefficients[index] = numerator[index] - sum(
            denominator[k] * coefficients[index - k] for k in range(1, index + 1))
    check_claim(product(denominator, coefficients, degree) == numerator, 'quotient')
    return coefficients


def main():
    degree = 257
    catalan = [1] + [0] * degree
    root = [1] + [0] * degree
    for index in range(1, degree + 1):
        if index >= 2:
            catalan[index] = sum(catalan[k] * catalan[index - 2 - k]
                                 for k in range(index - 1))
        residual = (-4 if index == 2 else 0) - sum(
            root[k] * root[index - k] for k in range(1, index))
        root[index], remainder = divmod(residual, 2)
        check_claim(remainder == 0, f'nonintegral root at degree {index}')

    check_claim(product(root, root, degree) == [1, 0, -4] + [0] * (degree - 2),
                'root square')
    denominator = product([1, 0] + [-c for c in catalan[:-2]], root, degree)
    numerator = [1] + [catalan[index] + catalan[index - 1]
                      for index in range(1, degree + 1)]
    coefficients = divide(numerator, denominator, degree)

    prefix = [1, 1, 4, 4, 15, 15, 56, 56, 210, 210, 792, 792, 3003, 3003,
              11440, 11440, 43758, 43758, 167960, 167960, 646646, 646646,
              2496144, 2496144, 9657700, 9657700, 37442160, 37442160,
              145422675, 145422675, 565722720]
    check_claim(coefficients[:len(prefix)] == prefix, 'OEIS A117187 prefix')
    for index, coefficient in enumerate(coefficients):
        pair = index // 2
        check_claim(coefficient == comb(2 * pair + 2, pair), f'pair at {index}')
    for index in range(3, degree + 1):
        residual = ((index + 4) * (31 * index - 12) * coefficients[index]
                    + (37 * index**2 + 24 * index - 156) * coefficients[index - 1]
                    - 4 * (31 * index**2 + 81 * index + 24) * coefficients[index - 2]
                    - 4 * (37 * index + 24) * (index - 1) * coefficients[index - 3])
        check_claim(residual == 0, f'recurrence at {index}')

    row_denominator = product([1] + [-value for value in catalan[:-1]], root, degree)
    row = divide(numerator, row_denominator, degree)
    majority = [sum(comb(length, ones) for ones in range(length // 2 + 1, length + 1))
                for length in range(degree + 2)]
    for index, coefficient in enumerate(row):
        middle = (index + 1) // 2
        check_claim(2 * coefficient == 3 * 2**index - comb(2 * middle, middle),
                    f'row formula at {index}')
        check_claim(coefficient == majority[index] + majority[index + 1],
                    f'majority sum at {index}')
    for index in range(4, degree + 1):
        residual = (-(index + 1) * row[index] + (index + 1) * row[index - 1]
                    + 2 * (3 * index - 2) * row[index - 2] - 4 * index * row[index - 3]
                    + 8 * (3 - index) * row[index - 4])
        check_claim(residual == 0, f'row recurrence at {index}')

    print('Integer series: root square and both quotient identities through degree 257.')
    print('OEIS A117187 revision 9: coefficients agree for n = 0..30.')
    print('Paired binomial formula: agrees for n = 0..257.')
    print('Mathar diagonal recurrence: residual zero for n = 3..257.')
    print('Row binomial formula and strict-majority sum: agree for n = 0..257.')
    print('Mathar row recurrence: residual zero for n = 4..257.')


def predicted(d, r, h):
    if h == 0 or r < d:
        return 0
    if h == 1:
        return max(0, r - 3*d + 2)
    if r < 2*d:
        k = r - d
        return k*(h - 2) + max(0, h - 2*(d - k) + 1)
    return h*(r + 1 - d) + 1 - 2*d


def nullity(d, r, h):
    prime = 1000003
    pivots = {}
    width = (r + 1)*(h + 1)
    for n in range(r, r + 120):
        row = []
        for j in range(r + 1):
            m = (n - j)//d
            value = comb(2*m + 2, m)
            row.extend(value * n**i % prime for i in range(h + 1))
        for column in range(width):
            c = row[column]
            if not c:
                continue
            if column not in pivots:
                inverse = pow(c, -1, prime)
                pivots[column] = [a*inverse % prime for a in row]
                break
            row = [(a - c*b) % prime for a, b in zip(row, pivots[column])]
    return width - len(pivots)


if __name__ == '__main__':
    main()
    count = 0
    for d in range(1, 6):
        for r in range(3*d + 1):
            for h in range(6):
                check_claim(nullity(d, r, h) == predicted(d, r, h), (d, r, h))
                count += 1
    print(f'{count} nullities agree modulo 1000003 using rows r through r+119.')
    print('Block lengths 1..5, orders 0..3d, degrees 0..5.')

