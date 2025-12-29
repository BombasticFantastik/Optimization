import numpy as np
import sympy
from gold_method import gold_method

x_sym=sympy.Symbol('x')
f_sym=(x_sym-4)/sympy.sqrt(sympy.Pow(x_sym,2)+3)
f_prime = sympy.diff(f_sym, x_sym)
f = sympy.lambdify(x_sym, f_sym, 'math')
#d_f = sympy.lambdify(x_sym, f_prime, 'math')


def parabol_method(a,b,eps):

    #шаг 1
    x1,x2,x3=np.linspace(a,b,num=5)[1:][:-1]
    f1,f2,f3=f(x1),f(x2),f(x3)

    if x1<x2<x3 and f(x1)>=f(x2)<=f(x3):
        pass
    else:
        print('Точки оказались неподходящими, выбераем другие')
        x1,x2,x3=gold_method(a,b,eps*10)
        f1,f2,f3=f(x1),f(x2),f(x3)

    #шаг 2
    a0,a1,a2=f1,(f2-f1)/(x2-x1),(1/(x3-x2))*(((f3-f1)/(x3-x1))-((f2-f1)/(x2-x1)))

    x̄ =(0.5)*(x1+x2-(a1/a2))

    #шаг 4
    f_x̄=f(x̄)

    #шаг 5
    if x2<=x̄<=x3 and f_x̄<=f2:
        x1=x2
        x2=x̄
    elif x2<=x̄<=x3 and f_x̄>f2:
        x3=x̄
    elif x1<=x̄<=x2 and f_x̄<=f2:
        x3=x2
        x2=x̄
    elif x1<=x̄<=x2 and f_x̄>f2:
        x1=x̄
    f1,f2,f3=f(x1),f(x2),f(x3)

    for i in range(1000):
        #шаг 2
        a0,a1,a2=f1,(f2-f1)/(x2-x1),(1/(x3-x2))*(((f3-f1)/(x3-x1))-((f2-f1)/(x2-x1)))
        x̄ =(0.5)*(x1+x2-(a1/a2))

        #ШАГ 3
        if abs(x̄-(0.5)*(x1+x2-(a1/a2)))<=eps:
            print(f'Минимум функции {f(x̄)} находится в точке {x̄} ')
            return x̄,f(x̄)
        
        #шаг 4
        f_x̄=f(x̄)

        #шаг 5
        if x2<=x̄<=x3 and f_x̄<=f2:
            x1=x2
            x2=x̄
        elif x2<=x̄<=x3 and f_x̄>f2:
            x3=x̄
        elif x1<=x̄<=x2 and f_x̄<=f2:
            x3=x2
            x2=x̄
        elif x1<=x̄<=x2 and f_x̄>f2:
            x1=x̄
        f1,f2,f3=f(x1),f(x2),f(x3)

parabol_method(-2,0,0.01)