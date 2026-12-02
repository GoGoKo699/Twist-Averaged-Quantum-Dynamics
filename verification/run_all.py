"""Exact finite checks for the ring and line comparison."""

from collections import defaultdict
from fractions import Fraction
from math import comb, factorial


def propagated_vectors(length, occupations, seam_sign, onsite, bond_density, order):
    initial = tuple(sum(1 << site for site in occupied) for occupied in occupations)
    bonds = tuple((1 << site) | (1 << ((site + 1) % length)) for site in range(length))
    # Interior hops preserve Fock ordering. The seam crosses every other
    # occupied mode of that species in the chosen ordering.
    seam_weights = tuple(seam_sign * (-1) ** (len(occupied) - 1) for occupied in occupations)
    moments = [{initial: 1}]
    for _ in range(order):
        output = defaultdict(int)
        for state, coefficient in moments[-1].items():
            if onsite:
                pairs = (state[0] & state[1]).bit_count()
                output[state] += coefficient * pairs * onsite
            if bond_density:
                pairs = sum((state[0] & bond) == bond for bond in bonds)
                output[state] += coefficient * pairs * bond_density
            for index, bond in enumerate(bonds):
                for species, occupied in enumerate(state):
                    if (occupied & bond).bit_count() == 1:
                        hopping = seam_weights[species] if index == length - 1 else 1
                        moved = state[:species] + (occupied ^ bond,) + state[species + 1:]
                        output[moved] += coefficient * hopping
        moments.append({state: coefficient for state, coefficient in output.items() if coefficient})
    return moments


def measured_derivatives(moments, observable):
    order = len(moments) - 1
    out = [0] * (order + 1)
    # Real Hamiltonian and real diagonal measurement: the exact expectation is even.
    for degree in range(0, order + 1, 2):
        for left in range(degree + 1):
            right = degree - left
            sign = (-1) ** (((left - right) // 2) % 2)
            overlap = sum(
                amplitude * moments[right].get(state, 0)
                for state, amplitude in moments[left].items()
                if observable(state)
            )
            out[degree] += sign * comb(degree, left) * overlap
    return out


def first_difference(left, right):
    return next((degree for degree, (a, b) in enumerate(zip(left, right)) if a != b), None)


def density(state):
    return state[0] & 1


def doublon(state):
    return state[0] & state[1] & 1


def compare_with_cover(length, initial, onsite, bond_density, observables):
    order = 2 * length
    tiled = tuple(
        tuple(site + cell * length for cell in range(3) for site in occupied)
        for occupied in initial
    )
    cover = propagated_vectors(3 * length, tiled, 1, onsite, bond_density, order)
    positive = propagated_vectors(length, initial, 1, onsite, bond_density, order)
    negative = propagated_vectors(length, initial, -1, onsite, bond_density, order)
    for observable in observables:
        reference = measured_derivatives(cover, observable)
        plus = measured_derivatives(positive, observable)
        minus = measured_derivatives(negative, observable)
        averaged = [Fraction(a + b, 2) for a, b in zip(plus, minus)]
        yield first_difference(plus, reference), first_difference(averaged, reference)


def check_hubbard(length):
    cases = list(compare_with_cover(length, ((0,), (0,)), 2, 0, (density, doublon)))
    expected_periodic = length + length % 2
    assert cases == [(expected_periodic, 2 * length)] * 2
    print(f"Hubbard U=2, L={length}: density and doublon first differences {expected_periodic}, {2 * length}")


def check_bond_density():
    cases = list(compare_with_cover(4, ((0, 2),), 0, 2, (density,)))
    assert cases == [(4, 6)]
    print("Bond density V=2, L=4: periodic and averaged first differences 4, 6")


def path_return_series(distance, left_potential, right_potential):
    """Return-probability Taylor coefficients for one particle on an open path."""
    order = 2 * distance + 2
    state = [1] + [0] * distance
    amplitude_moments = [1]
    for _ in range(order):
        moved = [0] * (distance + 1)
        for site in range(distance):
            moved[site] += state[site + 1]
            moved[site + 1] += state[site]
        moved[0] += left_potential * state[0]
        moved[-1] += right_potential * state[-1]
        state = moved
        amplitude_moments.append(state[0])
    result = {}
    for degree in range(0, order + 1, 2):
        result[degree] = sum(
            Fraction(
                (-1) ** ((degree // 2 + k) % 2)
                * amplitude_moments[k] * amplitude_moments[degree - k],
                factorial(k) * factorial(degree - k),
            )
            for k in range(degree + 1)
        )
    return result


def check_correlated_caps():
    for length in range(3, 8):
        distance = length - 2
        double = path_return_series(distance, 1, 1)
        left = path_return_series(distance, 1, 0)
        right = path_return_series(distance, 0, 1)
        zero = path_return_series(distance, 0, 0)
        mixed = {k: double[k] - left[k] - right[k] + zero[k] for k in double}
        order = 2 * distance + 2
        assert all(v == 0 for k, v in mixed.items() if k < order)
        assert mixed[order] == Fraction(4 * distance * (-1) ** distance, factorial(order))
    print("Correlated density caps, L=3 through 7: exact first mixed coefficient at 2L-2")


def product(left, right, max_order):
    out = defaultdict(Fraction)
    for (a, u), value_left in left.items():
        for (b, v), value_right in right.items():
            if a + b <= max_order:
                out[a + b, u + v] += value_left * value_right
    return {key: val for key, val in out.items() if val}


def walk_series(length):
    """Laurent and Taylor coefficients of the complex return amplitude for even L."""
    order = 2 * length
    amplitude = {}
    counts = {0: 1}
    for degree in range(order + 1):
        if degree % 2 == 0:
            for position, paths in counts.items():
                if position % length == 0:
                    amplitude[degree, position // length] = Fraction(
                        (-1) ** (degree // 2) * paths, factorial(degree)
                    )
        new_counts = defaultdict(int)
        for position, paths in counts.items():
            new_counts[position + 1] += paths
            new_counts[position - 1] += paths
        counts = new_counts
    return amplitude


def check_free_obstruction(length, p):
    order = 2 * length
    ring = walk_series(length)
    density_ring = product(ring, ring, order)
    doublon_ring = product(density_ring, density_ring, order)
    # A constant Fourier component represents the continuous flux average.
    # Independent image-site occupations give a separate line expression.
    image_probability = {}
    for winding in range(-2, 3):
        image = {(k, 0): c for (k, q), c in ring.items() if q == winding}
        image_probability[winding] = product(image, image, order)
    all_probabilities = defaultdict(Fraction)
    square_probabilities = defaultdict(Fraction)
    for probability in image_probability.values():
        for key, value in probability.items():
            all_probabilities[key] += value
        for key, value in product(probability, probability, order).items():
            square_probabilities[key] += value
    assert 2 * density_ring[length, 1] == Fraction(4 * (-1) ** (length // 2), factorial(length))
    assert 2 * density_ring[order, 2] == Fraction(4, factorial(order)) + Fraction(2, factorial(length) ** 2)
    assert density_ring[order, 0] == all_probabilities[order, 0]
    line_square = product(all_probabilities, all_probabilities, order)
    line_doublon = p * p * line_square[order, 0] + p * (1 - p) * square_probabilities[order, 0]
    assert p * doublon_ring[order, 0] - line_doublon == 4 * p * (3 - p) / factorial(length) ** 2


if __name__ == "__main__":
    if __package__:
        from .check_odd_ring_settings import check_odd_ring_settings
    else:
        from check_odd_ring_settings import check_odd_ring_settings

    for size in (4, 5, 6):
        check_hubbard(size)
    check_bond_density()
    check_correlated_caps()
    for size in (4, 6, 8):
        for probability in (Fraction(1, 3), Fraction(3, 5)):
            check_free_obstruction(size, probability)
        print(f"Free ring L={size}: density harmonics and constant doublon obstruction verified")
    check_odd_ring_settings()
