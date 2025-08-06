fp=open('note.txt','w') #打开文件
print('北京欢迎你',file=fp) #将北京欢迎你，输入到note.txt文件中
fp.close() #关闭文件
