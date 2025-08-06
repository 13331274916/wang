#初始化变量
i = 0
#判断循环的条件
while i < 3:
    user_name = input('请输入用户名:')
    pwd = input('请输入您的密码:')
    #登录操作
    if user_name == 'wzh' and pwd == '88888888':
        print('系统正在登录，请稍后。')
        break
    else:
        print('输入错误，请重试！')
        i = i + 1
        if i == 3: print('您输入的次数，超过最大可输入次数，请等待5min后再次尝试')
