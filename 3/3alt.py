
def f(x):
    return (((2*(x+1)**2)*(5-x))**(1/3))-2

def find_min(left, right,eps=0.001):
    step=(right - left) / 4
    x0=left
    fx0=f(x0)
    k=1
    while True:
        x1=x0+step
        fx1=f(x1)
        if (left<=x1<=right)==False:
            if abs(step)<=eps:
                x0=x1
                fx0=fx1
                k+=1       
                print(f"За {k} операций мы нашли f({x0})={fx0}")
                break
            else:
                step=-step/4 
                if left>=x1:
                    x0=left
                else:
                    x0=right
                continue

        if fx0>fx1:
            x0=x1
            fx0=fx1
            k+=1 
        else:
            if abs(step)<=eps:
                x0=x1
                fx0=fx1
                k+=1       
                print(f"За {k} операций мы нашли f({x0})={fx0}")
                break
            else:
                x0=x1
                fx0=fx1
                k+1
                step=-step/4

find_min(-0.9911,-0,eps=0.001)
