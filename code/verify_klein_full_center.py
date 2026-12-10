"""Exact finite quartic-center certificates for the indexed Klein curve.

The five maintained rational formulas are verified against the canonical
quadratic input. Three monomial charts prove that their quotient vanishes
in degree nine. Additional rational fibers use independent four-center
certificates. Specialization of centrality uses the separately certified
flatness through degree five; the paper states every dependency.

Dependencies: SymPy, python-flint, and NumPy through the existing modules.
"""
import argparse,hashlib,json,pickle
from pathlib import Path
from functools import cache,reduce
from itertools import product
from operator import xor
from time import perf_counter
import sympy as sp
from flint import fmpq, fmpq_poly as Poly
import flint
import verify_klein_family as family
import verify_klein_boundary as boundary

ONE=Poly([1]); ZERO=Poly([])
started=perf_counter()
exceptions={}
required={}

def record(polynomial):
    if polynomial and polynomial.degree()>0:
        polynomial=polynomial/polynomial.leading_coefficient()
        exceptions[tuple(str(x) for x in polynomial.coeffs())]=polynomial

def record_required(polynomial):
    if polynomial and polynomial.degree()>0:
        polynomial=polynomial/polynomial.leading_coefficient()
        required[tuple(str(x) for x in polynomial.coeffs())]=polynomial

def restore_rf(numerator,denominator):
    return RF(Poly([fmpq(x) for x in numerator]),Poly([fmpq(x) for x in denominator]),False)

class RF:
    __slots__=('n','d')
    def __init__(self,numerator,denominator=ONE,normal=True):
        if not numerator:self.n=ZERO;self.d=ONE;return
        if normal:
            common=numerator.gcd(denominator)
            numerator=numerator//common;denominator=denominator//common
            scale=denominator.leading_coefficient()
            numerator=numerator/scale;denominator=denominator/scale
        self.n=numerator;self.d=denominator
    def __bool__(self):return bool(self.n)
    def __neg__(self):return RF(-self.n,self.d,False)
    def __add__(self,other):
        if not self:return other
        if not other:return self
        common=self.d.gcd(other.d)
        left=self.d//common;right=other.d//common
        numerator=self.n*right+other.n*left
        if not numerator:return ZERO_RF
        cancel=numerator.gcd(common)
        return RF(numerator//cancel,left*right*(common//cancel),False)
    def __sub__(self,other):return self+-other
    def __mul__(self,other):
        if not self or not other:return ZERO_RF
        a=self.n.gcd(other.d);b=other.n.gcd(self.d)
        return RF((self.n//a)*(other.n//b),(self.d//b)*(other.d//a),False)
    def __truediv__(self,other):
        assert other
        return self*RF(other.d,other.n)
    def __reduce__(self):
        return restore_rf,([str(x) for x in self.n.coeffs()],[str(x) for x in self.d.coeffs()])

ZERO_RF=RF(ZERO);ONE_RF=RF(ONE)
u=sp.Symbol('u')

def from_expr(expression):
    n,d=sp.fraction(sp.cancel(expression))
    def polynomial(expr):
        return Poly([fmpq(int(x.p),int(x.q)) for x in reversed(sp.Poly(expr,u,domain=sp.QQ).all_coeffs())])
    value=RF(polynomial(n),polynomial(d));record(value.d);record_required(value.d)
    return value

def primitive(row):
    nonzero=[p for p in row if p]
    if not nonzero:return row,ONE_RF
    divisor=nonzero[0]
    for entry in nonzero[1:]:
        divisor=divisor.gcd(entry)
        if divisor.degree()==0:break
    if divisor.degree()>0:
        record(divisor)
        row=[p//divisor for p in row]
    else:divisor=ONE
    scale=next(p.leading_coefficient() for p in row if p)
    return [p/scale for p in row],RF(ONE,divisor*scale)

def quotient(rows,columns):
    matrix=[];row_scales=[];determinant=ONE_RF
    for row in rows:
        denominator=ONE
        for entry in row:
            if entry:denominator=denominator*(entry.d//denominator.gcd(entry.d))
        record(denominator)
        reduced,scale=primitive([entry.n*(denominator//entry.d) for entry in row])
        matrix.append(reduced);row_scales.append(RF(denominator)*scale)
    pivots=[]
    for column in range(columns):
        r=len(pivots)
        choices=[i for i in range(r,len(matrix)) if matrix[i][column]]
        if not choices:continue
        chosen=min(choices,key=lambda i:(matrix[i][column].degree(),sum(p.degree()+1 for p in matrix[i] if p)))
        matrix[r],matrix[chosen]=matrix[chosen],matrix[r]
        row_scales[r],row_scales[chosen]=row_scales[chosen],row_scales[r]
        pivot=matrix[r][column];record(pivot)
        determinant=determinant*RF(pivot)/row_scales[r]
        for i in range(r+1,len(matrix)):
            coefficient=matrix[i][column]
            if not coefficient:continue
            common=pivot.gcd(coefficient)
            a=pivot//common;b=coefficient//common
            record(common)
            row=[ZERO]*columns
            for j in range(column+1,columns):
                row[j]=a*matrix[i][j]-b*matrix[r][j]
            matrix[i],scale=primitive(row)
            row_scales[i]=row_scales[i]*RF(a)*scale
        pivots.append(column)
    free=[i for i in range(columns) if i not in pivots]
    projection=[[ZERO_RF]*columns for _ in free]
    for a,column in enumerate(free):projection[a][column]=ONE_RF
    for r in range(len(pivots)-1,-1,-1):
        column=pivots[r]
        divisor=RF(matrix[r][column])
        for a in range(len(free)):
            value=ZERO_RF
            for j in range(column+1,columns):
                if matrix[r][j] and projection[a][j]:
                    value=value+RF(matrix[r][j])*projection[a][j]
            projection[a][column]=-value/divisor
    record_required(determinant.n)
    for row in projection:
        for entry in row:record_required(entry.d)
    return free,projection

def exception_factors():
    factors={}
    for polynomial in required.values():
        for factor,multiplicity in polynomial.factor()[1]:
            factor=factor/factor.leading_coefficient()
            factors[tuple(str(x) for x in factor.coeffs())]=factor
    return sorted([str(factor) for factor in factors.values()],key=lambda x:(len(x),x))


PROFILE = [1, 4, 10, 20, 30, 36, 34, 20, 1, 0]
ORDERS = ['0123', '3210', '2013']
EXTRA_POINTS = ['0', '542/375', '1102/795', '3977/3579',
                '11257/10290', '16222/13269']
FORMULAS = Path(__file__).resolve().parent/'data'/'klein-central-quartics.json'


def reset_factors():
    global required, exceptions
    required, exceptions = {}, {}


def canonical_rules():
    """Regenerate all quadratic relations from the tracked tensor formula."""
    _, relations, _ = family.family_input(u)
    return [[(h, {divmod(i, 4): from_expr(c) for i, c in enumerate(row) if c})
             for h, row in part] for part in relations]


def center_sections():
    """Read only the five central formulas, with a shared denominator per form."""
    data = json.loads(FORMULAS.read_text())
    assert data['parameter'] == 'u'
    assert data['coefficient_order'] == 'constant term first'
    result = []
    for section in data['centers']:
        denominator = Poly(section['denominator'])
        positions = []
        for part in section['positions']:
            current = {}
            for entry in part:
                value = RF(Poly(entry['numerator']), denominator)
                record_required(value.d)
                current[tuple(entry['word'])] = value
            positions.append(current)
        assert len(positions) == 4
        result.append((section['color'], positions))
    assert [h for h, _ in result] == [0, 0, 0, 1, 1]
    return result


def rational_function_paths(rules, maximum, order='0123', report=None):
    """Incremental full relation quotients, retaining exact prepend maps."""
    letters = list(map(int, order))
    assert sorted(letters) == [0, 1, 2, 3]
    basis = {(p, 0, h): [()] if h == 0 else []
             for p, h in product(range(4), repeat=2)}
    prepend = {}

    @cache
    def image(p, word):
        if not word:
            return [ONE_RF]
        h = reduce(xor, word, 0)
        tail = image((p+1) % 4, word[1:])
        result = []
        for row in prepend[p, len(word), h, word[0]]:
            value = ZERO_RF
            for a, b in zip(row, tail):
                if a and b:
                    value = value+a*b
            result.append(value)
        return result

    for n in range(1, maximum+1):
        for p, h in product(range(4), repeat=2):
            words = [(i,)+word for i in letters
                     for word in basis[(p+1) % 4, n-1, h ^ i]]
            begins, ends, offset = {}, {}, 0
            for i in letters:
                begins[i] = offset
                offset += len(basis[(p+1) % 4, n-1, h ^ i])
                ends[i] = offset
            rows = []
            for g, relation in rules[p]:
                length = len(next(iter(relation)))
                if n < length:
                    continue
                for tail in basis[(p+length) % 4, n-length, g ^ h]:
                    row = [ZERO_RF]*len(words)
                    for term, coefficient in relation.items():
                        for a, value in enumerate(image((p+1) % 4, term[1:]+tail)):
                            if value:
                                address = begins[term[0]]+a
                                row[address] = row[address]+coefficient*value
                    rows.append(row)
            free, projection = quotient(rows, len(words))
            basis[p, n, h] = [words[i] for i in free]
            for i in range(4):
                prepend[p, n, h, i] = [row[begins[i]:ends[i]] for row in projection]
        if report:
            report(n, [sum(len(basis[p, n, h]) for h in range(4)) for p in range(4)])
    dimensions = [[sum(len(basis[p, n, h]) for h in range(4))
                   for n in range(maximum+1)] for p in range(4)]
    return basis, image, dimensions


def verify_commutators(basis, image, sections):
    """Check every quartic-linear commutator as an exact rational identity."""
    checked = 0
    for h, positions in sections:
        for p, letter in product(range(4), repeat=2):
            residual = [ZERO_RF]*len(basis[p, 5, h ^ letter])
            for side, position in [(1, p), (-1, (p+1) % 4)]:
                for word, coefficient in positions[position].items():
                    path = word+(letter,) if side == 1 else (letter,)+word
                    for k, value in enumerate(image(p, path)):
                        term = coefficient*value
                        residual[k] = residual[k]+term if side == 1 else residual[k]-term
            assert not any(residual), (h, p, letter)
            checked += 1
    assert checked == 80
    return checked


def ambient_chart(order, verify_centers=False):
    """Shared API: a full QQ(u) chart for A through degree five."""
    reset_factors()
    rules = canonical_rules()
    sections = center_sections() if verify_centers else None
    basis, image, dimensions = rational_function_paths(rules, 5, order)
    assert dimensions == [[1, 4, 10, 20, 35, 56]]*4
    checked = verify_commutators(basis, image, sections) if verify_centers else 0
    return {'order': order, 'dimensions': dimensions,
            'central_commutators_checked': checked,
            'exception_factors': exception_factors()}


def quotient_chart(order):
    reset_factors()
    rules = canonical_rules()
    sections = center_sections()
    for h, positions in sections:
        for p in range(4):
            rules[p].append((h, positions[p]))
    _, _, dimensions = rational_function_paths(rules, 9, order)
    assert dimensions == [PROFILE]*4
    return {'order': order, 'dimensions': dimensions,
            'exception_factors': exception_factors()}


def expected_common_factors():
    values = ['0', '1/2', '4/3', '5/3', '14/25', '25/21', '123/196',
              '142/159', '542/375', '709/588', '1102/795', '3977/3579',
              '11257/10290', '16222/13269', '36107/31164']
    polynomials = [Poly([-sp.Rational(value).p, sp.Rational(value).q])
                   for value in values]
    polynomials += [Poly([2386, -8947, 5565]),
                    Poly([50236382702270, -154521025511676, 176340392792109,
                          -88324036609914, 16341087102480])]
    return {str(polynomial/polynomial.leading_coefficient()) for polynomial in polynomials}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    begin = perf_counter()

    def report(message):
        print(f'{perf_counter()-begin:.2f}s: {message}', flush=True)

    ambient = ambient_chart('0123', verify_centers=True)
    report('canonical input and all 80 central commutators verified over QQ(u)')
    charts = []
    for order in ORDERS:
        charts.append(quotient_chart(order))
        report(f'quotient chart {order}: degree nine zero, '
               f'{len(charts[-1]["exception_factors"])} sufficient factors')
    common = set.intersection(*(set(chart['exception_factors']) for chart in charts))
    assert common == expected_common_factors()
    extra = []
    for value in EXTRA_POINTS:
        extra.append(boundary.positive_rational_certificate(sp.Rational(value), 1009))
        report(f'additional rational AS fiber {value} verified')
    certificate = {
        'parameter': 'u', 'coefficient_field': 'QQ(u)',
        'central_formulas_sha256': hashlib.sha256(FORMULAS.read_bytes()).hexdigest(),
        'generic_ambient_and_centrality': ambient,
        'full_center_quotient_charts': charts,
        'common_exception_factors': sorted(common, key=lambda x: (len(x), x)),
        'additional_rational_as_certificates': extra,
        'scope': 'Exact generic central commutators and complete quotient computations; '
                 'finite-field positive certificates at six rational fibers. '
                 'Centrality specialization uses the independent A-through-five flatness theorem. '
                 'The remaining seven algebraic AS fibers and the period-two fiber use '
                 'the previously verified boundary certificates. The paper combines these '
                 'with the five free-corner obstructions to determine the quartic-center-finite locus. '
                 'No assertion that every remaining fiber is AS regular is made.'}
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'seconds': round(perf_counter()-begin, 3),
                      'python_flint': flint.__version__,
                      'generic_quotient_profile': PROFILE,
                      'common_exception_factor_count': len(common),
                      'additional_rational_as_points': EXTRA_POINTS,
                      'certificate_sha256': digest}, indent=2))


if __name__ == '__main__':
    main()

