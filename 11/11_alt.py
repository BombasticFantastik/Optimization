import sympy
import numpy as np

x1_sym, x2_sym = sympy.symbols('x y')
f_sym=((x1_sym+2*x2_sym)**2)+((x2_sym-3)**2)
grad_f_sym=sympy.Matrix([sympy.diff(f_sym, x1_sym), sympy.diff(f_sym, x2_sym)])
hessian_sym=sympy.hessian(f_sym, [x1_sym, x2_sym])

# print(grad_f_sym)
# print(hessian_sym)

#превращаем в функции
grad_f_numeric=sympy.lambdify([x1_sym, x2_sym], grad_f_sym, 'numpy')
hessian_numeric=sympy.lambdify([x1_sym, x2_sym], hessian_sym, 'numpy')


def f(x1, x2):
    return ((x1+2*x2)**2)+((x2-3)**2)

x=np.array([-10,50])
eps=0.18

def NewtonMethod2D(x,eps):
    i = 0
    print(f"{i}) x = ({x[0]}, {x[1]})")
    while True:
        g = grad_f_numeric(x[0], x[1])
        h = hessian_numeric(x[0], x[1])

        g = np.array(g).flatten()
        p = np.linalg.solve(h, -g)

        #выход
        if np.linalg.norm(p)<=eps: 
            break

        x=x+p
        i+=1
        print(f"{i}) x = ({x[0]}, {x[1]})")

    #вычисляем собственные значения
    eigenvalues = np.linalg.eigvals(h)
    if all(eig > 0 for eig in eigenvalues):
        print(f'Нашли точку минимума x = {x[0].item(),x[1].item()} значение функции = {f(x[0],x[1])}')
    elif all(eig < 0 for eig in eigenvalues):
        print(f'Нашли точку максимума x = {x[0].item(),x[1].item()} значение функции = {f(x[0],x[1])}')
    else:
        print(f'Нашли седловую точку x = {x[0].item(),x[1].item()} значение функции = {f(x[0],x[1])}')

NewtonMethod2D(x=x,eps=eps)