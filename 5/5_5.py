import sympy
from sympy import symbols

def f_div(value):
    x= symbols('x')
    expr = x**3
    expr=sympy.diff(expr)
    expr=expr.subs(x,value)
    return expr

print(f_div(3))