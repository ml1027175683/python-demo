"""
练习2: 卷积神经网络(CNN)

目标：
1. 理解卷积神经网络的基本原理
2. 学会使用CNN进行图像分类任务
3. 掌握CNN模型的设计和优化方法

任务：
1. 使用MNIST数据集训练CNN模型
2. 实现典型的CNN架构
3. 分析和优化模型性能
"""

import numpy as np
import matplotlib.pyplot as plt
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from tensorflow.keras.datasets import mnist

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 设置随机种子以确保结果可重现
np.random.seed(42)
tf.random.set_seed(42)

# 1. 加载和预处理MNIST数据
print("正在加载MNIST数据集...")
(X_train, y_train), (X_test, y_test) = mnist.load_data()

print(f"训练集形状: {X_train.shape}")
print(f"测试集形状: {X_test.shape}")
print(f"标签范围: {np.min(y_train)} - {np.max(y_train)}")

# 2. 数据可视化
plt.figure(figsize=(12, 6))
for i in range(10):
    plt.subplot(2, 5, i+1)
    plt.imshow(X_train[i], cmap='gray')
    plt.title(f'标签: {y_train[i]}')
    plt.axis('off')
plt.suptitle('MNIST数据集样本')
plt.tight_layout()
plt.show()

# 3. 数据预处理
# 归一化像素值到0-1范围
X_train = X_train.astype('float32') / 255.0
X_test = X_test.astype('float32') / 255.0

# 添加通道维度
X_train = np.expand_dims(X_train, -1)
X_test = np.expand_dims(X_test, -1)

# 转换标签为one-hot编码
y_train = keras.utils.to_categorical(y_train, 10)
y_test = keras.utils.to_categorical(y_test, 10)

print(f"处理后训练集形状: {X_train.shape}")
print(f"处理后测试集形状: {X_test.shape}")

# 4. 构建CNN模型
model = keras.Sequential([
    # 第一个卷积块
    layers.Conv2D(32, (3, 3), activation='relu', input_shape=(28, 28, 1)),
    layers.MaxPooling2D((2, 2)),
    
    # 第二个卷积块
    layers.Conv2D(64, (3, 3), activation='relu'),
    layers.MaxPooling2D((2, 2)),
    
    # 第三个卷积块
    layers.Conv2D(64, (3, 3), activation='relu'),
    
    # 展平层
    layers.Flatten(),
    
    # 全连接层
    layers.Dense(64, activation='relu'),
    layers.Dropout(0.5),
    
    # 输出层
    layers.Dense(10, activation='softmax')
])

# 5. 编译模型
model.compile(optimizer='adam',
              loss='categorical_crossentropy',
              metrics=['accuracy'])

# 显示模型结构
print("\n模型结构:")
model.summary()

# 6. 训练模型
print("\n开始训练模型...")
history = model.fit(X_train, y_train,
                    batch_size=128,
                    epochs=10,
                    validation_data=(X_test, y_test),
                    verbose=1)

# 7. 评估模型
test_loss, test_accuracy = model.evaluate(X_test, y_test, verbose=0)
print(f"\n测试集准确率: {test_accuracy:.4f}")

# 8. 可视化训练过程
plt.figure(figsize=(12, 4))

# 损失曲线
plt.subplot(1, 2, 1)
plt.plot(history.history['loss'], label='训练损失')
plt.plot(history.history['val_loss'], label='验证损失')
plt.title('模型损失')
plt.xlabel('轮次')
plt.ylabel('损失')
plt.legend()

# 准确率曲线
plt.subplot(1, 2, 2)
plt.plot(history.history['accuracy'], label='训练准确率')
plt.plot(history.history['val_accuracy'], label='验证准确率')
plt.title('模型准确率')
plt.xlabel('轮次')
plt.ylabel('准确率')
plt.legend()

plt.tight_layout()
plt.show()

# 9. 预测示例
predictions = model.predict(X_test[:10])
predicted_labels = np.argmax(predictions, axis=1)
true_labels = np.argmax(y_test[:10], axis=1)

plt.figure(figsize=(12, 6))
for i in range(10):
    plt.subplot(2, 5, i+1)
    plt.imshow(X_test[i].reshape(28, 28), cmap='gray')
    color = 'green' if predicted_labels[i] == true_labels[i] else 'red'
    plt.title(f'预测: {predicted_labels[i]}, 真实: {true_labels[i]}', color=color)
    plt.axis('off')
plt.suptitle('预测结果示例 (绿色=正确, 红色=错误)')
plt.tight_layout()
plt.show()

# 10. 练习任务
print("\n=== 练习任务 ===")
# TODO: 使用Fashion-MNIST数据集训练CNN模型并比较效果
# TODO: 实现数据增强技术提高模型泛化能力
# TODO: 尝试更深的CNN架构(如添加更多卷积层)

# 在这里完成你的练习代码