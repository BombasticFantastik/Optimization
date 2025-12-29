# def f(x):
#     return (4*x)/((x**2)+4)

def f(x):
    return (((x-1)**2) * (8-x))-1


r=[f(x) for x in range(-4,3,1)]
print(min(r)-max(r))