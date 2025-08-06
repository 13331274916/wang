#多分支结构
score=eval(input('请输入您的成绩:'))
if score<0 or score>100:
    print('您的成绩有误')
elif 0<=score<=60:
    print('您的成绩不及格')
elif 60<score<=80:
    print('您的成绩及格')
elif 80<score<=90:
    print('您的成绩为良好')
elif 90<score<=100:
    print('您的成绩为优秀')
