def fun(n):
    if 1<=n<=2:
        return 1
    else:
        return fun(n-1)+fun(n-2)
print(fun(9))