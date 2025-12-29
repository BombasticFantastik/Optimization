import sympy
import numpy as np
from math import cos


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


def lom_method(a,b,sigm=0.03):
    
    #L=sorted([abs(f_div(i*0.0001)) for i in range(7000,110000)])[-1]
    L=sorted([abs(f_div(i)) for i in np.linspace(a, b, 10000)])[-1]
    pairs=[]

    x0=1/(2*L)*(f(a)-f(b)+L*(a+b))
    y0=0.5*(f(a)+f(b)+L*(a-b))
    pairs.append((x0,y0))
    k=0
    
    while k<1000:
        mn_idx=min(range(len(pairs)),key=lambda i:pairs[i][1])
        x_start,p_start=pairs[mn_idx]
        pairs.pop(mn_idx)

        f_start=f(x_start)
        dlt=1/(2*L)*(f_start-p_start)
        x1=x_start-dlt
        x2=x_start+dlt
        p_new=0.5*(f_start+p_start)

        if 2*L*dlt<=sigm:
            print(f'Функция достигает минимума: {f_start} в точке: {x_start}')
            return x_start,f_start
        
        pairs.append((float(x1),float(p_new)))
        pairs.append((float(x2),float(p_new)))
        k+=1
    print("Сделано слишком много итераций, остановка цикла")
    return x_start, f(x_start)

x_result,f_result=lom_method(7,11,0.03)
