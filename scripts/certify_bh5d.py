"""Exact scalar reduction and coordinate checks for Kerr times a circle."""

import sympy as sp


def zero(label, expression):
    residual = sp.factor(expression)
    if residual != 0:
        raise ArithmeticError(f"{label}: {residual}")


def reduction():
    warp, lap, grad2, norm2 = sp.symbols("Gamma lap grad2 norm2")
    power, coupling = sp.symbols("power coupling")
    scalar = lap / warp + (norm2 - grad2) / (2 * warp**2)
    scalar = scalar.subs(norm2, warp * (lap + 2))
    quotient = coupling * scalar - power * lap / warp - power * (power - 1) * grad2 / warp**2
    coefficients = [sp.diff(quotient, jet) for jet in (lap, grad2)]
    roots = set(sp.solve(coefficients, (power, coupling)))
    chosen = (sp.Rational(2, 3), sp.Rational(4, 9))
    if roots != {(0, 0), chosen}:
        raise ArithmeticError(roots)
    zero("weighted potential", quotient.subs(dict(zip((power, coupling), chosen))) - chosen[1] / warp)
    slope, test, derivative, ground = sp.symbols("slope test derivative ground")
    zero("Picone identity per orthonormal direction",
         derivative**2 - slope * (2 * test * derivative / ground - test**2 * slope / ground**2)
         - (derivative - test * slope / ground)**2)


def example():
    axis, angle, circle = coords = sp.symbols("axis angle circle", real=True)
    warp = 1 + axis**2
    radial = warp / (1 - axis**2)
    metric = sp.diag(radial, 4 / radial, 1)
    inverse = metric.inv()
    indices = range(3)
    diff = sp.diff
    zero("volume density squared", metric.det() - 4)
    for pole in (-1, 1):
        zero("axis regularity", diff(metric[1, 1], axis).subs(axis, pole) + 4 * pole)

    def connection(upper, left, right):
        return sp.factor(sum(inverse[upper, slot] * (
            diff(metric[slot, right], coords[left]) + diff(metric[slot, left], coords[right])
            - diff(metric[left, right], coords[slot])) / 2 for slot in indices))

    christoffel = {(up, row, col): connection(up, row, col)
                   for up in indices for row in indices for col in indices}

    def ricci_entry(row, col):
        return sp.factor(sum(
            diff(christoffel[up, row, col], coords[up]) - diff(christoffel[up, row, up], coords[col])
            + sum(christoffel[up, up, slot] * christoffel[slot, row, col]
                  - christoffel[up, col, slot] * christoffel[slot, row, up] for slot in indices)
            for up in indices))

    ricci = sp.Matrix(3, 3, ricci_entry)
    scalar = (inverse * ricci).trace()

    def covariant(form):
        return sp.Matrix(3, 3, lambda row, col: diff(form[col], coords[row]) - sum(
            christoffel[up, row, col] * form[up] for up in indices))

    def gradient_form(function):
        return sp.Matrix([diff(function, coord) for coord in coords])

    def laplacian(function):
        return (inverse * covariant(gradient_form(function))).trace()

    ground = warp ** sp.Rational(2, 3)
    zero("ground state", -9 * laplacian(ground) + 4 * (scalar - 1 / warp) * ground)
    zero("normalized constant", laplacian(warp) - metric[1, 1] / warp + 2)
    differential = gradient_form(warp)
    tensor = 2 * warp**2 * ricci - 2 * warp * covariant(differential) + differential * differential.T
    for sign in (-1, 1):
        rotation = sign * metric[:, 1]
        form = (rotation - differential) / warp
        derivative = covariant(form)
        residual = 2 * ricci - form * form.T + derivative + derivative.T
        for entry in residual:
            zero("horizon equation", entry)
        for entry in tensor - rotation * rotation.T:
            zero("Killing square", entry)
        potential = (form.dot(inverse * form) - (inverse * derivative).trace()) / 2
        zero("F", potential - (metric[1, 1] - warp) / warp**2)


if __name__ == "__main__":
    reduction()
    example()
    print("PASS: exact scalar reduction, square identity, and both Kerr x S^1 branches")
