import sympy as sp
import numpy as np

def func(x1, x2, x3):
    return (5*x1**2)+(3*x2**2)+(2*x3**2) +(2*x1*x2)+(x1*x3)+(x2*x3)+(5*x1)+(x3)

def findA(a, b, c):
    calc_x1x1 = df_x1x1.subs([(x1, a), (x2, b), (x3, c)])
    calc_x2x2 = df_x2x2.subs([(x1, a), (x2, b), (x3, c)])
    calc_x3x3 = df_x3x3.subs([(x1, a), (x2, b), (x3, c)])
    calc_x1x2 = df_x1x2.subs([(x1, a), (x2, b), (x3, c)])
    calc_x2x3 = df_x2x3.subs([(x1, a), (x2, b), (x3, c)])
    calc_x1x3 = df_x1x3.subs([(x1, a), (x2, b), (x3, c)])
    return np.array([[float(calc_x1x1), float(calc_x1x2), float(calc_x1x3)],
                    [float(calc_x1x2), float(calc_x2x2), float(calc_x2x3)],
                    [float(calc_x1x3), float(calc_x2x3), float(calc_x3x3)]], dtype=float)

def findGrad(a, b, c):
    calcDfx1 = dfDx1.subs([(x1, a), (x2, b), (x3, c)])
    calcDfx2 = dfDx2.subs([(x1, a), (x2, b), (x3, c)])
    calcDfx3 = dfDx3.subs([(x1, a), (x2, b), (x3, c)])
    return np.array([float(calcDfx1), float(calcDfx2), float(calcDfx3)], dtype=float)

def calcGradLength(a, b, c):
    grad = findGrad(a, b, c)
    return np.sqrt(grad[0] ** 2 + grad[1] ** 2 + grad[2] ** 2)

def findAlpha(x1, x2, x3):
    grad = findGrad(x1,x2,x3)
    p = -grad
    return -(np.dot(grad, p))/(np.dot(np.dot(A,p), p))

def findLambdas():
    values = np.linalg.eigvals(A)
    minLambda = np.min(values)
    maxLambda = np.max(values)
    ratio = minLambda/maxLambda
    return minLambda, maxLambda, ratio

#входные данные
x1_0 = -10
x2_0 = -10
x3_0 = -10
epsil = 0.01
alpha = 0.5
k = 0

#частные производные
x1 = sp.Symbol('x1')
x2 = sp.Symbol('x2')
x3 = sp.Symbol('x3')
f = (5*x1**2)+(3*x2**2)+(2*x3**2) +(2*x1*x2)+(x1*x3)+(x2*x3)+(5*x1)+(x3)
#первые производные
dfDx1 = sp.diff(f, x1)
dfDx2 = sp.diff(f, x2)
dfDx3 = sp.diff(f, x3)
#вторые производные
df_x1x1 = sp.diff(dfDx1, x1)
df_x2x2 = sp.diff(dfDx2, x2)
df_x3x3 = sp.diff(dfDx3, x3)
df_x1x2 = sp.diff(dfDx1, x2)
df_x2x3 = sp.diff(dfDx2, x3)
df_x1x3 = sp.diff(dfDx1, x3)

A = findA(0, 0, 0)
x = x1_0
y = x2_0
z = x3_0
while k < 10:
    print(f'Итерация {k} ------------------\n'
          f'x1 = {x}\n'
          f'x2 = {y}\n'
          f'x3 = {z}\n'
          f'f(x1,x2,x3) = {func(x,y,z)}\n'
          f'alpha = {alpha}\n'
          f'длина градиента: {calcGradLength(x,y,z)}')
    if calcGradLength(x, y, z) <= epsil:
        print(f'\nТочка минимума: ({x}, {y}, {z})\n'
              f'Минимум функции: {func(x, y, z)}\n')
        break
    else:
        alpha = findAlpha(x, y, z)
        grad = findGrad(x, y, z)
        x = x - alpha * grad[0]
        y = y - alpha * grad[1]
        z = z - alpha * grad[2]
        k += 1
minLambda, maxLambda, ratio = findLambdas()
print(f'наименьшее собственное значение матрицы вторых производных: {minLambda}\n'
      f'наибольшее собственное значение матрицы вторых производных: {maxLambda}\n'
      f'отношение лямбд: {ratio}')