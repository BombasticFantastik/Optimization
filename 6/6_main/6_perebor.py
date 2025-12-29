from math import cos
import sympy 
import numpy as np

def f(x):
    if x==0:
        x+=0.01
    expr = cos(x)/(x**2)
    return expr

def f_div(value):
    if value==0:
        value+=0.01
    x= sympy.symbols('x')
    expr = sympy.cos(x)/(x**2)
    expr=sympy.diff(expr)
    expr=expr.subs(x,value)
    return expr

sigma=0.03
a=7
b=11
L=sorted([abs(f_div(i)) for i in np.linspace(a, b, 10000)])[-1]

def rapny_perbor(a,b,sigma):
    h=2*sigma/L
    n = int(np.ceil((b-a)/h))


    points = np.linspace((a+h/2),(b-h/2),n)

    fValues = [float(f(x)) for x in points]
    print(f'Функция достигает минимума: {fValues[np.argmin(fValues)]} в точке: {points[np.argmin(fValues)]}')
    return fValues[np.argmin(fValues)], points[np.argmin(fValues)]

rapny_perbor(a,b,sigma)





# def rapny_perbor(a,b,sigma):
#     h=2*sigma/L
#     h0=a
#     point_values=[]
#     fValues=[]
#     n = int(np.ceil((b-a)/h))
#     while h0<b:
#         fValues.append(f(h0))
#         point_values.append(h0)
#         h0+=h
#     print(f'Функция достигает минимума: {fValues[np.argmin(fValues)]} в точке: {point_values[np.argmin(fValues)]}')

# rapny_perbor(a,b,sigma)

