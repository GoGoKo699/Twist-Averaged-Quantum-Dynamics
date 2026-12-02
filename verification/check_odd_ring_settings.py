"""Exact weak-response rank certificates for homogeneous odd hopping rings.

A is the skew circulant generator obtained by gauging one of the imaginary
seams to unit forward entries. Changing to the antipodal seam changes A to
-A and leaves the quadratic BCH directions C_j unchanged in that gauge.
Each response coefficient includes one C_j insertion, which counts as two
physical hops. In particular, a T^k row uses k + 1 physical hops.
"""

from fractions import Fraction
from math import comb


def zeros(size):
    return [[0] * size for _ in range(size)]


def multiply(left, right):
    return [
        [sum(x * y for x, y in zip(row, column)) for column in zip(*right)]
        for row in left
    ]


def add(left, right):
    return [[x + y for x, y in zip(a, b)] for a, b in zip(left, right)]


def jump_matrix(size, start, distance, forward=1, backward=-1):
    matrix = zeros(size)
    end = (start + distance) % size
    matrix[start][end] = forward
    matrix[end][start] = backward
    return matrix


def response_rows(size, max_order, pairs, real_seam=None):
    """Return {(order, output, input): [order! * Taylor coefficient by BCH direction]}."""
    generator = zeros(size)
    for start in range(size):
        if real_seam is None:
            bond = jump_matrix(size, start, 1)
        else:
            sign = real_seam if start == size - 1 else 1
            bond = jump_matrix(size, start, 1, sign, sign)
        generator = add(generator, bond)
    powers = [[[int(row == col) for col in range(size)] for row in range(size)]]
    for _ in range(max_order):
        powers.append(multiply(generator, powers[-1]))

    rows = {
        (order, output, incoming): []
        for order in range(1, max_order + 1)
        for output, incoming in pairs
    }
    for start in range(size):
        sign = real_seam if real_seam is not None and start >= size - 2 else 1
        jump = jump_matrix(size, start, 2, sign, -sign)
        derivatives = [zeros(size)]
        for power in range(1, max_order + 1):
            derivatives.append(add(
                multiply(generator, derivatives[-1]),
                multiply(jump, powers[power - 1]),
            ))
        for (order, output, incoming), row in rows.items():
            # For a real seam we obtained powers of H and derivatives with
            # the commutator of H terms. Restore the phase factor
            # conj((-i)^(order-q)) * (-i)^(q+1) before taking the real part.
            row.append(2 * sum(
                (1 if real_seam is None else (1, 0, -1, 0)[(order - 2 * q - 1) % 4])
                * comb(order, q)
                * powers[order - q][output][incoming]
                * derivatives[q][output][incoming]
                for q in range(1, order + 1)
            ))
    return rows


def determinant(rows):
    matrix = [[Fraction(value) for value in row] for row in rows]
    result = Fraction(1)
    for col in range(len(matrix)):
        pivot = next((row for row in range(col, len(matrix)) if matrix[row][col]), None)
        if pivot is None:
            return 0
        if pivot != col:
            matrix[col], matrix[pivot] = matrix[pivot], matrix[col]
            result = -result
        diagonal = matrix[col][col]
        result *= diagonal
        for row in range(col + 1, len(matrix)):
            ratio = matrix[row][col] / diagonal
            for idx in range(col + 1, len(matrix)):
                matrix[row][idx] -= ratio * matrix[col][idx]
    return result


def check_size(size):
    root = 0
    opposite = (size - 1) // 2
    pairs = [(root, source) for source in range(size)]
    rows = response_rows(size, 2 * size - 2, pairs)
    real_plus = response_rows(size, 2 * size - 2, pairs, real_seam=1)
    real_minus = response_rows(size, 2 * size - 2, pairs, real_seam=-1)
    assert real_plus == real_minus
    for key, row in real_plus.items():
        expected = rows[key] if key[0] % 2 else [0] * size
        assert row == expected

    winding_keys = [
        (size - 1, root, source) for source in range(size - 1)
    ] + [(size + 1, root, root)]
    winding_det = determinant([rows[key] for key in winding_keys])
    assert winding_det != 0

    if size == 3:
        neutral_row = rows[(3, root, 1)]
        assert neutral_row == [-6] * size
        assert all(len(set(row)) == 1 for (order, _, _), row in rows.items() if order % 2)
        neutral_rank = 1
        neutral_det = neutral_row[0]
    else:
        neutral_keys = [
            (2 * distance - 1, root, source)
            for distance in range(2, opposite + 1)
            for source in (distance, size - distance)
        ] + [(3, root, 1), (size, root, opposite)]
        neutral_det = determinant([
            rows[key][:opposite] + rows[key][opposite + 1:] for key in neutral_keys
        ])
        assert neutral_det != 0
        assert all(
            row[opposite] == row[opposite - 1]
            for (order, _, _), row in rows.items()
            if order % 2
        )
        neutral_rank = size - 1

    result = neutral_rank, size, neutral_det, winding_det
    print(f"L={size}: neutral rank {neutral_rank}, winding rank {size}, "
          f"combined rank {neutral_rank + size}, minors {neutral_det}, {winding_det}")
    return result


def check_odd_ring_settings():
    for size in (3, 5, 7, 9):
        check_size(size)
        if size > 3:
            check_all_outputs(size)


def check_all_outputs(size):
    pairs = [(site, source) for site in range(size)
             for source in (site, (site + 2) % size)]
    rows = response_rows(size, size - 1, pairs)
    for site in range(size):
        neutral = rows[(3, site, (site + 2) % size)]
        winding = rows[(size - 1, site, site)]
        assert neutral == [6 * int(bond == site) for bond in range(size)]
        assert winding == [4 * int(bond != (site - 1) % size) for bond in range(size)]
    print(f"L={size}, all outputs: neutral and winding ranks {size}, combined rank {2 * size}")


if __name__ == "__main__":
    check_odd_ring_settings()
