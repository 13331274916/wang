#sorted
from tensorflow.python.autograph.operators import new_list

lst=[1,55,6,8,9,8,4]
print(sorted(lst,reverse=True))#升序操作
print(sorted(lst,reverse=False))#降序操作
#sort直接对原列表进行排序,sorted开辟一个新的空间进行排序
#reverse 反向
print(reversed(lst))
print(type(reversed(lst)))
print(list(reversed(lst)))
#zip的使用
x=['a','b','c','d']
y=[10,20,30,40,50]
print(list(zip(x,y)))#转化成列表
#enumerate
enum=enumerate(y,1)
print(type(enum))
print(list(enum))
#all判断是否全为真
lst2=[10,20,'',30]
print(all(lst2))
print(all(lst))
#any判断是否有假函数(列表全为false才为false)
print(any(lst2))
#next
a=zip(x,y)
print(next(a))
print(next(a))
print(next(a))
print(next(a))

#filter
def fun(n):
    s=0
    s=n%2
    print('n对2取余数的结果是:',s)
obj=filter(fun,range(10))
print(list(obj))
#map
def upper(x):
    return x.upper()
new_lst2=['hello','python','world']
obj2=[upper,new_list]
print(list(obj2))


