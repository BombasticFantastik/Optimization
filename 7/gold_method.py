import sympy
x_sym=sympy.Symbol('x')
f_sym=(x_sym-4)/sympy.sqrt(sympy.Pow(x_sym,2)+3)
f_prime = sympy.diff(f_sym, x_sym)
f = sympy.lambdify(x_sym, f_sym,'math')
#d_f = sympy.lambdify(x_sym, f_prime, 'math')

def gold_method(a, b, eps):
    phi=(3-5**0.5) / 2

    x_left=a+phi*(b-a)
    x_right=b-phi*(b-a)

    f_left=f(x_left)
    f_right=f(x_right)
    while abs(b -a)>eps:
        if a < x_left<x_right:
            if f(a)>=f_left<= f_right:
                return a,x_left, x_right
        if x_left < x_right < b:
            if f_left >= f_right <= f(b):
                return x_left, x_right, b
        
        if f_left < f_right:
            b = x_right
            x_right = x_left
            f_right = f_left
            x_left = a + phi * (b - a)
            f_left = f(x_left)
        else:
            a = x_left
            x_left=x_right
            f_left=f_right
            x_right=b-phi*(b - a)
            f_right=f(x_right)

        if abs(x_right - x_left) < 1e-12:
            print("Тройка не найдена (точки вырождаются).")
            return None

    print("Тройка не найдена методом золотого сечения.")
    return None

print(gold_method(-2,0,0.001))
