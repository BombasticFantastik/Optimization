import numpy as np
def golden_method(phi, a=-5.0, b=5, epsilon=0.25):
    tau = (np.sqrt(5) - 1) / 2
    c = b - tau * (b - a)
    d = a + tau * (b - a)
    f_c, f_d = phi(c), phi(d)
    while abs(b - a) > epsilon:
        if f_c < f_d:
            b, d, f_d = d, c, f_c
            c = b - tau * (b - a)
            f_c = phi(c)
        else:
            a, c, f_c = c, d, f_d
            d = a + tau * (b - a)
            f_d = phi(d)
    return (a + b) / 2