def f(x):
    return (((2*(x+1)**2)*(5-x))**(1/3))-2
def bitwise(a, b, epsilon=1e-3):
  h = (b - a) / 4
  x_1 = a
  while abs(h) > epsilon:
    x_2 = x_1 + h
    if f(x_1) < f(x_2):
      h = -(h / 4)
      x_1 = x_2
    else:
      x_1 = x_2
  return x_1

print(bitwise(-3,3))