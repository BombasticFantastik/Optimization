
def f(x):
  return (((2*(x+1)**2)*(5-x))**(1/3))-2

def find_min(left, right):
    i = 1
    eps=0.001
    sigma=(eps)/4
    while (right - left) > eps:
        middle = (left + right) / 2
        alpha = middle - sigma
        beta = middle + sigma
        print(f'{i}) F({alpha:.6f}) = {f(alpha):.6f}, F({beta:.6f}) = {f(beta):.6f}')
        if f(alpha) > f(beta):
            left = alpha  
        else:
            right = beta 
        i += 1
    result = (left + right) / 2
    print(f'Минимум найден в точке x = {result:.6f}, f(x) = {f(result):.6f}')
    return result

find_min(-3, 3)