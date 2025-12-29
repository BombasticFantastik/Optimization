import numpy as np
import sympy as sp
from gold import golden_method

x1, x2 = sp.symbols('x1 x2')
f_sym = (x1 + 2*x2)**2 + (x2 -3)**2   
f_num = sp.lambdify((x1, x2), f_sym, 'numpy')

def f(xy):
    return f_num(xy[0], xy[1])

def cyclic_coordinate_descent(x,eps):
    directions = [np.array([1, 0]), np.array([0, 1])]
    for _ in range(1000):
        x_prev = x.copy()
        for d in directions:
            phi = lambda alpha: f(x + alpha * d)
            alpha_opt = golden_method(phi)
            x += alpha_opt * d
        if np.linalg.norm(x - x_prev) < eps:
            break
    print(f"Минимум функции достигается за {_} итераций в точках x1 = {x[0]}, x2 = {x[1]} и равен {f(x)}")

cyclic_coordinate_descent(x=np.array([0.0, 10.0]),eps = 0.18)