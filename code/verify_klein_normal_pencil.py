#!/usr/bin/env python3
"""Two quadratic normal families on the same-completion Klein curve.

Exact QQ(t) normality and shift identities are checked in degrees <= 3.
At c=123/196, their three quartic products are independently checked to
span the previously computed quartic-center lifting kernel.  Global
regularity over the local DVR is proved in the paper from the known AS
fiber and these identities; it is not inferred from truncated dimensions.

The optional --geometry-at-two computation checks the point scheme of
the two-normal-element quotient after the explicit Klein cocycle twist.
It does not identify the whole quotient with an elliptic section algebra.

The separate --as-at-two mode never uses the special AS fiber c or its
centers.  It certifies the finite inputs for two normal regularity tests,
the elliptic-graph section-algebra theorem, and the dimension-four
central-depth Koszul criterion.  The all-degree mathematical implications
are proved in the paper, not inferred from truncated dimensions.

as-decidability, 2026-12-10 / v0.19.
"""

import argparse
from functools import reduce
import hashlib
from itertools import combinations, combinations_with_replacement, product
import json
from math import comb
from operator import xor
from pathlib import Path
from time import perf_counter

import sympy as sp

import verify_indexed_klein_certificate as point
import verify_klein_center_obstruction as obstruction
import verify_klein_euler_derivations as euler
import verify_klein_family as family


def normal_families(parameter):
    """Four-periodic polynomial representatives q_0,q_1 (indexed by position)."""
    t = parameter
    first = [
        {(1, 3): -42*(5*t-2), (2, 0): -42*(2*t-1), (3, 1): -14*(21*t-25)},
        {(1, 3): 203, (2, 0): 21*(2*t-1), (3, 1): -21},
        {(1, 2): -42*(5*t-2), (2, 1): -42*(2*t-1), (3, 0): -14*(21*t-25)},
        {(1, 2): -58, (2, 1): -166, (3, 0): 2*(21*t-25)},
    ]
    second = [
        {(1, 2): 45*(5*t-2), (2, 1): 75*(3*t-4), (3, 0): 15*(25*t-14)},
        {(1, 2): -174, (2, 1): 36, (3, 0): -6*(25*t-14)},
        {(1, 3): 45*(5*t-2), (2, 0): 75*(3*t-4), (3, 1): 15*(25*t-14)},
        {(1, 3): 290, (2, 0): -50*(3*t-4), (3, 1): 210},
    ]
    return [[{word: sp.sympify(value) for word, value in component.items()}
             for component in normal] for normal in (first, second)]


def word_product(left, right):
    answer = {}
    for u, a in left.items():
        for v, b in right.items():
            answer[u+v] = answer.get(u+v, 0)+a*b
    return answer


def word_color(form):
    colors = {reduce(xor, word, 0) for word, value in form.items() if value}
    assert len(colors) == 1
    return next(iter(colors))


def reducer(basis, image):
    def reduce_form(position, form):
        degree = len(next(iter(form)))
        color = word_color(form)
        answer = sp.zeros(len(basis[position, degree, color]), 1)
        for word, coefficient in form.items():
            answer += coefficient*image(position, word)
        return answer.applyfunc(sp.cancel)
    return reduce_form


def encode_form(form):
    return [{'word': list(word), 'coefficient': str(coefficient)}
            for word, coefficient in sorted(form.items()) if coefficient]


def verify_shift(relations):
    """The prescribed letter permutations induce A -> A(2), with square id."""
    for p in range(4):
        shifted = []
        for _, row in relations[p]:
            target = [sp.Integer(0)]*16
            for address, coefficient in enumerate(row):
                a, b = divmod(address, 4)
                target[4*(a ^ (p % 2))+(b ^ ((p+1) % 2))] = coefficient
            shifted.append(target)
        original = sp.Matrix([row for _, row in relations[(p+2) % 4]])
        joined = original.col_join(sp.Matrix(shifted))
        assert original.to_DM().rank() == joined.to_DM().rank() == 6


def normality_matrix(basis, image, initial_color):
    colors = [initial_color, initial_color, initial_color ^ 1, initial_color ^ 1]
    dimensions = [len(basis[p, 2, colors[p]]) for p in range(4)]
    offsets = [sum(dimensions[:p]) for p in range(5)]
    rows = []
    for p, a in product(range(4), repeat=2):
        following = (p+1) % 4
        left = sp.Matrix.hstack(*(image(p, (a,)+word)
                                 for word in basis[following, 2, colors[following]]))
        right = sp.Matrix.hstack(*(image(p, word+(a ^ (p % 2),))
                                  for word in basis[p, 2, colors[p]]))
        row = sp.zeros(left.rows, offsets[-1])
        row[:, offsets[following]:offsets[following+1]] = left
        row[:, offsets[p]:offsets[p+1]] -= right
        rows.append(row)
    return sp.Matrix.vstack(*rows), colors, offsets


def compute_certificate(report=lambda _: None):
    parameter, tensor = obstruction.same_completion_curve()
    relations = point.relations_from_gram(sp.Matrix(16, 16, list(tensor)))
    verify_shift(relations)
    basis, image = point.paths(relations, 3)
    reduce_form = reducer(basis, image)
    normal = normal_families(parameter)
    normal_records = []
    for initial_color in range(4):
        matrix, colors, offsets = normality_matrix(basis, image, initial_color)
        rank = matrix.to_DM().rank()
        nullity = matrix.cols-rank
        assert nullity == [0, 0, 1, 1][initial_color]
        if initial_color >= 2:
            selected = normal[initial_color-2]
            vector = sp.Matrix.vstack(*(reduce_form(p, selected[p]) for p in range(4)))
            assert not vector.is_zero_matrix
            assert (matrix.to_DM()*vector.to_DM()).is_zero_matrix
        normal_records.append({
            'initial_color': initial_color, 'colors': colors,
            'shape': list(matrix.shape), 'rank': rank, 'nullity': nullity,
            'matrix_sha256': euler.matrix_digest(matrix)})
    for selected in normal:
        for p in range(4):
            shifted = {(word[0] ^ (p % 2), word[1] ^ ((p+1) % 2)): coefficient
                       for word, coefficient in selected[(p+2) % 4].items()}
            assert reduce_form(p, shifted) == reduce_form(p, selected[p])
    report('QQ(t): shift isomorphism, full normal pencil and shift invariance')

    c = obstruction.PARAMETER
    _, base_relations, _ = family.family_input(c)
    base_basis, base_image = point.paths(base_relations, 5)
    base_reduce = reducer(base_basis, base_image)
    specialized = normal_families(c)
    products = [[word_product(specialized[a][p], specialized[b][(p+2) % 4])
                 for p in range(4)] for a, b in ((0, 0), (0, 1), (1, 1))]
    reverse = [word_product(specialized[1][p], specialized[0][(p+2) % 4])
               for p in range(4)]
    assert all(base_reduce(p, products[1][p]) == base_reduce(p, reverse[p])
               for p in range(4))
    for central in products:
        for p, a in product(range(4), repeat=2):
            assert (base_reduce(p, word_product(central[p], {(a,): sp.Integer(1)}))
                    == base_reduce(p, word_product({(a,): sp.Integer(1)},
                                                  central[(p+1) % 4])))
    center_coordinates = sp.zeros(5, 3)
    center_offset = 0
    for color in range(4):
        matrix = family.commuting_matrix(base_basis, base_image, color)
        centers = euler.rational_kernel(matrix)
        assert centers.cols == [3, 2, 0, 0][color]
        offsets = [sum(len(base_basis[p, 4, color]) for p in range(q))
                   for q in range(5)]
        if centers.cols:
            selected_rows = list(centers.T.to_DM().rref()[1])
            inverse = centers[selected_rows, :].inv()
            for j, central in enumerate(products):
                if word_color(central[0]) != color:
                    continue
                values = sp.Matrix.vstack(*(base_reduce(p, central[p]) for p in range(4)))
                coordinates = inverse*values[selected_rows, :]
                assert centers*coordinates == values
                center_coordinates[center_offset:center_offset+centers.cols, j] = coordinates
        center_offset += centers.cols
    expected_kernel = sp.Matrix([
        [sp.Rational(29452978383750, 111243553349257), 0, 0],
        [sp.Rational(292387050, 48011891821), 0, 0],
        [1, 0, 0], [0, 1, 0], [0, 0, 1]])
    assert center_coordinates.to_DM().rank() == 3
    assert center_coordinates.row_join(expected_kernel).to_DM().rank() == 3
    report('QQ at c: q0^2,q0*q1,q1^2 are independent and span the lifting kernel K')
    return {
        'field': 'QQ(t), QQ', 'special_parameter': str(c),
        'normal_families': [[encode_form(component) for component in selected]
                            for selected in normal],
        'normality_blocks': normal_records,
        'shift': 'letter a at position p maps to a xor (p mod 2), with position shifted by 2',
        'shift_relations_and_invariance_checked': True,
        'normal_products_at_c_in_center_basis': euler.serialize_matrix(center_coordinates),
        'normal_product_rank_at_c': 3,
        'normal_products_span_lifting_kernel_at_c': True,
        'scope': 'Degree <=3 exact identities over QQ(t), and quartic products and '
                 'commutators over QQ at c through degree five. Regularity over the '
                 'local DVR and the quotient Hilbert series use the mathematical '
                 'proof and the independently certified AS fiber c. This is not '
                 'an independent AS recognition theorem for all closed fibers.'}


def monomials(variables, degree):
    return [sp.prod(variables[i] for i in indices)
            for indices in combinations_with_replacement(range(len(variables)), degree)]


def coefficient_matrix(polynomials, variables, degree):
    words = monomials(variables, degree)
    return sp.Matrix([[sp.Poly(polynomial, *variables).coeff_monomial(word)
                       for word in words] for polynomial in polynomials])


def geometry_at_two(report=lambda _: None):
    """A point-scheme computation, with no section-algebra identification."""
    parameter, tensor = obstruction.same_completion_curve()
    gram = sp.Matrix(16, 16, list(tensor)).subs(parameter, 2)
    relations = point.relations_from_gram(gram)
    normal = normal_families(sp.Integer(2))
    quotient = [[(color, list(row)) for color, row in component] for component in relations]
    for selected in normal:
        for p in range(4):
            row = [sp.Integer(0)]*16
            for (a, b), coefficient in selected[p].items():
                row[4*a+b] += coefficient
            quotient[p].append((word_color(selected[p]), row))
    x = sp.symbols('x0:4')

    def evaluation(position, twist, side=0):
        rows = []
        for _, row in quotient[position]:
            if twist:
                row = [value*(-1)**((a & 1)*(b >> 1))
                       for (a, b), value in zip(product(range(4), repeat=2), row)]
            matrix = sp.Matrix(4, 4, row)
            rows.append(((matrix.T if side == 0 else matrix)*sp.Matrix(x)).T)
        return sp.Matrix.vstack(*rows)

    plain, twisted = evaluation(0, False), evaluation(0, True)
    records = {}
    for name, matrix in [('untwisted_quotient', plain), ('klein_cocycle_twist', twisted)]:
        minors = [matrix[list(rows), :].det(method='domain-ge')
                  for rows in combinations(range(8), 4)]
        coefficients = coefficient_matrix(minors, x, 4)
        records[name] = {'minor_rank': coefficients.to_DM().rank()}
        if name == 'untwisted_quotient':
            assert records[name]['minor_rank'] == 35
        else:
            q0 = x[0]**2+sp.Rational(21, 8)*x[2]**2-sp.Rational(83, 4)*x[3]**2
            q1 = x[1]**2+sp.Rational(15, 4)*x[2]**2-sp.Rational(51, 2)*x[3]**2
            comparison = coefficient_matrix([q*m for q in (q0, q1)
                                             for m in monomials(x, 2)], x, 4)
            assert coefficients.to_DM().rank() == 19
            assert comparison.to_DM().rank() == 19
            assert coefficients.col_join(comparison).to_DM().rank() == 19
            # All four discriminant roots of the diagonal pencil are distinct.
            u, v = sp.symbols('u v')
            discriminant = u*v*(21*u+30*v)*(-83*u-102*v)
            assert sp.Poly(discriminant.subs(v, 1), u).discriminant() != 0
            assert sp.Poly(discriminant.subs(u, 1), v).discriminant() != 0
            records[name].update({
                'quadrics': [str(q0), str(q1)],
                'quartic_minor_span_equals_quadratic_ideal_degree_four': True,
                'diagonal_pencil_discriminant_up_to_scalar': str(discriminant),
                'smooth_complete_intersection': True})
        report(f'{name}: quartic minor coefficient rank {records[name]["minor_rank"]}')

    # Recover both elliptic curves at every position.  Full cubic-minor rank
    # proves that the evaluation rank never drops below three, so the two
    # projections of each bilinear correspondence are isomorphisms.
    diagonal_quadrics = [
        [-204*x[0]**2+166*x[1]**2+87*x[2]**2,
         -30*x[0]**2+21*x[1]**2+87*x[3]**2],
        [108*x[0]**2-830*x[1]**2+216*x[2]**2,
         54*x[0]**2-357*x[1]**2+216*x[3]**2],
        [-204*x[0]**2+166*x[1]**2+87*x[2]**2,
         -30*x[0]**2+21*x[1]**2+87*x[3]**2],
        [-357*x[0]**2+54*x[1]**2+216*x[2]**2,
         -830*x[0]**2+108*x[1]**2+216*x[3]**2],
    ]
    for quadrics in diagonal_quadrics:
        diagonal = [[sp.expand(q).coeff(variable, 2) for variable in x]
                    for q in quadrics]
        assert all(sp.Matrix(diagonal)[:, [a, b]].det() != 0
                   for a, b in combinations(range(4), 2))
    graph_records = []
    for position, side in product(range(4), range(2)):
        matrix = evaluation(position, True, side)
        cubics = [matrix[list(rows), list(columns)].det(method='domain-ge')
                  for rows in combinations(range(8), 3)
                  for columns in combinations(range(4), 3)]
        cubic_rank = coefficient_matrix(cubics, x, 3).to_DM().rank()
        assert cubic_rank == 20
        quartics = [matrix[list(rows), :].det(method='domain-ge')
                    for rows in combinations(range(8), 4)]
        coefficients = coefficient_matrix(quartics, x, 4)
        curve_index = (position+side) % 4
        comparison = coefficient_matrix(
            [q*m for q in diagonal_quadrics[curve_index]
             for m in monomials(x, 2)], x, 4)
        assert coefficients.to_DM().rank() == 19
        assert comparison.to_DM().rank() == 19
        assert coefficients.col_join(comparison).to_DM().rank() == 19
        graph_records.append({
            'position': position, 'projection': side, 'curve_index': curve_index,
            'cubic_minor_coefficient_rank': 20,
            'quartic_minor_coefficient_rank': 19,
            'quartic_ideal_span_verified': True})
    report('all four correspondences: both projections are graphs of elliptic isomorphisms')
    return {
        'parameter': '2', 'cocycle': 'mu(a,b)=(-1)^((a&1)*(b>>1))',
        'point_schemes': records,
        'elliptic_curve_quadrics_by_position': [[str(q) for q in qs]
                                               for qs in diagonal_quadrics],
        'all_diagonal_pencils_have_four_distinct_roots': True,
        'graph_certificates': graph_records,
        'scope': 'The original quotient has empty point scheme. Its Klein cocycle '
                 'twist has smooth elliptic quartics at all four positions, and '
                 'each bilinear correspondence is the graph of an isomorphism. '
                 'Both hyperplane line bundles have degree four. Equality with '
                 'a geometric section Z-algebra, all-degree Koszulity and a new '
                 'AS recognition certificate are not claimed.'}


def add_quadratic_family(relations, selected):
    """Add a four-periodic, color-homogeneous quadratic family."""
    result = [[(color, list(row)) for color, row in component]
              for component in relations]
    for p in range(4):
        row = [sp.Integer(0)]*16
        for (a, b), coefficient in selected[p].items():
            row[4*a+b] += coefficient
        result[p].append((word_color(selected[p]), row))
    return result


def arbitrary_quadratic_dual(relations):
    """The positive-index convention used by the maintained finite dual code."""
    result = []
    for component in relations:
        matrix = sp.Matrix([row for _, row in component])
        kernel = matrix.to_DM().nullspace().to_Matrix()
        target = []
        for row in kernel.tolist():
            colors = {a ^ b for (a, b), value in
                      zip(product(range(4), repeat=2), row) if value}
            assert len(colors) == 1
            target.append((next(iter(colors)), row))
        assert matrix.rows+len(target) == 16
        assert (matrix.to_DM()*kernel.T.to_DM()).is_zero_matrix
        result.append(target)
    return result


def assert_relation_ranks_and_colors(relations, expected_rank):
    for component in relations:
        matrix = sp.Matrix([row for _, row in component])
        assert matrix.rows == matrix.to_DM().rank() == expected_rank
        for color, row in component:
            assert {a ^ b for (a, b), value in
                    zip(product(range(4), repeat=2), row) if value} == {color}


def low_multiplication_certificate(basis, image, selected, label):
    """Both-sided injections in source degrees 0,1,2 at every position/color."""
    reduce_form = reducer(basis, image)
    records = []
    for degree, position, color, side in product(range(3), range(4), range(4), range(2)):
        source_position = (position+2) % 4 if side == 0 else position
        source = basis[source_position, degree, color]
        if not source:
            continue
        columns = []
        for word in source:
            if side == 0:
                form = word_product(selected[position], {word: sp.Integer(1)})
            else:
                form = word_product({word: sp.Integer(1)}, selected[(position+degree) % 4])
            columns.append(reduce_form(position, form))
        matrix = sp.Matrix.hstack(*columns)
        assert matrix.to_DM().rank() == len(source)
        records.append({
            'ambient': label, 'source_degree': degree, 'position': position,
            'source_color': color, 'side': 'left' if side == 0 else 'right',
            'source_dimension': len(source), 'target_dimension': matrix.rows,
            'rank': len(source), 'matrix_sha256': euler.matrix_digest(matrix)})
    return records


def compute_as_at_two_certificate(report=lambda _: None):
    """Independent finite certificate for the SAME-COMPLETION point t=2.

    No old-curve input, special point c, center-lifting kernel, or generic
    AS theorem occurs here.  C's geometric Koszulity is supplied by the
    accompanying elliptic-section theorem, using geometry_at_two below.
    """
    parameter, tensor = obstruction.same_completion_curve()
    gram = sp.Matrix(16, 16, list(tensor)).subs(parameter, 2)
    ambient = point.relations_from_gram(gram)
    normal = normal_families(sp.Integer(2))
    intermediate = add_quadratic_family(ambient, normal[0])
    quotient = add_quadratic_family(intermediate, normal[1])
    for relations, rank in ((ambient, 6), (intermediate, 7), (quotient, 8)):
        assert_relation_ranks_and_colors(relations, rank)
    verify_shift(ambient)
    ambient_basis, ambient_image = point.paths(ambient, 4)
    intermediate_basis, intermediate_image = point.paths(intermediate, 4)
    quotient_basis, _ = point.paths(quotient, 4)
    dimensions = {}
    for name, basis, expected in (
            ('A_same_completion_at_two', ambient_basis, [1, 4, 10, 20, 35]),
            ('B_quotient_q0', intermediate_basis, [1, 4, 9, 16, 25]),
            ('C_quotient_q0_q1', quotient_basis, [1, 4, 8, 12, 16])):
        values = [[sum(len(basis[p, degree, color]) for color in range(4))
                   for degree in range(5)] for p in range(4)]
        assert values == [expected]*4
        dimensions[name] = values
    ambient_reduce = reducer(ambient_basis, ambient_image)
    for selected in normal:
        for p in range(4):
            assert not ambient_reduce(p, selected[p]).is_zero_matrix
            mapped = {(a ^ (p % 2), b ^ ((p+1) % 2)): coefficient
                      for (a, b), coefficient in selected[p].items()}
            assert (ambient_reduce((p+2) % 4, mapped)
                    == ambient_reduce((p+2) % 4, selected[(p+2) % 4]))
            for a in range(4):
                left = word_product({(a,): sp.Integer(1)}, selected[(p+1) % 4])
                right = word_product(selected[p], {(a ^ (p % 2),): sp.Integer(1)})
                assert ambient_reduce(p, left) == ambient_reduce(p, right)
    for p in range(4):
        assert (ambient_reduce(p, word_product(normal[0][p], normal[1][(p+2) % 4]))
                == ambient_reduce(p, word_product(normal[1][p], normal[0][(p+2) % 4])))
    report('QQ at same-completion t=2: ranks 6/7/8, normality, involutive shift and commutation')

    multiplication = low_multiplication_certificate(
        ambient_basis, ambient_image, normal[0], 'A, q0')
    multiplication += low_multiplication_certificate(
        intermediate_basis, intermediate_image, normal[1], 'B=A/(q0), q1')
    report('all left/right normal injections in source degrees 0,1,2 certified')

    dual = arbitrary_quadratic_dual(ambient)
    dual_basis, dual_image = point.paths(dual, 5)
    dual_dimensions = [[sum(len(dual_basis[p, degree, color]) for color in range(4))
                        for degree in range(6)] for p in range(4)]
    assert dual_dimensions == [[1, 4, 6, 4, 1, 0]]*4
    pairings = point.frobenius_ranks(dual_basis, dual_image)
    report('all four finite quadratic duals 146410 and Frobenius pairings certified')
    geometry = geometry_at_two(report)
    return {
        'mode': 'independent same-completion AS certificate at t=2',
        'field': 'QQ', 'parameter': '2',
        'curve': 'same completion S_prime=S, not the old other-completion curve',
        'input_tensor': [str(value) for value in gram],
        'normal_families': [[encode_form(component) for component in selected]
                            for selected in normal],
        'relation_ranks_by_stage': [[6]*4, [7]*4, [8]*4],
        'all_relation_rows_have_one_klein_color': True,
        'shift_relations_invariance_and_normality_checked': True,
        'normal_families_commute_checked_in_degree_four': True,
        'finite_path_dimensions_through_four': dimensions,
        'low_multiplication_certificates': multiplication,
        'dual_dimensions_through_five': dual_dimensions,
        'dual_frobenius_pairing_ranks': pairings,
        'geometry_at_two': geometry,
        'theoretical_dependency_order': [
            'Eight-relation Klein-twisted quotient is the section Z-algebra of the '
            'certified smooth elliptic graph sequence; the degree-four section '
            'theorem gives its all-degree quadraticity, Koszulity and Hilbert series.',
            'Klein cocycle twisting preserves the graded bar complexes up to '
            'explicit nonzero scalar changes, hence the original C is Koszul.',
            'ine-general-regularity with the finite low injections gives q1 regular '
            'in B=A/(q0). Its two-row change-of-rings sequence bounds '
            't2(B)=2, t3(B)<=4; Koszulity of B is not assumed.',
            'ine-general-regularity with cutoff two now gives q0 regular in A.',
            'Two regular quadratic cuts give H_A=(1-z)^(-4). Commutation and the '
            'common involutive normalizing shift make q0^2,q1^2 a central regular pair.',
            'mic-depth-two, mic-four-dimensional-koszul and the verified finite '
            '14641 Frobenius dual give the binomial AS conclusion.'
        ],
        'scope': 'Finite exact inputs for the independent AS proof at the '
                 'same-completion point t=2. The AS fiber c, its quartic centers, '
                 'generic AS regularity, and the old curve AS locus are not inputs. '
                 'All-degree claims follow from the stated mathematical theorems; '
                 'this script does not formally verify those theorems.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    parser.add_argument('--geometry-at-two', action='store_true')
    parser.add_argument('--as-at-two', action='store_true',
                        help='independent finite inputs for AS recognition at same-completion t=2')
    args = parser.parse_args()
    started = perf_counter()
    def report(message):
        print(f'{perf_counter()-started:.3f}s: {message}', flush=True)
    certificate = (compute_as_at_two_certificate(report) if args.as_at_two
                   else compute_certificate(report))
    if args.geometry_at_two and not args.as_at_two:
        certificate['geometry_at_two'] = geometry_at_two(report)
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    summary = ({'mode': 'independent same-completion AS inputs at two',
                'source_degree_cutoff': 2, 'ambient_degree_cutoff': 4,
                'dual_degree_cutoff': 5} if args.as_at_two else
               {'normal_pencil_dimension': 2, 'normal_product_rank_at_c': 3,
                'geometry_at_two': args.geometry_at_two})
    print(json.dumps({'status': 'PASS', 'elapsed_seconds': round(perf_counter()-started, 3),
                      **summary, 'certificate_sha256': digest}, indent=2))


if __name__ == '__main__':
    main()
