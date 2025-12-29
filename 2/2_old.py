def f(x):
    round((((2*(left+1)**2)*(5-left))**(1/3))-2,2)
    


def find_min(left,right,g=0.001):
    i=0
    midl=0
    while abs(left-right)>g:
        last_middle=midl
        midl=(left+right)/2
        left_result=round((((2*(left+1)**2)*(5-left))**(1/3))-2,2)
        right_result=round((((2*(right+1)**2)*(5-right))**(1/3))-2,2)
        if left_result>right_result:
            left=midl
            if i!=0:
                print(f"{i}) F({last_middle})={right_result}")
        else:
            right=midl
            if i!=0:
                print(f"{i}) F({last_middle})={left_result}")
        i+=1

    print()
    print(f"Минимум функции = {round(last_middle,1)} в точке {round(min(right_result,left_result),1)}")
    print()
find_min(-3,3,g=0.001)