import sympy as sp
import numpy as np

x_sym = sp.Symbol('x')
f_sym = sp.cos(x_sym)/(x_sym**2)

f_prime = sp.diff(f_sym, x_sym)
f_double_prime = sp.diff(f_prime, x_sym)

f = sp.lambdify(x_sym, f_sym, 'math')
d_f = sp.lambdify(x_sym, f_prime, 'math')

def find_L(a,b):
    points = np.linspace(a, b, 10000)
    dfs = []
    for i in range(len(points)):
        dfs.append(d_f(points[i]))
    return np.max(np.abs(dfs))

def search(a,b):
    eps = 0.5
    L = find_L(a,b)
    print(L)
    pairs = [ ]

    x0 = 1 / (2 * L) * (f(a) - f(b) + L * (a + b))
    y0 = 0.5 * (f(a) + f(b) + L * (a - b))
    pairs.append((x0, y0))
    k = 0

    while k < 1000:
        print(f"\nИтерация {k+1}:")

        min_index = min(range(len(pairs)), key=lambda i: pairs[i][1])
        x_start, p_start = pairs[min_index]
        pairs.pop(min_index)
        print(f"Выбранная пара: ({x_start}, {p_start})")

        f_start = f(x_start)
        delta = 1 / (2 * L) * (f_start - p_start)
        x1 = x_start - delta
        x2 = x_start + delta
        p_new = 0.5 * (f_start + p_start)

        if 2 * L * delta <= eps:
            return x_start, f_start
        
        pairs.append((float(x1), float(p_new)))
        pairs.append((float(x2), float(p_new)))
        print(f'Множество пар: {pairs}')
        k += 1

    print("Достигнуто максимальное количество итераций")
    return x_start, f(x_start)

a, b = 7, 11
x_min, f_min = search(a, b)

print("\nМинимум достигается в точке x =", x_min)
print("Значение функции f(x_min) =", f_min)