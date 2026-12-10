#!/usr/bin/env python3
"""Exact inputs for sequential quadratic-normal recognition.

A_lambda is the Jordan plane tensored with QQ[z,w]: yx=xy+lambda*x*x.
The chosen pencil is q0=x*x, q1=y*y. The second element is normal only
after the first quotient. Universal polynomial identities and all PBW
critical overlaps are checked over QQ[lambda]. Independent tensor-space
quotients at lambda=1 check A/B/C through degree four and A! through five.
A separate Heisenberg example verifies the failure of unrestricted Koszul
lifting across a central regular quadratic element.
The code does not prove the general recognition or change-of-rings theorem.

as-decidability, 2026-12-11 / v0.26.
"""

import argparse
from collections import defaultdict
from functools import lru_cache
import hashlib
from itertools import combinations, product
import json
from pathlib import Path
from time import perf_counter

import sympy as sp

from verify_geometric_incidence import X, graph_projection_certificate
from verify_sklyanin_cubic_certificate import echelon


LAMBDA = sp.Symbol('lambda')
LETTERS = 'xyzw'


def clean(polynomial):
    return {w: sp.expand(c) for w, c in polynomial.items() if sp.expand(c) != 0}


class NormalForms:
    def __init__(self, dual=False):
        self.dual = dual
        self.order = {1: 0, 0: 1, 2: 2, 3: 3} if dual else dict(enumerate(range(4)))

    def reducible(self, pair):
        return (self.dual and pair[0] == pair[1]) or self.order[pair[0]] > self.order[pair[1]]

    def step(self, word, position):
        a, b = word[position:position+2]
        assert self.reducible((a, b))
        prefix, suffix = word[:position], word[position+2:]
        if self.dual and a == b:
            return {prefix+(1, 0)+suffix: -LAMBDA} if a == 0 else {}
        result = {prefix+(b, a)+suffix: sp.Integer(-1 if self.dual else 1)}
        if not self.dual and (a, b) == (1, 0):
            result[prefix+(0, 0)+suffix] = LAMBDA
        return result

    @lru_cache(None)
    def word(self, word):
        for position in range(len(word)-1):
            if self.reducible(word[position:position+2]):
                return tuple(sorted(self.reduce(self.step(word, position)).items()))
        return ((word, sp.Integer(1)),)

    def reduce(self, polynomial):
        result = defaultdict(lambda: sp.Integer(0))
        for word, coefficient in polynomial.items():
            for reduced, scalar in self.word(word):
                result[reduced] += coefficient*scalar
        return clean(result)

    def multiply(self, left, right):
        result = defaultdict(lambda: sp.Integer(0))
        for u, a in left.items():
            for v, b in right.items():
                for word, coefficient in self.word(u+v):
                    result[word] += a*b*coefficient
        return clean(result)

    def relations(self):
        relations = []
        for pair in product(range(4), repeat=2):
            if self.reducible(pair):
                relation = defaultdict(lambda: sp.Integer(0), {pair: sp.Integer(1)})
                for word, scalar in self.step(pair, 0).items():
                    relation[word] -= scalar
                relations.append(clean(relation))
        return relations

    def basis(self, degree):
        return [word for word in product(range(4), repeat=degree)
                if all(not self.reducible(word[j:j+2]) for j in range(degree-1))]

    def critical_overlaps(self):
        checked = []
        for word in product(range(4), repeat=3):
            if self.reducible(word[:2]) and self.reducible(word[1:]):
                left = self.reduce(self.step(word, 0))
                right = self.reduce(self.step(word, 1))
                assert left == right, (word, left, right)
                checked.append(''.join(LETTERS[j] for j in word))
        return checked


def difference(left, right):
    result = defaultdict(lambda: sp.Integer(0), left)
    for word, coefficient in right.items():
        result[word] -= coefficient
    return clean(result)


def sigma(polynomial, amount, normal):
    answer = defaultdict(lambda: sp.Integer(0))
    for word, coefficient in polynomial.items():
        current = {(): coefficient}
        for letter in word:
            image = {(letter,): sp.Integer(1)}
            if letter == 1:
                image[(0,)] = amount
            current = normal.multiply(current, image)
        for result, scalar in current.items():
            answer[result] += scalar
    return clean(answer)


def relation_matrix(relations):
    return sp.Matrix([[r.get((i, j), 0) for i, j in product(range(4), repeat=2)]
                      for r in relations])


def numeric_relations(relations):
    return [{word: int(sp.sympify(c).subs(LAMBDA, 1)) for word, c in r.items()
             if sp.sympify(c).subs(LAMBDA, 1) != 0} for r in relations]


def tensor_dimensions(relations, maximum):
    """All positioned relations, using independent exact sparse elimination."""
    relations = numeric_relations(relations)
    dimensions = [1, 4]
    ranks = []
    for degree in range(2, maximum+1):
        indices = {word: i for i, word in enumerate(product(range(4), repeat=degree))}

        def rows():
            for position in range(degree-1):
                for left in product(range(4), repeat=position):
                    for right in product(range(4), repeat=degree-position-2):
                        for relation in relations:
                            yield {indices[left+word+right]: value
                                   for word, value in relation.items()}

        rank = len(echelon(rows()))
        dimensions.append(4**degree-rank)
        ranks.append({'degree': degree, 'relation_rank': rank})
    return {'dimensions': dimensions, 'full_tensor_relation_ranks': ranks}


def coordinates(polynomial, basis, parameter=None):
    assert set(polynomial).issubset(basis)
    result = [polynomial.get(word, sp.Integer(0)) for word in basis]
    if parameter is not None:
        result = [sp.sympify(c).subs(LAMBDA, parameter) for c in result]
    return sp.Matrix(result)


def serialize_polynomial(polynomial):
    return {''.join(LETTERS[i] for i in word): str(coefficient)
            for word, coefficient in sorted(polynomial.items())}


def heisenberg_lifting_obstruction():
    """The paper supplies an all-degree iterated-Ore-extension proof."""
    relations = [{(i, j): 1, (j, i): -1}
                 for i, j in ((0, 2), (0, 3), (1, 2), (1, 3))]
    relations.append({(0, 1): 1, (1, 0): -1,
                      (2, 3): -1, (3, 2): 1})
    q = {(0, 1): 1, (1, 0): -1}
    dual_relations = [{(i, i): 1} for i in range(4)]
    dual_relations.extend({(i, j): 1, (j, i): 1}
                          for i, j in combinations(range(4), 2))
    dual_relations.append({(0, 1): 1, (2, 3): 1})
    rm, dm = relation_matrix(relations), relation_matrix(dual_relations)
    assert rm.rank() == 5 and dm.rank() == 11
    assert rm*dm.T == sp.zeros(5, 11)
    finite = {'A': tensor_dimensions(relations, 4),
              'B': tensor_dimensions(relations+[q], 4),
              'dual': tensor_dimensions(dual_relations, 4)}
    dimensions = {name: result['dimensions'] for name, result in finite.items()}
    assert dimensions == {'A': [1, 4, 11, 24, 46],
                          'B': [1, 4, 10, 20, 35],
                          'dual': [1, 4, 5, 0, 0]}
    qm = relation_matrix([q])
    ranks = []
    for degree in (1, 2):
        inserted = sp.Matrix.vstack(*[sp.kronecker_product(sp.eye(4**j), rm,
                                      sp.eye(4**(degree-j)))
                                     for j in range(degree+1)])
        left = sp.kronecker_product(qm, sp.eye(4**degree))
        right = sp.kronecker_product(sp.eye(4**degree), qm)
        rank = inserted.to_DM().convert_to(sp.QQ).rank()
        assert sp.Matrix.vstack(inserted, left-right).to_DM().convert_to(sp.QQ).rank() == rank
        image_rank = sp.Matrix.vstack(inserted, left).to_DM().convert_to(sp.QQ).rank()-rank
        assert image_rank == dimensions['A'][degree]
        ranks.append({'source_degree': degree, 'both_multiplication_ranks': image_rank})
    euler_defect = sum((-1)**j*dimensions['dual'][j]*dimensions['A'][4-j]
                       for j in range(5))
    assert euler_defect == 5
    return {'relations_are_exact_quadratic_dual_annihilators': True,
            'finite_tensor_quotients': finite,
            'q_central_on_all_generators': True,
            'q_low_degree_injectivity': ranks,
            'degree_four_koszul_euler_defect': euler_defect,
            'scope': 'Finite QQ tensor quotients. Central regularity and the full Hilbert series follow from the paper iterated Ore presentation. The example does not satisfy the binomial-dual hypotheses of sequential recognition.'}


def compute_certificate(progress=lambda _: None):
    ambient, dual = NormalForms(), NormalForms(dual=True)
    ambient_overlaps, dual_overlaps = ambient.critical_overlaps(), dual.critical_overlaps()
    assert len(ambient_overlaps) == 4 and len(dual_overlaps) == 20
    ar, er = ambient.relations(), dual.relations()
    am, em = relation_matrix(ar), relation_matrix(er)
    assert am.shape == (6, 16) and em.shape == (10, 16)
    assert am*em.T == sp.zeros(6, 10)
    assert am.rank() == 6 and em.rank() == 10
    progress('universal overlaps: ambient 4, quadratic dual 20; orthogonality exact')

    q0, q1 = {(0, 0): sp.Integer(1)}, {(1, 1): sp.Integer(1)}
    for relation in ar:
        assert not sigma(relation, 2*LAMBDA, ambient)
    for letter in range(4):
        generator = {(letter,): sp.Integer(1)}
        assert sigma(sigma(generator, 2*LAMBDA, ambient), -2*LAMBDA, ambient) == generator
        assert ambient.multiply(generator, q0) == ambient.multiply(q0, sigma(generator, 2*LAMBDA, ambient))
    sigma_q1 = sigma(q1, 2*LAMBDA, ambient)
    assert sigma_q1 == {(1, 1): 1, (0, 1): 4*LAMBDA, (0, 0): 6*LAMBDA**2}
    assert ambient.multiply(q1, q0) == ambient.multiply(q0, sigma_q1)
    twice_y = sigma(sigma({(1,): sp.Integer(1)}, 2*LAMBDA, ambient), 2*LAMBDA, ambient)
    assert twice_y == {(1,): 1, (0,): 4*LAMBDA}

    # In B=A/(x^2) the PBW projection removes monomials containing x^2.
    def quotient_b(polynomial):
        return {word: c for word, c in polynomial.items() if word.count(0) < 2}

    for letter in range(4):
        generator = {(letter,): sp.Integer(1)}
        commutator = difference(ambient.multiply(generator, q1), ambient.multiply(q1, generator))
        assert not quotient_b(commutator)

    y2x = dict(ambient.word((1, 1, 0)))
    assert y2x == {(0, 1, 1): 1, (0, 0, 1): 2*LAMBDA, (0, 0, 0): 2*LAMBDA**2}
    cubic_basis = ambient.basis(3)
    right_ideal_columns = [ambient.multiply(q1, {(j,): 1}) for j in range(4)]
    missing_left_product = ambient.multiply({(0,): 1}, q1)
    inclusion = sp.Matrix.hstack(*[coordinates(p, cubic_basis)
                                  for p in right_ideal_columns+[missing_left_product]])
    witness_words = [(0, 0, 1), (0, 1, 1), (1, 1, 1), (1, 1, 2), (1, 1, 3)]
    minor = sp.expand(inclusion[[cubic_basis.index(w) for w in witness_words], :].det())
    assert minor in (2*LAMBDA, -2*LAMBDA)
    alpha, beta = sp.symbols('alpha beta')
    pencil_member = {(0, 0): alpha, (1, 1): beta}
    pencil_columns = [ambient.multiply(pencil_member, {(j,): 1}) for j in range(4)]
    pencil_columns.append(ambient.multiply({(0,): 1}, pencil_member))
    pencil_inclusion = sp.Matrix.hstack(*[coordinates(p, cubic_basis) for p in pencil_columns])
    pencil_minor = sp.expand(pencil_inclusion[[cubic_basis.index(w) for w in witness_words], :].det())
    assert pencil_minor in (2*LAMBDA*beta**5, -2*LAMBDA*beta**5)
    progress('universal normality, quotient centrality, and nonnormality minor checked')

    frobenius = []
    top = dual.basis(4)
    assert len(top) == 1 and dual.basis(5) == []
    for degree in range(5):
        left, right = dual.basis(degree), dual.basis(4-degree)
        pairing = sp.Matrix([[dict(dual.word(u+v)).get(top[0], 0)
                              for v in right] for u in left])
        determinant = sp.expand(pairing.det())
        assert determinant in (1, -1)
        frobenius.append({'left_degree': degree, 'dimension': len(left),
                          'determinant_over_QQ_lambda': int(determinant),
                          'matrix': [[str(c) for c in row] for row in pairing.tolist()]})

    finite = {
        'A': tensor_dimensions(ar, 4),
        'B': tensor_dimensions(ar+[q0], 4),
        'C': tensor_dimensions(ar+[q0, q1], 4),
        'dual': tensor_dimensions(er, 5),
    }
    assert finite['A']['dimensions'] == [1, 4, 10, 20, 35]
    assert finite['B']['dimensions'] == [1, 4, 9, 16, 25]
    assert finite['C']['dimensions'] == [1, 4, 8, 12, 16]
    assert finite['dual']['dimensions'] == [1, 4, 6, 4, 1, 0]
    progress('independent QQ tensor quotients A/B/C <=4, dual <=5, all Frobenius pairings')

    basis2, basis4 = ambient.basis(2), ambient.basis(4)
    columns = [ambient.multiply(q, {word: 1}) for q in (q0, q1) for word in basis2]
    mixed = sp.Matrix.hstack(*[coordinates(p, basis4, 1) for p in columns])
    kernel_vector = coordinates(sigma_q1, basis2, 1).col_join(-coordinates(q0, basis2, 1))
    assert mixed.shape == (35, 20) and mixed.rank() == 19
    assert mixed*kernel_vector == sp.zeros(35, 1)
    assert any(kernel_vector[:10]) and any(kernel_vector[10:])
    multiplication_ranks = []
    for degree in (1, 2):
        source, target = ambient.basis(degree), ambient.basis(degree+2)
        left = sp.Matrix.hstack(*[coordinates(ambient.multiply(q0, {v: 1}), target, 1) for v in source])
        right = sp.Matrix.hstack(*[coordinates(ambient.multiply({v: 1}, q0), target, 1) for v in source])
        bsource = [v for v in source if v.count(0) < 2]
        btarget = [v for v in target if v.count(0) < 2]
        second = sp.Matrix.hstack(*[coordinates(quotient_b(ambient.multiply(q1, {v: 1})), btarget, 1)
                                   for v in bsource])
        assert left.rank() == right.rank() == len(source)
        assert second.rank() == len(bsource)
        multiplication_ranks.append({'source_degree': degree, 'first_left': left.rank(),
                                     'first_right': right.rank(), 'second_on_B': second.rank()})

    cr = am.subs(LAMBDA, 1).col_join(relation_matrix([q0, q1]))
    graphs = [graph_projection_certificate(cr, [X[0]**2, X[1]**2], side) for side in (0, 1)]
    assert all(g['graph_projection_certified'] for g in graphs)
    progress('mixed kernel rank 19 and exact nonreduced graph on all eight affine charts')
    heisenberg = heisenberg_lifting_obstruction()
    progress('Heisenberg lifting obstruction: central q, tensor dimensions, Euler defect 5')
    return {
        'version': '0.26', 'coefficient_ring': 'QQ[lambda]',
        'ambient_relations': [[str(c) for c in row] for row in am.tolist()],
        'dual_relations': [[str(c) for c in row] for row in em.tolist()],
        'universal_critical_words': {'ambient': ambient_overlaps, 'dual': dual_overlaps},
        'normalizing_automorphism': {'x': 'x', 'y': 'y+2*lambda*x', 'z': 'z', 'w': 'w'},
        'inverse_and_relation_preservation_checked': True,
        'first_quadratic_normality_on_all_generators': True,
        'second_quadratic_central_on_B': True,
        'sigma0_q1': serialize_polynomial(sigma_q1),
        'sigma0_squared_y': serialize_polynomial(twice_y),
        'y_squared_times_x': serialize_polynomial(y2x),
        'x_y_squared_outside_y_squared_A_for_lambda_nonzero_minor': str(minor),
        'pencil_member_nonnormality_minor_for_lambda_beta_nonzero': str(pencil_minor),
        'universal_frobenius_pairings': frobenius,
        'independent_QQ_parameter': 1, 'finite_tensor_quotients': finite,
        'mixed_degree_four_map': {'shape': list(mixed.shape), 'rank': 19,
                                  'kernel_dimension': 1, 'kernel_vector': list(kernel_vector)},
        'finite_multiplication_ranks': multiplication_ranks,
        'fourfold_line_graph': graphs,
        'heisenberg_koszul_lifting_obstruction': heisenberg,
        'scope': 'Universal identities and quadratic critical overlaps; independent exact finite tensor quotients at lambda=1. PBW exactness and the general sequential-normal recognition are mathematical proofs in the paper. This example enlarges allowable data for the chosen pencil; it does not prove strict inclusion of the full old and new AS-certificate loci.',
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()
    certificate = compute_certificate(lambda message: print(f'{perf_counter()-started:.3f}s: {message}', flush=True))
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'), default=int)
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True, default=int)+'\n')
    print(json.dumps({'status': 'PASS', 'seconds': round(perf_counter()-started, 3),
                      'certificate_sha256': hashlib.sha256(canonical.encode()).hexdigest()}))


if __name__ == '__main__':
    main()
