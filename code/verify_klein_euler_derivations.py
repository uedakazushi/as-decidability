#!/usr/bin/env python3
"""Exact degree-four S-derivations at the maintained Klein point t=2.

as-decidability, 2026-12-10 / v0.17.

The folded algebra has four vertices and four degree-one arrows at
each vertex.  A degree-four derivation vanishing on S=QQ^4 sends each
arrow from p to p+1 to a length-five path with the same endpoints.
It descends to the quadratic quotient exactly when its value on every
defining relation is zero in degree six.  These are finite exact QQ
equations, split into the four Klein characters.

The input is reconstructed from verify_klein_family.family_input(2).
This is the opposite-rank-ten point r, not the opposite-rank-sixteen
point t used in nc-p3's earlier Euler derivation certificate.  No Euler
rank result from that other point is an input here.

The usual quotient by inner S-derivations is computed using diagonal
degree-four paths.  Central multiples of the Euler derivation are
formed from the kernel of that same inner-derivation map and checked
against all relation equations.  No floating-point rank is used.

With --period-two, certify the AS point 123/196 instead.  Its outer
derivation space has dimension seven, and a universal linear syzygy
shows that evaluation at any single quartic center has rank at most
six.  An alternating rank-two normal form determines all single and
joint evaluation ranks; evaluation at just z0,z1 is injective.  This
mode preserves exact QQ representatives, the five center forms, and
the compressed degree-eight action matrices in its optional JSON.
"""

import argparse
from functools import cache, reduce
import hashlib
from itertools import combinations_with_replacement, product
import json
from math import comb
from operator import xor
from pathlib import Path
from time import perf_counter

import sympy as sp

import verify_klein_family as family
import verify_indexed_klein_certificate as point


def one_corner_paths(relations, maximum=8):
    """Exact word quotients ending at vertex zero, with every relation.

    Only one quarter of the full folded path computation is needed to
    evaluate central elements in e_0 B_8 e_0.  For each degree n the
    starting vertex is -n mod 4.  The recursion is identical to paths().
    """
    basis = {(0, 0, h): [()] if h == 0 else [] for h in range(4)}
    prepend = {}

    @cache
    def image(position, word):
        assert (position+len(word)) % 4 == 0
        if not word:
            return sp.ones(1, 1)
        h = reduce(xor, word, 0)
        return prepend[position, len(word), h, word[0]]*image((position+1) % 4, word[1:])

    for degree in range(1, maximum+1):
        position = (-degree) % 4
        for h in range(4):
            words = [(a,)+word for a in range(4)
                     for word in basis[(position+1) % 4, degree-1, h ^ a]]
            offsets = [sum(word[0] < a for word in words) for a in range(5)]
            rows = []
            if degree >= 2:
                for relation_color, relation in relations[position]:
                    for tail in basis[(position+2) % 4, degree-2, h ^ relation_color]:
                        row = sp.zeros(1, len(words))
                        for address, coefficient in enumerate(relation):
                            if coefficient:
                                a, b = divmod(address, 4)
                                row[:, offsets[a]:offsets[a+1]] += coefficient*image(
                                    (position+1) % 4, (b,)+tail).T
                        rows.append(row)
            matrix = sp.Matrix.vstack(*rows) if rows else sp.zeros(0, len(words))
            reduced, pivots = matrix.to_DM().rref()
            reduced = reduced.to_Matrix()
            free = [j for j in range(len(words)) if j not in pivots]
            projection = sp.zeros(len(free), len(words))
            for i, j in enumerate(free):
                projection[i, j] = 1
            for i, j in enumerate(pivots):
                projection[:, j] = -reduced[i, free].T
            basis[position, degree, h] = [words[j] for j in free]
            for a in range(4):
                prepend[position, degree, h, a] = projection[:, offsets[a]:offsets[a+1]]
    return basis, image, prepend


def rational_kernel(matrix):
    rows = matrix.to_DM().nullspace().to_Matrix()
    result = sp.zeros(matrix.cols, rows.rows)
    for j in range(rows.rows):
        scale = next(value for value in reversed(list(rows.row(j))) if value)
        result[:, j] = rows.row(j).T/scale
    assert (matrix.to_DM()*result.to_DM()).is_zero_matrix
    return result


def arrow_coordinates(basis, character):
    """Coordinates for all D(x_{p,a}), ordered by p,a and the path basis."""
    entries, offsets = [], {}
    for p, letter in product(range(4), repeat=2):
        begin = len(entries)
        entries.extend((p, letter, word) for word in basis[p, 5, character ^ letter])
        offsets[p, letter] = (begin, len(entries))
    return entries, offsets


def derivation_matrix(relations, basis, image, character):
    entries, offsets = arrow_coordinates(basis, character)
    row_labels = []
    block_offsets = {}
    for p in range(4):
        for r, (relation_color, _) in enumerate(relations[p]):
            begin = len(row_labels)
            row_labels.extend((p, r, word) for word in basis[p, 6, character ^ relation_color])
            block_offsets[p, r] = (begin, len(row_labels))
    matrix = sp.zeros(len(row_labels), len(entries))

    # Cache the exact maps A_5 -> A_6 given by right and left arrows.
    right, left = {}, {}
    for p, letter, h in product(range(4), repeat=3):
        right[p, letter, h] = sp.Matrix.hstack(*[
            image(p, word+(letter,)) for word in basis[p, 5, h]])
        left[p, letter, h] = sp.Matrix.hstack(*[
            image(p, (letter,)+word) for word in basis[(p+1) % 4, 5, h]])
    for p in range(4):
        for r, (_, relation) in enumerate(relations[p]):
            lo, hi = block_offsets[p, r]
            for address, coefficient in enumerate(relation):
                if not coefficient:
                    continue
                a, b = divmod(address, 4)
                begin, end = offsets[p, a]
                matrix[lo:hi, begin:end] += coefficient*right[p, b, character ^ a]
                begin, end = offsets[(p+1) % 4, b]
                matrix[lo:hi, begin:end] += coefficient*left[p, a, character ^ b]
    return matrix, entries, row_labels


def inner_and_euler(basis, image, character):
    entries, offsets = arrow_coordinates(basis, character)
    diagonal_paths = [(p, word) for p in range(4) for word in basis[p, 4, character]]
    inner = sp.zeros(len(entries), len(diagonal_paths))
    left_multiplication = sp.zeros(len(entries), len(diagonal_paths))
    for column, (p, word) in enumerate(diagonal_paths):
        for letter in range(4):
            begin, end = offsets[p, letter]
            value = image(p, word+(letter,))
            inner[begin:end, column] += value
            left_multiplication[begin:end, column] += value
            previous = (p-1) % 4
            begin, end = offsets[previous, letter]
            inner[begin:end, column] -= image(previous, (letter,)+word)
    centers = rational_kernel(inner)
    euler = (left_multiplication.to_DM()*centers.to_DM()).to_Matrix()
    return inner, centers, euler, diagonal_paths


def matrix_digest(matrix):
    encoded = json.dumps([[str(value) for value in matrix.row(i)]
                          for i in range(matrix.rows)], separators=(',', ':'))
    return hashlib.sha256(encoded.encode()).hexdigest()


def serialize_matrix(matrix):
    return [[str(value) for value in matrix.row(i)] for i in range(matrix.rows)]


def central_word_forms(centers, diagonal, character):
    result = []
    for column in range(centers.cols):
        positions = [{} for _ in range(4)]
        for i, (position, word) in enumerate(diagonal):
            if centers[i, column]:
                positions[position][word] = centers[i, column]
        result.append((character, positions))
    return result


def derivation_word_forms(vectors, entries):
    result = []
    for column in range(vectors.cols):
        positions = {(p, a): {} for p, a in product(range(4), repeat=2)}
        for i, (position, letter, word) in enumerate(entries):
            if vectors[i, column]:
                positions[position, letter][word] = vectors[i, column]
        result.append(positions)
    return result


def encode_center(character, positions):
    return {'character': character,
            'positions': [[{'word': list(word), 'coefficient': str(coefficient)}
                           for word, coefficient in sorted(part.items())]
                          for part in positions]}


def encode_derivation(positions):
    return [{'position': p, 'letter': a,
             'image': [{'word': list(word), 'coefficient': str(coefficient)}
                       for word, coefficient in sorted(positions[p, a].items())]}
            for p, a in product(range(4), repeat=2)]


def period_two_action_normal_form(U, evaluations, quadratic_form, product_coordinates):
    """Finite QQ identities giving every quartic-center evaluation rank.

    The mathematical conclusion uses one additional elementary argument:
    a nonzero product of two linear forms has quadratic rank at most two,
    so it cannot be a nonzero multiple of the unique rank-three relation.
    Consequently, multiplication by every nonzero quartic center is
    injective on the five-dimensional space of quartic centers.

    These are identities for actual derivations on central elements.
    A Poisson structure or realization by a deformation obstruction is
    not asserted here.
    """
    assert U.to_DM().rank() == 2
    K = rational_kernel(U)
    assert K.cols == 3
    k = sp.Matrix([sp.Rational(29452978383750, 111243553349257),
                   sp.Rational(292387050, 48011891821), 1, 0, 0])
    assert K == sp.Matrix.hstack(k, sp.eye(5)[:, 3], sp.eye(5)[:, 4])

    # B_ij = ev_zi(U_j).  All twenty-five degree-eight central vectors
    # are multiples of Theta, which is independent of all quartic products.
    values = {(i, j): evaluations[i]*U[:, j]
              for i in range(5) for j in range(5)}
    assert all(values[i, j] == -values[j, i]
               for i in range(5) for j in range(5))
    theta = values[0, 1]
    assert theta[14] != 0
    beta = sp.Matrix(5, 5, lambda i, j: values[i, j][14]/theta[14])
    assert all(values[i, j] == beta[i, j]*theta
               for i in range(5) for j in range(5))
    assert beta.to_DM().rank() == 2 and (beta*K).is_zero_matrix
    assert beta[0, 1] == 1 and beta[0, 2] == -k[1] and beta[1, 2] == k[0]
    assert quadratic_form.to_DM().rank() == 3
    assert (beta*quadratic_form).is_zero_matrix
    assert product_coordinates.to_DM().rank() == 14
    assert product_coordinates.row_join(theta).to_DM().rank() == 15

    # Nonzero projection to the two non-Euler HH1 coordinates proves
    # HH1 = Euler(V) direct sum im(U), without choosing inner representatives.
    extra_minor = U[5:7, 0:2].det()
    assert extra_minor != 0
    X, Y = U[:, 1], -U[:, 0]
    hh_basis = sp.eye(7)[:, :5].row_join(X).row_join(Y)
    assert hh_basis.det() != 0

    # The rank-three quadratic relation belongs to Sym^2(K).  It splits
    # over QQ: in the new quartic basis x,y,C,A,B it is lambda*(C^2-A*B).
    lam = quadratic_form[2, 2]
    assert lam != 0 and quadratic_form[4, 4] == 1
    discriminant_root = sp.sqrt(quadratic_form[3, 4]**2-quadratic_form[3, 3])
    assert discriminant_root.is_Rational
    mu_plus = quadratic_form[3, 4]+discriminant_root
    mu_minus = quadratic_form[3, 4]-discriminant_root
    assert mu_plus == sp.Rational(36125846, 14341933)
    assert mu_minus == -sp.Rational(7155298, 6242343)
    ca = sp.Matrix([0, 0, 0, mu_plus, 1])
    cb = -sp.Matrix([0, 0, 0, mu_minus, 1])/lam
    T = sp.Matrix.hstack(sp.eye(5)[:, 0], sp.eye(5)[:, 1], k, ca, cb)
    assert T.det() != 0
    normal_quadric = T.inv()*quadratic_form*T.inv().T/lam
    expected_quadric = sp.zeros(5)
    expected_quadric[2, 2] = 1
    expected_quadric[3, 4] = expected_quadric[4, 3] = -sp.Rational(1, 2)
    assert normal_quadric == expected_quadric
    normal_beta = T.T*beta*T
    expected_beta = sp.zeros(5)
    expected_beta[0, 1], expected_beta[1, 0] = 1, -1
    assert normal_beta == expected_beta
    new_evaluations = [sum((T[j, i]*evaluations[j] for j in range(5)), sp.zeros(15, 7))
                       for i in range(5)]
    for i, matrix in enumerate(new_evaluations):
        assert matrix*X == (theta if i == 0 else sp.zeros(15, 1))
        assert matrix*Y == (theta if i == 1 else sp.zeros(15, 1))
    assert [matrix.to_DM().rank() for matrix in new_evaluations] == [6, 6, 5, 5, 5]
    assert evaluations[0].col_join(evaluations[1]).to_DM().rank() == 7
    return {
        'U_rank': 2, 'U_kernel_basis_columns': serialize_matrix(K),
        'Euler_and_U_direct_sum_minor': str(extra_minor),
        'alternating_form_beta': serialize_matrix(beta), 'beta_rank': 2,
        'B_identity': 'E_i U_j = beta_ij Theta; Theta = E_0 U_1',
        'theta_coordinates_in_fourteen_products_plus_eta': serialize_matrix(theta),
        'theta_normalized_eta_coefficient_one': serialize_matrix(theta/theta[14]),
        'beta_times_quadric_is_zero': True,
        'new_quartic_basis_order': ['x', 'y', 'C', 'A', 'B'],
        'new_quartic_basis_columns': serialize_matrix(T),
        'quadric_scale_lambda': str(lam),
        'normalized_quadric': 'C^2 - A*B',
        'normalized_quadric_matrix': serialize_matrix(normal_quadric),
        'normalized_beta': serialize_matrix(normal_beta),
        'X_and_Y_HH1_columns': serialize_matrix(X.row_join(Y)),
        'X_Y_values_on_new_quartic_basis': [['Theta', '0', '0', '0', '0'],
                                           ['0', 'Theta', '0', '0', '0']],
        'new_basis_individual_evaluation_ranks': [6, 6, 5, 5, 5],
        'two_center_joint_evaluation_rank_z0_z1': 7,
        'rank_strata_consequences': {
            'zero_center': 0, 'nonzero_center_in_K': 5, 'center_outside_K': 6,
            'K': 'span(C,A,B) = ker U = radical beta = image quadric',
            'single_kernel_in_K': 'im U = span(X,Y)',
            'single_kernel_outside_K': 'span(U(g))',
            'nonzero_tuple_joint_rank': '5 + dim span(images in V/K)',
            'two_center_joint_injectivity': 'beta(g,h) != 0'},
        'scope': 'Finite matrix identities, with all-center conclusions deduced '
                 'in the paper using injectivity of quartic multiplication and '
                 'Theta independence. No Poisson extension, Jacobi identity, '
                 'or realized deformation obstruction is inferred.'}


def compute_period_two_certificate(report=lambda _: None):
    """A contrasting AS point where every single quartic evaluation fails.

    All conclusions are in characteristic zero.  Relation matrices are
    built over QQ.  Reduction modulo 1009 supplies upper bounds on their
    QQ kernels; explicit QQ inner/Euler vectors and, in character zero,
    a full QQ kernel supply matching lower bounds.  Center evaluations
    and their universal linear syzygy are then computed over QQ only.

    Evaluation is performed at corner zero.  The algebra at 123/196 is
    independently certified AS in the paper.  A central element with
    zero component at one vertex is zero: propagate around the cycle
    using centrality and vanishing of the left simple socles.  Thus
    corner restriction is injective on centers.  This is the only
    all-degree input needed to interpret the corner identities globally.
    """
    parameter, prime = sp.Rational(123, 196), 1009
    gram, relations, second = family.family_input(parameter)
    opposite = sp.Matrix(16, 16, lambda row, column:
                         gram[4*(row//4)+column//4, 4*(row % 4)+column % 4])
    assert opposite.to_DM().rank() == 8
    basis, image = point.paths(relations, 6)
    dimensions = [[sum(len(basis[p, n, h]) for h in range(4))
                   for n in range(7)] for p in range(4)]
    assert dimensions == [[comb(n+3, 3) for n in range(7)]]*4
    report('period-two point: all QQ path quotients through degree six reconstructed')
    records, centers, extras = [], [], None
    for character in range(4):
        matrix, entries, _ = derivation_matrix(relations, basis, image, character)
        inner, center, euler, diagonal = inner_and_euler(basis, image, character)
        assert (matrix.to_DM()*inner.to_DM()).is_zero_matrix
        assert (matrix.to_DM()*euler.to_DM()).is_zero_matrix
        inner_rank, euler_rank = inner.to_DM().rank(), euler.to_DM().rank()
        joint = inner.row_join(euler)
        joint_rank = joint.to_DM().rank()
        modular_rows = [[point.residue(value, prime) for value in row]
                        for row in matrix.tolist()]
        free, _ = point.quotient_projection(modular_rows, matrix.cols, prime)
        derivation_upper_bound = len(free)
        if character == 0:
            kernel = rational_kernel(matrix)
            assert kernel.cols == 38 and kernel.to_DM().rank() == 38
            derivation_lower_bound = kernel.cols
            joint_pivots = list(joint.to_DM().rref()[1])
            joint_basis = joint[:, joint_pivots]
            pivots = list(joint_basis.row_join(kernel).to_DM().rref()[1])
            chosen = [i-joint_basis.cols for i in pivots if i >= joint_basis.cols]
            extra_vectors = kernel[:, chosen]
            assert extra_vectors.cols == 2
            assert joint_basis.row_join(extra_vectors).to_DM().rank() == 38
            extras = derivation_word_forms(extra_vectors, entries)
        else:
            derivation_lower_bound = joint_rank
        assert derivation_lower_bound == derivation_upper_bound
        centers.extend(central_word_forms(center, diagonal, character))
        records.append({
            'character': character, 'unknowns': matrix.cols,
            'relation_equations': matrix.rows,
            'modular_prime': prime, 'modular_relation_rank': matrix.cols-len(free),
            'QQ_derivation_lower_bound': derivation_lower_bound,
            'QQ_derivation_dimension': derivation_lower_bound,
            'QQ_inner_rank': inner_rank, 'QQ_Euler_rank': euler_rank,
            'QQ_inner_plus_Euler_rank': joint_rank,
            'QQ_HH1_dimension': derivation_lower_bound-inner_rank,
            'QQ_Euler_gap': derivation_lower_bound-joint_rank,
            'relation_matrix_sha256': matrix_digest(matrix)})
        report(f'period-two character {character}: QQ Der={derivation_lower_bound}, '
               f'Inn={inner_rank}, Euler={euler_rank}')
    assert [row['QQ_derivation_dimension'] for row in records] == [38, 40, 32, 32]
    assert [row['QQ_HH1_dimension'] for row in records] == [5, 2, 0, 0]
    assert len(centers) == 5 and len(extras) == 2
    assert [h for h, _ in centers] == [0, 0, 0, 1, 1]

    corner_basis, corner_image, _ = one_corner_paths(relations)
    assert all(corner_basis[key] == basis[key]
               for key in corner_basis if key[1] <= 6)
    corner_dimensions = [sum(len(corner_basis[(-n) % 4, n, h]) for h in range(4))
                         for n in range(9)]
    assert corner_dimensions == [comb(n+3, 3) for n in range(9)]
    report('period-two endpoint-zero QQ quotients through degree eight reconstructed')
    starts, total = {}, 0
    for character in range(4):
        starts[character] = (total, total+len(corner_basis[0, 8, character]))
        total += len(corner_basis[0, 8, character])

    def evaluate_word_polynomial(words, character):
        vector = sp.zeros(len(corner_basis[0, 8, character]), 1)
        for word, coefficient in words.items():
            if coefficient:
                vector += coefficient*corner_image(0, word)
        result = sp.zeros(total, 1)
        lo, hi = starts[character]
        result[lo:hi, 0] = vector
        return result

    def product_image(i, j):
        words = {}
        for u, coefficient in centers[i][1][0].items():
            for v, other in centers[j][1][0].items():
                words[u+v] = words.get(u+v, 0)+coefficient*other
        return evaluate_word_polynomial(words, centers[i][0] ^ centers[j][0])

    monomials = list(combinations_with_replacement(range(5), 2))
    products = sp.Matrix.hstack(*[product_image(i, j) for i, j in monomials])
    assert products.to_DM().rank() == 14
    quadratic_kernel = rational_kernel(products)
    assert quadratic_kernel.cols == 1
    quadratic_form = sp.zeros(5)
    for (i, j), coefficient in zip(monomials, list(quadratic_kernel[:, 0])):
        quadratic_form[i, j] = quadratic_form[j, i] = (
            coefficient if i == j else coefficient/2)
    assert quadratic_form.to_DM().rank() == 3
    report('period-two quartic products: rank fourteen, unique quadratic relation of rank three')

    extra_values = []
    for character, positions in centers:
        for derivation in extras:
            words = {}
            for word, coefficient in positions[0].items():
                for slot, letter in enumerate(word):
                    for inserted, other in derivation[slot, letter].items():
                        result_word = word[:slot]+inserted+word[slot+1:]
                        words[result_word] = words.get(result_word, 0)+coefficient*other
            extra_values.append(evaluate_word_polynomial(words, character))
    all_values = products.row_join(sp.Matrix.hstack(*extra_values))
    pivots = list(all_values.to_DM().rref()[1])
    assert pivots == list(range(14))+[15]
    image_basis = all_values[:, pivots]
    selected_rows = list(image_basis.T.to_DM().rref()[1])
    image_coordinates = image_basis[selected_rows, :].inv()*all_values[selected_rows, :]
    assert image_basis*image_coordinates == all_values
    assert image_basis.cols == 15

    # HH1 basis: z0*eu,...,z4*eu,D5,D6.  The first fourteen output
    # coordinates are z_i*z_j for monomials[0:14]; the last is D5(z0).
    # The latter is an additional central degree-eight vector, proved
    # independent of all quartic-center products by the pivot calculation.
    evaluations = []
    for center_index in range(5):
        columns = [4*image_coordinates[:, monomials.index(tuple(sorted((center_index, j))))]
                   for j in range(5)]
        columns.extend(image_coordinates[:, 15+2*center_index+j] for j in range(2))
        evaluations.append(sp.Matrix.hstack(*columns))
    individual_ranks = [matrix.to_DM().rank() for matrix in evaluations]
    assert individual_ranks == [6, 6, 6, 5, 5]
    assert sp.Matrix.vstack(*evaluations).to_DM().rank() == 7
    weights = [1, 2, 3, 5, 7]
    mixed_evaluation = sum((coefficient*matrix for coefficient, matrix in zip(weights, evaluations)),
                           sp.zeros(15, 7))
    assert mixed_evaluation.to_DM().rank() == 6

    # Let g(a)=sum a_j z_j.  Seek u_i(a)=sum_k u_ik a_k such that
    # (sum_j a_j ev_zj) u(a)=0.  There are 7*5 unknowns and 15*15
    # scalar equations, one for each output and quadratic monomial in a.
    syzygy_system = sp.zeros(225, 35)
    for monomial_index, (a, b) in enumerate(monomials):
        for output in range(15):
            for column in range(7):
                syzygy_system[15*monomial_index+output, 5*column+b] += evaluations[a][output, column]
                if a != b:
                    syzygy_system[15*monomial_index+output, 5*column+a] += evaluations[b][output, column]
    syzygies = rational_kernel(syzygy_system)
    assert syzygy_system.to_DM().rank() == 34 and syzygies.cols == 1
    syzygy_coefficients = sp.Matrix(7, 5, lambda i, j: syzygies[5*i+j, 0])
    assert syzygy_coefficients[6, 2] == 1
    assert syzygy_coefficients[:, 3:].is_zero_matrix
    assert syzygy_coefficients[3:5, :].is_zero_matrix
    # Verify the universal identity again in its coefficient-matrix form.
    for a, b in monomials:
        value = evaluations[a]*syzygy_coefficients[:, b]
        if a != b:
            value += evaluations[b]*syzygy_coefficients[:, a]
        assert value.is_zero_matrix
    report('period-two evaluations: universal linear syzygy; rank at most six for every quartic center')
    action_normal_form = period_two_action_normal_form(
        syzygy_coefficients, evaluations, quadratic_form, image_coordinates[:, :15])
    report('period-two action normal form: U rank two, Casimir quadric, exact rank strata')
    return {
        'parameter': str(parameter), 'field': 'QQ',
        'opposite_flattening_rank': 8,
        'S_prime': [[str(second[i, j]) for j in range(2)] for i in range(2)],
        'dimensions_A_through_six': dimensions,
        'endpoint_zero_dimensions_through_eight': corner_dimensions,
        'characters': records,
        'totals': {'derivation_dimension': 142, 'inner_rank': 135,
                   'HH1_degree_four_dimension': 7, 'Euler_rank': 5, 'Euler_gap': 2},
        'quartic_center_basis': [encode_center(h, positions) for h, positions in centers],
        'extra_derivations': [encode_derivation(derivation) for derivation in extras],
        'extra_derivation_kernel_columns': chosen,
        'HH1_basis_order': ['z0*Euler', 'z1*Euler', 'z2*Euler', 'z3*Euler', 'z4*Euler', 'D5', 'D6'],
        'central_product_monomials': [list(pair) for pair in monomials],
        'central_product_rank': 14,
        'central_quadratic_relation': serialize_matrix(quadratic_kernel),
        'central_quadratic_form_rank': 3,
        'center_action_image_span_rank': 15,
        'center_action_image_basis_columns': pivots,
        'image_coordinates': serialize_matrix(image_coordinates),
        'image_coordinates_verification_sha256': matrix_digest(all_values),
        'evaluation_matrices': [serialize_matrix(matrix) for matrix in evaluations],
        'individual_evaluation_ranks': individual_ranks,
        'joint_evaluation_rank': 7,
        'mixed_center_coefficients': weights, 'mixed_evaluation_rank': 6,
        'universal_syzygy_system_shape': [225, 35],
        'universal_syzygy_system_rank': 34,
        'universal_syzygy_coefficients': serialize_matrix(syzygy_coefficients),
        'universal_syzygy_normalization': 'coefficient of a2 in u6 equals 1',
        'universal_syzygy_system_sha256': matrix_digest(syzygy_system),
        'center_action_normal_form': action_normal_form,
        'scope': 'Exact characteristic-zero derivations, with modular rank upper '
                 'bounds matched by explicit QQ lower bounds. All center evaluations '
                 'and the universal syzygy are computed over QQ. The independently '
                 'known AS property at 123/196 makes restriction to one corner '
                 'injective on centers. Every single quartic-center evaluation on '
                 'HH1 has rank at most six, although their joint kernel is zero. '
                 'This is failure of sufficient criteria, not a claim that centers '
                 'fail to lift. The degree-eight center has at least one vector '
                 'outside products of quartic centers; its full dimension is not computed.'}


def compute_certificate(report=lambda _: None):
    _, relations, second = family.family_input(sp.Integer(2))
    basis, image = point.paths(relations, 6)
    dimensions = [[sum(len(basis[p, n, h]) for h in range(4))
                   for n in range(7)] for p in range(4)]
    assert dimensions == [[comb(n+3, 3) for n in range(7)]]*4
    report('all QQ path quotients through degree six reconstructed')
    records = []
    for character in range(4):
        matrix, entries, row_labels = derivation_matrix(relations, basis, image, character)
        report(f'character {character}: relation matrix {matrix.rows} x {matrix.cols} assembled')
        relation_rank = matrix.to_DM().rank()
        inner, centers, euler, diagonal = inner_and_euler(basis, image, character)
        inner_rank = inner.to_DM().rank()
        euler_rank = euler.to_DM().rank()
        joint = inner.row_join(euler)
        joint_rank = joint.to_DM().rank()
        assert (matrix.to_DM()*inner.to_DM()).is_zero_matrix
        assert (matrix.to_DM()*euler.to_DM()).is_zero_matrix
        derivation_dimension = len(entries)-relation_rank
        assert joint_rank <= derivation_dimension
        assert len(diagonal)-inner_rank == centers.cols
        record = {
            'character': character, 'unknowns': len(entries),
            'relation_equations': len(row_labels), 'relation_rank': relation_rank,
            'derivation_dimension': derivation_dimension,
            'diagonal_degree_four_dimension': len(diagonal),
            'center_dimension': centers.cols, 'inner_rank': inner_rank,
            'Euler_rank': euler_rank, 'inner_plus_Euler_rank': joint_rank,
            'HH1_degree_four_dimension': derivation_dimension-inner_rank,
            'Euler_gap': derivation_dimension-joint_rank,
            'relation_matrix_sha256': matrix_digest(matrix),
            'inner_matrix_sha256': matrix_digest(inner),
            'Euler_matrix_sha256': matrix_digest(euler)}
        records.append(record)
        report(f'character {character}: Der={derivation_dimension}, Inn={inner_rank}, '
               f'central Euler={euler_rank}, gap={record["Euler_gap"]}')
    assert [row['unknowns'] for row in records] == [224]*4
    assert [row['relation_equations'] for row in records] == [496, 496, 512, 512]
    assert [row['relation_rank'] for row in records] == [188, 184, 192, 192]
    assert [row['derivation_dimension'] for row in records] == [36, 40, 32, 32]
    assert [row['inner_rank'] for row in records] == [33, 38, 32, 32]
    assert [row['center_dimension'] for row in records] == [3, 2, 0, 0]
    assert [row['Euler_rank'] for row in records] == [3, 2, 0, 0]
    assert [row['Euler_gap'] for row in records] == [0]*4
    return {
        'parameter': 2, 'field': 'QQ',
        'S_prime': [[str(second[i, j]) for j in range(2)] for i in range(2)],
        'dimensions_A_through_six': dimensions,
        'dimensions_A_four_by_character': [[len(basis[p, 4, h]) for h in range(4)]
                                            for p in range(4)],
        'dimensions_A_five_by_character': [[len(basis[p, 5, h]) for h in range(4)]
                                            for p in range(4)],
        'dimensions_A_six_by_character': [[len(basis[p, 6, h]) for h in range(4)]
                                           for p in range(4)],
        'characters': records,
        'totals': {key: sum(row[key] for row in records) for key in
                   ('derivation_dimension', 'inner_rank', 'center_dimension',
                    'Euler_rank', 'inner_plus_Euler_rank',
                    'HH1_degree_four_dimension', 'Euler_gap')},
        'scope': 'Exact QQ derivations of internal degree four vanishing on S=QQ^4 '
                 'at the opposite-rank-ten Klein point t=2. All defining relations '
                 'are differentiated. No result at the separate opposite-rank-sixteen '
                 'point is used.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    parser.add_argument('--period-two', action='store_true',
                        help='certify 123/196, its two extra outer derivations, and all quartic evaluations')
    args = parser.parse_args()
    started = perf_counter()

    def report(message):
        print(f'{perf_counter()-started:.3f}s: {message}', flush=True)

    certificate = (compute_period_two_certificate(report) if args.period_two
                   else compute_certificate(report))
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'elapsed_seconds': round(perf_counter()-started, 3),
                      'totals': certificate['totals'], 'characters': certificate['characters'],
                      'certificate_sha256': digest}, indent=2))


if __name__ == '__main__':
    main()
