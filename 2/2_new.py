def f(x):
    return (((2*(x+1)**2)*(5-x))**(1/3))-2

def find_min_correct(left, right, g=0.001):
    step = (right - left) / 4
    x = left
    
    while abs(step) >= g:
        if (x+step) < left or (x+step) > right:
            step = -step / 4
            continue
            
        if f(x+step) < f(x):
            x = x+step
        else:
            step = -step / 4
            
        print(f"x = {x:.4f}, f(x) = {f(x):.4f}, step = {step:.6f}")
    
    return x

# Тестирование
min_point = find_min_correct(-3, 3, g=1e-3)
print(f"\nНайденный минимум: x = {min_point:.4f}, f(x) = {f(min_point):.4f}")