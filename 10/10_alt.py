import sympy as sp
import numpy as np

x_sym = sp.symbols('x1:4')  

print(x_sym)
f_sym = (5*x_sym[0]**2 + 3*x_sym[1]**2 + 2*x_sym[2]**2 + 
         2*x_sym[0]*x_sym[1] + x_sym[0]*x_sym[2] + 
         x_sym[1]*x_sym[2] + 5*x_sym[0] + x_sym[2])

f_num = sp.lambdify([x_sym], f_sym, 'numpy')
grad_sym = [sp.diff(f_sym, s) for s in x_sym]
grad_num = sp.lambdify([x_sym], grad_sym, 'numpy')

hessian_sym = sp.hessian(f_sym, x_sym)
A = np.array(hessian_sym.tolist(), dtype=float)

def get_steepest_alpha(g, A):
    #p=-g
    #return -(np.dot(g, p))/(np.dot(np.dot(A,p), p))
    return np.dot(g, g) / np.dot(g, np.dot(A, g))


X = np.array([-10.0, -10.0, -10.0]) 
epsil = 0.01
max_iter = 100

#print(f"Матрица вторых производных (Гессиан):\n{A}\n")

for k in range(max_iter):
    current_f = f_num(X)
    grad = np.array(grad_num(X))
    #grad_len = np.linalg.norm(grad) 
    
    print(f"Итерация {k}: X={X}, f(X)={current_f}") #|евкрастояние|={np.linalg.norm(grad):.4f}")
    
    if np.linalg.norm(grad) <= epsil:
        print(f"\nСходимость достигнута!")
        break
        
    alpha = get_steepest_alpha(grad, A)
    
    X = X - alpha * grad

lambdas = np.linalg.eigvals(A)
min_l, max_l = np.min(lambdas), np.max(lambdas)

print("-" * 30)
print(f"Точка минимума: {X}")
print(f"Значение функции: {f_num(X):.6f}")
print(f"Собственные числа: min={min_l:.2f}, max={max_l:.2f}, отношение={min_l/max_l:.4f}")