import numpy as np
import matplotlib.pyplot as plt
from keras.src.metrics.accuracy_metrics import accuracy
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from  tensorflow.keras.models import Sequential
from  tensorflow.keras.layers import  Dense
from  tensorflow.keras.utils import  plot_model

#1.加载数据
iris=load_iris()
x=iris.data #四个特征
y=iris.target.reshape(-1,1) #标签 0，1，2三类
#2.数据预处理，标准化特征
scaler=StandardScaler()
X_scaled=scaler.fit_transform(x)

#3.标签one-hot编码
encoder=OneHotEncoder(sparse_output=False)
y_onehot=encoder.fit_transform(y)

#4.划分训练集和测试集
X_train,X_test,y_train,y_test =train_test_split(
    X_scaled,y_onehot,test_size=0.2,random_state=42)
#5.构建神经网络模型
# 1. 正确导入 Input 层
from keras.models import Sequential
from keras.layers import Input, Dense  # 关键：导入 Keras 的 Input 层

# 2. 定义模型时使用大写的 Input
model = Sequential([
    Input(shape=(4,)),  # 这里是 Keras 的 Input 层，支持 shape 参数
    Dense(10, activation='relu'),  # 第一隐藏层
    Dense(10, activation='relu'),  # 第二隐藏层
    Dense(3, activation='softmax')  # 输出层
])

#6.编译模型
model.compile(optimizer='adam',
              loss='categorical_crossentropy',
              metrics=['accuracy'])
#7.训练模型
history =model.fit(X_train,y_train,
                   validation_data=(X_test,y_test),
                   epochs=50,
                   batch_size=5,
                   verbose=1)
#8.评估模型
loss,accuracy =model.evaluate(X_test,y_test,verbose=0)
print(f"测试机准确率：{accuracy*100:.2f}%")
#图形可视化
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"] 
plt.figure(figsize=(12, 5))  #设置图形大小
plt.subplot(1,2,1)
plt.plot(history.history['loss'],label='训练损失')
plt.plot(history.history['val_loss'],label='验证损失')
plt.xlabel('Epoch')
plt.ylabel('损失')
plt.title('训练和损失')
plt.legend()

plt.subplot(1,2,2)
plt.plot(history.history['accuracy'],label='训练准确率')
plt.plot(history.history['val_accuracy'],label='验证准确率')
plt.xlabel('Epoch')
plt.ylabel('准确率')
plt.title('训练和验证准确率')
plt.legend()
plt.tight_layout()
plt.show()

