"""Exact checks using the flat torus orbit foliation and rotation algebra."""

from itertools import combinations

import sympy as sp


axis = sp.Symbol('x', positive=True)


def reduce_expr(value):
    if isinstance(value, sp.MatrixBase):
        return value.applyfunc(sp.factor)
    return sp.factor(value)


def check(name, value):
    residual = reduce_expr(value)
    zero = sp.zeros(*residual.shape) if isinstance(residual, sp.MatrixBase) else 0
    if residual != zero:
        raise ArithmeticError(f'{name}: {residual}')


def derivative(value):
    return reduce_expr(value.diff(axis))


def coefficients():
    power = sp.Symbol('power')
    coupling = 2 * power / 3
    check('remaining coefficient', -power * (power - 1) - coupling / 2
          - power * (sp.Rational(2, 3) - power))
    check('coupling', coupling.subs(power, sp.Rational(2, 3)) - sp.Rational(4, 9))
    ground, quotient = sp.Function('ground')(axis), sp.Function('quotient')(axis)
    test = ground * quotient
    check('ground state transform', test.diff(axis)**2 - ground.diff(axis) *
          (ground * quotient**2).diff(axis) - ground**2 * quotient.diff(axis)**2)
    print('PASS: exponent, coupling, weighted identity integrand')


def horizon(name, radial, orbit, warp, velocity):
    metric = sp.diag(radial, orbit)
    inverse = sp.diag(1 / radial, reduce_expr(orbit.inv()))
    drift = reduce_expr(derivative(radial) / (2 * radial))
    slope = derivative(orbit)
    shape = reduce_expr(inverse[1:, 1:] * slope / 2)
    expansion = reduce_expr(shape.trace())
    radial_ric = -derivative(expansion) + drift * expansion - (shape * shape).trace()
    orbit_ric = (-derivative(slope) + (drift - expansion) * slope + 2 * slope * shape) / (2 * radial)
    ricci = reduce_expr(sp.diag(radial_ric, orbit_ric))
    scalar = reduce_expr((inverse * ricci).trace())

    def laplacian(value):
        return reduce_expr((derivative(derivative(value)) + (expansion - drift) * derivative(value)) / radial)

    change = derivative(warp)
    hessian = sp.diag(derivative(change) - drift * change, slope * change / (2 * radial))
    rotation = sp.Matrix([0, *reduce_expr(orbit * velocity)])
    differential = sp.Matrix([change, 0, 0])
    norm = reduce_expr(velocity.dot(rotation[1:, :]))
    ground = warp ** sp.Rational(2, 3)
    check('scalar PDE', -9 * laplacian(ground) / ground + 4 * scalar - 4 / warp)
    check('first integral', laplacian(warp) - norm / warp + 2)
    square = 2 * warp**2 * ricci - 2 * warp * hessian + differential * differential.T
    check('Killing square', square - rotation * rotation.T)
    for sign in (-1, 1):
        form = reduce_expr((sign * rotation - differential) / warp)
        vector = reduce_expr(inverse * form)
        transport = vector[0] * derivative(metric)
        jacobian = derivative(vector) * sp.Matrix([[1, 0, 0]])
        lie = transport + jacobian.T * metric + metric * jacobian
        check('Einstein tensor equation', 2 * ricci + lie - form * form.T)
        divergence = derivative(vector[0]) + (drift + expansion) * vector[0]
        check('potential', (form.dot(vector) - divergence) / 2 - (norm - warp) / warp**2)
    print('PASS:', name, 'scalar, A, Q, both h and F')


def myers_perry():
    """x=sin²(theta), a=1, b=t² by length scaling; r_+=t, mass=(1+b)²."""
    ratio = sp.Symbol('t', positive=True)
    spin = ratio**2
    total = 1 + spin
    sigma = total * (1 - axis + spin * axis)
    radial = sigma / (4 * axis * (1 - axis))
    shift = sp.Matrix([axis, spin * (1 - axis)])
    orbit = total * sp.diag(*shift) + total**2 / sigma * shift * shift.T
    check('volume determinant', radial * orbit.det() - spin * total**4 / 4)
    for pole, slot, distance in [(0, 0, axis), (1, 1, 1 - axis)]:
        check('regular axis', reduce_expr(orbit[slot, slot] / distance - 4 * distance * radial).subs(axis, pole))
        check('axis mixing', orbit[0, 1].subs(axis, pole))
    horizon('5D Myers-Perry S³', radial, orbit, sigma / 4, sp.Matrix([ratio, 1 / ratio]) / 2)


def round_sphere():
    generators = []
    for row, column in combinations(range(4), 2):
        generator = sp.zeros(4)
        generator[row, column], generator[column, row] = 1, -1
        generators.append(generator)
    constraints = [sp.Matrix.vstack(*[(left * right - right * left).reshape(16, 1)
                                      for right in generators]) for left in generators]
    check('center dimension', 6 - sp.Matrix.hstack(*constraints).rank())
    scalar = 3 * 2
    coupling = sp.Rational(4, 9)
    check('constant mode', coupling * scalar - sp.Rational(8, 3))
    warp = sp.Rational(1, scalar)
    check('round scalar solve', scalar * warp - 1)
    check('round Q rank', (2 * warp**2 * 2 * sp.eye(3)).rank() - 3)
    print('PASS: round unit S³, lambda1=8/3, center dimension 0, rank Q=3')


if __name__ == '__main__':
    coefficients()
    myers_perry()
    round_sphere()
    profile = (1 - axis**2) / (1 + axis**2)
    horizon('Kerr × circle', 1 / profile, sp.diag(4 * profile, 1),
            1 + axis**2, sp.Matrix([1, 0]))
