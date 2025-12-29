import math

def f(x):
    return (((2*(x+1)**2)*(5-x))**(1/3))-2
def find_min(left,right,g=0.001):
    i=0
    step=(right-left)/4
    x=left
    while abs(step)>=g:
        if f(x+step)<left or f(x+step)>right:
            step=-step/4
            continue
        if f(x)<f(x+step):
            step=-step/4
        else:
            x+=step
        i+=1
        #print(f"{i})x = {x:.6f}, f(x) = {f(x):.6f}, step = {step:.6f}")
        print(f"{i}) {x} {f(x)}")
    return x
x=find_min(-3,3,g=0.001)
print(f())