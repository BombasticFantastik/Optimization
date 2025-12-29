from math import exp
import sympy
from sympy import symbols

# def f_double_div(value):
#     x= symbols('x')
#     expr = -1*(sympy.exp(x) + (1/(x+2)))
#     expr=sympy.diff(expr)
#     expr=sympy.diff(expr)
#     expr=expr.subs(x,value).evalf()
#     return expr

# def f_div(value):
#     x= symbols('x')
#     expr = -1*(sympy.exp(x) + (1/(x+2)))
#     expr=sympy.diff(expr)
#     expr=expr.subs(x,value).evalf()
#     return expr

def f_double_div(value):
    x= symbols('x')
    expr = x**3
    expr=sympy.diff(expr)
    expr=sympy.diff(expr)
    expr=expr.subs(x,value).evalf()
    return expr

def f_div(value):
    x= symbols('x')
    expr = x**3
    expr=sympy.diff(expr)
    expr=expr.subs(x,value).evalf()
    return expr


def f(x):
    expr = x**3
    return expr

def nuton_func(a,b,sigm=0.00001):
    k=1
    xk=(a+b)/2
    while True:

        #1
        if abs(f_double_div(xk))<1e-12:
            print("Ошибка,Метод непременим, f'' слишком близка к 0")
            return 1

        xk1=xk-f_div(xk)/f_double_div(xk)
        #2
        if xk1<a or xk1>b:
            print("Выход за границы, остановка метода")
            xk1=min(max(xk1,a),b)
            print(f"{k} |f(Xk+1): {f(xk1)}|Xk+1:{xk1}")
            return xk1

        print(f"{k} |f(Xk+1): {f(xk1)}|Xk+1:{xk1}")
        if abs(f_div(xk1))<=sigm:
            return xk1
        else:
            k+=1
            xk=xk1
nuton_func(-1,100)
