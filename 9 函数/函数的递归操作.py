def fun(n):
    s=1
    for i in range(1,n+1):
        s*=i
    print('n的阶乘为',s)
fun(5)
def fun2(n):
    if n==1:
        return 1
    else:
        return n*fun2(n-1)
print(fun2(6))
