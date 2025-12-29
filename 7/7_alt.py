from gold_method import gold_method
import sympy
import numpy as np
import sys

x_sym=sympy.Symbol('x')
f_sym=(x_sym-4)/sympy.sqrt(sympy.Pow(x_sym,2)+3)
f = sympy.lambdify(x_sym, f_sym, 'math')



#print(golden_section(-2,0,0.001))

def search(x1, x2, x3, eps):
    k = 1
    values = []
    while True: 
            f_x1, f_x2, f_x3 = f(x1), f(x2), f(x3)
            print(f"\nИтерация: {k}| x1 = {x1}| x2 = {x2}| x3 = {x3}")
            a0 = f_x1
            a1 = (f_x2 - f_x1) / (x2 - x1)
            a2 = (1 / (x3 - x2)) * ( ((f_x3 - f_x1)/ (x3 - x1)) - ((f_x2 - f_x1) / (x2 - x1)))
            x̄ = 0.5 * (x1 + x2 - (a1/a2))
            values.append(x̄)
            print(f"x̄ = {x̄}")
            if k > 1:
                d = abs(values[-2] - x̄)
                print(f"∆ = {d}")
                if d <= eps:
                    return x̄, f(x̄)
                    
            f_x̄ = f(x̄)
            print(f"f(x_) = {f_x̄}")

            if (x̄>=x2 and x̄<= x3 and f_x̄<= f_x2):
                x1 = x2
                x2 = x̄
            elif (x̄ >= x2 and x̄ <= x3 and f_x̄ > f_x2):
                x3 = x̄
            elif(x̄ >= x1 and x̄ <= x2 and f_x̄ <= f_x2):
                x3 = x2
                x2 = x̄
            elif(x̄ >= x1 and x̄ <= x2 and f_x̄ > f_x2):
                x1 = x̄
            k+=1
        
a,b=-2,0
eps=0.001

x1,x2,x3 = np.linspace(a, b, 5)[1:-1]
f_x1,f_x2,f_x3=f(x1),f(x2),f(x3)

if (x1 < x2 < x3) and (f_x1 >= f_x2 <= f_x3):
    print(f"\nПолученные точки: x1 = {x1}, x2 = {x2}, x3 = {x3}")
    print("Выбранные точки удовлетворяют неравенству.")
    x_min, f_min = search(x1, x2, x3, eps)
else:
    print(f"\nПолученные точки: x1 = {x1}, x2 ={x2}, x3 = {x3}") 
    print("Выбранные точки не удовлетворяют неравенству.")
    result = gold_method(a, b, eps)
    if result is None:
        sys.exit()
        #os.exit()
    else:
        x1, x2, x3 = result
        print(f"Полученные точки по методу золотого сечения: x1 = {x1}, x2 = {x2}, x3 = {x3}")
        x_min, f_min = search(x1, x2, x3, eps)

    print(f"Полученные точки по методу золотого сечения: \nx1 = {x1}, x2 = {x2}, x3 = {x3}")
    x_min, f_min = search(x1, x2, x3, eps)
    #d_f = sympy.lambdify(x_sym, f_prime, 'math')
#выводим

print("\nМинимум достигается в точке x =", x_min)
print("Значение функции f(x_min) =", f_min)
