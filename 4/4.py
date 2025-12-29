from sympy import symbols,Derivative 
import sympy
from math import exp

def f_div(value):
    x=symbols('x')
    if value==-2:
        print(f"Нельзя задать значение: {value}, задаём ближайшее")
        value+=0.1
    expr = sympy.exp(x) + (1/(x+2))
    
    expr=sympy.diff(expr)
    expr=expr.subs(x,value).evalf()
    return expr

def f(x):
    expr = exp(x)+(1/(x+2))
    return expr
def hordfunc(a,b,sigm=0.001):
    

    
    #проверка
    if f_div(a)*f_div(b)>0:
        if f_div(a)>0:
            print(f'минимум функции достигается в точке: {a} и равен: {f(a)}, производная функции равна: {f_div(a)}')
        if f_div(a)<0:
            print(f'минимум функции достигается в точке: {b} и равен: {f(b)}, производная функции равна: {f_div(b)}')
        
    elif f_div(a)*f_div(b)==0:
        if f_div(a)==0:
            
            print(f'минимум функции достигается в точке: {a} и равен: {f(a)}, производная функции равна: {f_div(a)}')
        if f_div(b)==0:
            print(f'минимум функции достигается в точке: {b} и равен: {f(b)}, производная функции равна: {f_div(b)}')

    else:
        #1
        k=0
        ak=a
        bk=b
        #2
        while True:
            xk1=(ak)-((bk-ak)/(f_div(bk)-f_div(ak)))*f_div(ak)
            
            fxk1=f_div(xk1)
            print(f"{k} |f(Xk+1): {f(xk1)} | f(Xk+1)':{fxk1} | Xk+1:{xk1}")
            #3        
            if abs(fxk1)<=sigm:
                return fxk1
            else:
                if fxk1>0:
                    ak=ak
                    bk=xk1
                else:
                    ak=xk1
                    bk=bk
                k+=1
        #4
hordfunc(-0.5,1)
