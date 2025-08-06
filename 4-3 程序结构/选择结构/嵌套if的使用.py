answer=input('请问您喝酒了吗？')
if answer=='y':
    proof=eval(input('请输入酒精含量:'))
    if 0<=proof<=20:
        print('祝你一路平安')
    elif 20<proof<=80:
        print('已构成酒驾标准，请不要开车')
    elif 80<proof:
        print('已构成醉驾行为，请您千万不要开车')
else:
    print('你走吧，没你事了')
