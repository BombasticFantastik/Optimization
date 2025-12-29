import math
import sympy as sp
import numpy as np

x_sym=sp.Symbol('x')
f_sym=sp.cos(x_sym)/(x_sym**2)
f_prime = sp.diff(f_sym, x_sym)
f = sp.lambdify(x_sym, f_sym, 'math')
d_f = sp.lambdify(x_sym, f_prime, 'math')

def find_L(a,b):
    points = np.linspace(a, b, 10000)
    dfs = []
    for i in range(len(points)):
        dfs.append(d_f(points[i]))
    return np.max(np.abs(dfs))


def search(a,b):
    eps = 0.03
    L = find_L(a,b)
    h = 2 * eps / L

    n = int(np.ceil((b-a)/h))
    points = np.linspace((a+h/2), (b-h/2), n)
    print("\nКоличество точек: ",n)
    print(f'точки: {points}')

    fValues = [float(f(x)) for x in points]
    print(f'Значение ф-ии в заданных точках: {fValues}')
    
    min_index = np.argmin(fValues)
    x_min = points[min_index]
    f_min = fValues[min_index]

    return x_min, f_min

a, b = 7, 11
x_min, f_min = search(a, b)

print("Минимум достигается в точке x =", x_min)
print("Значение функции f(x_min) =", f_min)